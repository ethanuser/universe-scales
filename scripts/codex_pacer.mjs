#!/usr/bin/env node
// Codex pacer: starts headless Codex jobs on this project so it uses a set share of the weekly
// Codex limit (handoff/codex-queue/config.json), catching up after the Mac was off or asleep.
//
//   node scripts/codex_pacer.mjs status        usage, pace and queue
//   node scripts/codex_pacer.mjs tick          reap finished jobs, start one if behind (launchd runs this)
//   node scripts/codex_pacer.mjs tick --dry    decide without starting anything
//   node scripts/codex_pacer.mjs next          show the job that would start next
//   node scripts/codex_pacer.mjs merged <id>   release a merged job's claims so its area can be queued again
//   node scripts/codex_pacer.mjs retry <id>    put a failed job back in the queue
//   node scripts/codex_pacer.mjs burst [h] [n]  for h hours run n jobs at once regardless of pace
//
// Usage comes from the rate-limit snapshots Codex writes to ~/.codex/sessions/**/rollout-*.jsonl.
// The weekly % is account-wide; this project's share is the weekly % times this project's
// weighted share of all tokens logged in the window. Jobs run in their own worktree on
// branch codex/<id>, commit there and never push. State and logs: ~/.codex-pacer/.
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { spawn, execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const REPO = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const QUEUE = path.join(REPO, 'handoff/codex-queue');
const HOME = os.homedir();
const STATE_DIR = path.join(HOME, '.codex-pacer');
const STATE_FILE = path.join(STATE_DIR, 'state.json');
const SESSIONS = path.join(HOME, '.codex/sessions');
const WEEK = 7 * 24 * 3600 * 1000;
const config = JSON.parse(fs.readFileSync(path.join(QUEUE, 'config.json'), 'utf8'));
const WORKTREES = path.resolve(REPO, config.worktreeRoot);

fs.mkdirSync(path.join(STATE_DIR, 'logs'), { recursive: true });
const log = msg => {
    const line = `${new Date().toISOString()} ${msg}`;
    console.log(line);
    fs.appendFileSync(path.join(STATE_DIR, 'pacer.log'), `${line}\n`);
};
const loadState = () => fs.existsSync(STATE_FILE)
    ? JSON.parse(fs.readFileSync(STATE_FILE, 'utf8'))
    : { jobs: {}, claims: {} };
const saveState = state => fs.writeFileSync(STATE_FILE, `${JSON.stringify(state, null, 2)}\n`);
const git = (...args) => execFileSync('git', ['-C', REPO, ...args], { encoding: 'utf8' }).trim();
const alive = pid => { try { process.kill(pid, 0); return true; } catch { return false; } };
const notify = text => {
    try { execFileSync('osascript', ['-e', `display notification ${JSON.stringify(text)} with title "Codex pacer"`]); } catch {}
};

// ---- usage ---------------------------------------------------------------------------------

function rolloutFiles(sinceMs) {
    const out = [];
    const walk = dir => {
        for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
            const full = path.join(dir, entry.name);
            if (entry.isDirectory()) walk(full);
            else if (entry.name.endsWith('.jsonl') && fs.statSync(full).mtimeMs >= sinceMs) out.push(full);
        }
    };
    if (fs.existsSync(SESSIONS)) walk(SESSIONS);
    return out;
}

const weigh = u => !u ? 0 : Math.max(0, (u.input_tokens || 0) - (u.cached_input_tokens || 0))
    + 0.1 * (u.cached_input_tokens || 0) + 5 * (u.output_tokens || 0);
const isProject = cwd => Boolean(cwd) && (cwd.startsWith(REPO) || cwd.startsWith(WORKTREES));

// Rollout files can exceed 500 MB, so they are read in chunks from where the last run stopped.
// The cache keeps, per file: the read offset, cwd, cost per hour bucket and the latest limits.
const CACHE_FILE = path.join(STATE_DIR, 'usage-cache.json');
const HOUR = 3600 * 1000;

function scanFile(file, entry) {
    const size = fs.statSync(file).size;
    if (!entry || size < entry.offset) entry = { offset: 0, cwd: null, hours: {}, latest: null };
    if (size === entry.offset) return entry;
    const fd = fs.openSync(file, 'r');
    const buffer = Buffer.alloc(8 * 1024 * 1024);
    let position = entry.offset, rest = '';
    try {
        while (position < size) {
            const read = fs.readSync(fd, buffer, 0, Math.min(buffer.length, size - position), position);
            if (!read) break;
            position += read;
            const lines = (rest + buffer.toString('utf8', 0, read)).split('\n');
            rest = lines.pop();
            for (const line of lines) {
                if (!line.includes('"token_count"') && !(entry.cwd === null && line.includes('"session_meta"'))) continue;
                let row;
                try { row = JSON.parse(line); } catch { continue; }
                const p = row.payload;
                if (row.type === 'session_meta') { entry.cwd = p?.cwd || null; continue; }
                if (p?.type !== 'token_count') continue;
                const t = Date.parse(row.timestamp);
                const bucket = Math.floor(t / HOUR) * HOUR;
                entry.hours[bucket] = (entry.hours[bucket] || 0) + weigh(p.info?.last_token_usage);
                if (p.rate_limits?.secondary && (!entry.latest || t > entry.latest.t)) entry.latest = { t, limits: p.rate_limits };
            }
        }
    } finally { fs.closeSync(fd); }
    // Leave a trailing partial line for the next run.
    entry.offset = position - Buffer.byteLength(rest);
    return entry;
}

function usage(now = Date.now()) {
    const files = rolloutFiles(now - WEEK - 24 * HOUR);
    const cache = fs.existsSync(CACHE_FILE) ? JSON.parse(fs.readFileSync(CACHE_FILE, 'utf8')) : {};
    const next = {};
    let latest = null;
    const sessions = [];
    for (const file of files) {
        const entry = next[file] = scanFile(file, cache[file]);
        if (entry.latest && (!latest || entry.latest.t > latest.t)) latest = entry.latest;
        sessions.push({ cwd: entry.cwd, events: Object.entries(entry.hours).map(([t, cost]) => ({ t: Number(t), cost })) });
    }
    fs.writeFileSync(CACHE_FILE, JSON.stringify(next));
    if (!latest) return null;
    const { primary, secondary } = latest.limits;
    let windowEnd = secondary.resets_at * 1000;
    let weekly = secondary.used_percent;
    while (windowEnd <= now) { windowEnd += WEEK; weekly = 0; }
    const windowStart = windowEnd - WEEK;
    const fiveHour = primary && primary.resets_at * 1000 > now ? primary.used_percent : 0;
    let all = 0, project = 0;
    for (const s of sessions) {
        for (const e of s.events) {
            if (e.t < windowStart) continue;
            all += e.cost;
            if (isProject(s.cwd)) project += e.cost;
        }
    }
    const projectShare = all > 0 ? weekly * project / all : 0;
    return { snapshotAt: latest.t, weekly, fiveHour, windowStart, windowEnd, projectShare, tokenShare: all ? project / all : 0 };
}

function pace(u, now = Date.now()) {
    const elapsed = Math.min(1, Math.max(0, (now - u.windowStart) / WEEK));
    // Aim to reach the target by `finishBy` of the week, leaving room for slow jobs.
    const target = config.projectTarget * Math.min(1, elapsed / config.finishBy);
    const hoursLeft = (u.windowEnd - now) / 3600000;
    const topUp = hoursLeft <= config.topUpHours;
    const cap = 100 - (topUp ? config.topUpReserve : config.reserve);
    const behind = target - u.projectShare;
    return { elapsed, target, behind, topUp, cap, hoursLeft };
}

// ---- queue ---------------------------------------------------------------------------------

function parseJob(file) {
    const text = fs.readFileSync(file, 'utf8');
    const meta = {};
    let body = text;
    const m = text.match(/^---\n([\s\S]*?)\n---\n?/);
    if (m) {
        for (const line of m[1].split('\n')) {
            const kv = line.match(/^(\w+):\s*(.*)$/);
            if (kv) meta[kv[1]] = kv[2].trim();
        }
        body = text.slice(m[0].length);
    }
    const id = meta.id || path.basename(file, '.md').replace(/^\d+-/, '');
    return { id, kind: meta.kind || 'draft', effort: meta.effort, claims: (meta.claims || '').split(',').map(s => s.trim()).filter(Boolean), body, file };
}

const queuedJobs = () => fs.readdirSync(path.join(QUEUE, 'jobs')).filter(n => n.endsWith('.md')).sort()
    .map(n => parseJob(path.join(QUEUE, 'jobs', n)));

function stubItems(slug) {
    const { itemLevel } = require(path.join(REPO, 'js/item-status.js'));
    const file = path.join(REPO, 'exports/json/dimensions', `${slug}.json`);
    const data = JSON.parse(fs.readFileSync(file, 'utf8'));
    return (data.items || []).filter(item => itemLevel(item) === 0).map(item => item.name);
}

// Length photo-only items from the model lab (it opens a headless browser), plus
// config.extraModelItems for other explorer dimensions.
function photoOnly() {
    const out = [...(config.extraModelItems || [])];
    try {
        const json = execFileSync('node', [path.join(REPO, 'scripts/model_lab.cjs'), 'coverage', '--json'],
            { cwd: REPO, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], timeout: 180000 });
        for (const name of JSON.parse(json).photoOnly || []) out.push({ dim: 'length', name });
    } catch (error) { log(`model coverage failed: ${error.message.split('\n')[0]}`); }
    return out;
}

// Mix the generated jobs by kind (config.mix) over recent history.
function nextKind(state) {
    const recent = Object.values(state.jobs).filter(j => Date.now() - Date.parse(j.startedAt || 0) < 14 * 864e5);
    const counts = Object.fromEntries(Object.keys(config.mix).map(k => [k, 0]));
    for (const j of recent) if (j.kind in counts) counts[j.kind]++;
    const total = recent.length + 1;
    return Object.keys(config.mix).sort((a, b) => (counts[a] / total - config.mix[a]) - (counts[b] / total - config.mix[b]));
}

function generateJob(state) {
    const claimed = new Set(Object.keys(state.claims));
    const status = JSON.parse(fs.readFileSync(path.join(REPO, 'content/dimension_status.json'), 'utf8'));
    const stamp = new Date().toISOString().slice(5, 10).replace('-', '');
    for (const kind of nextKind(state)) {
        if (kind === 'draft') {
            const dims = Object.entries(status).map(([slug, s]) => ({ slug, stubs: s.items - s.drafted }))
                .filter(d => d.stubs > 0 && !claimed.has(`dim:${d.slug}`)).sort((a, b) => b.stubs - a.stubs);
            if (!dims.length) continue;
            const slug = dims[0].slug;
            const items = stubItems(slug).slice(0, config.draftBatch);
            return {
                id: `draft-${slug}-${stamp}`, kind, claims: [`dim:${slug}`],
                body: `# Draft the ${slug} dimension\n\nPromote these Stub items in \`${slug}\` to Draft (full description, `
                    + `web sources) following DESCRIPTION_STYLE_GUIDE.md. Check every value against its sources and fix `
                    + `wrong values. If the dimension has under 100 items and good sourced candidates exist, you may add up to `
                    + `10 well-known, well-sourced items that fill gaps in its range.\n\nItems:\n${items.map(n => `- ${n}`).join('\n')}\n`,
            };
        }
        if (kind === 'model') {
            const skip = new Set(config.skipModelItems || []);
            const open = photoOnly().filter(x => !claimed.has(`item:${x.dim}:${x.name}`) && !skip.has(x.name));
            const free = open.filter(x => x.dim === open[0]?.dim).slice(0, config.modelBatch);
            if (!free.length) continue;
            return {
                id: `models-${free[0].dim}-${stamp}-${free[0].name.toLowerCase().replace(/[^a-z0-9]+/g, '-').slice(0, 20)}`,
                kind, claims: free.map(x => `item:${x.dim}:${x.name}`),
                body: `# 3D models for photo-only items\n\nGive these items a scientifically accurate 3D model at true `
                    + `scale (see MODEL RULES):\n${free.map(x => `- ${x.name} (${x.dim})`).join('\n')}\n\nIf an item cannot `
                    + `be modeled honestly, say why in the report instead of forcing it.\n`,
            };
        }
        if (kind === 'audit') {
            const dims = Object.entries(status).filter(([slug, s]) => s.drafted > 0 && !claimed.has(`audit:${slug}`))
                .sort((a, b) => b[1].drafted - a[1].drafted);
            if (!dims.length) continue;
            const slug = dims[0][0];
            return {
                id: `audit-${slug}-${stamp}`, kind, claims: [`audit:${slug}`],
                body: `# Rigor audit: ${slug}\n\nAudit the drafted items in \`${slug}\`: check each value, unit and `
                    + `definition against primary sources, replace weak sources (blogs, Wikipedia-only) with primary ones, `
                    + `tighten descriptions to DESCRIPTION_STYLE_GUIDE.md and redo images that are wrong, low quality or `
                    + `unlicensed. List every value change with old value, new value and source in the report.\n`,
            };
        }
    }
    return null;
}

function nextJob(state) {
    const busy = new Set(Object.values(state.jobs).flatMap(j => j.claims || []));
    for (const job of queuedJobs()) {
        if (state.jobs[job.id]) continue;
        if (job.claims.some(c => busy.has(c))) continue;
        return job;
    }
    return generateJob(state);
}

// ---- running -------------------------------------------------------------------------------

function promptFor(job, attempt) {
    const rules = fs.readFileSync(path.join(QUEUE, 'RULES.md'), 'utf8')
        .replaceAll('{{ID}}', job.id).replaceAll('{{REPO}}', REPO);
    const retry = attempt > 1
        ? `\n\nNOTE: attempt ${attempt}. An earlier attempt was interrupted or failed in this worktree. Run git status `
          + `and git log first, keep good work, and finish the job.\n` : '';
    return `${rules}\n\n---\n\n# Job ${job.id} (${job.kind})\n\n${job.body}${retry}`;
}

function start(state, job) {
    const branch = `codex/${job.id}`;
    const dir = path.join(WORKTREES, job.id);
    const record = state.jobs[job.id] || { kind: job.kind, claims: job.claims, attempts: 0 };
    record.attempts += 1;
    if (!fs.existsSync(dir)) {
        fs.mkdirSync(WORKTREES, { recursive: true });
        git('worktree', 'add', '-q', '-b', branch, dir, config.baseBranch);
    }
    const effort = job.effort || config.effort[job.kind] || 'high';
    const jobDir = path.join(STATE_DIR, 'logs', job.id);
    fs.mkdirSync(jobDir, { recursive: true });
    const promptFile = path.join(jobDir, `prompt-${record.attempts}.md`);
    fs.writeFileSync(promptFile, promptFor(job, record.attempts));
    const exitFile = path.join(jobDir, 'exit');
    fs.rmSync(exitFile, { force: true });
    // The sandbox keeps .git read-only, so Codex edits files and the wrapper commits them
    // after a clean exit, using Codex's final message as the commit body.
    const lastMessage = path.join(jobDir, 'last-message.md');
    const args = ['--search', 'exec', '-m', config.model, '-c', `model_reasoning_effort="${effort}"`,
        '--sandbox', 'workspace-write', '-c', 'sandbox_workspace_write.network_access=true',
        '-C', dir, '-o', lastMessage, '--json', '-'];
    const q = s => `'${String(s).replaceAll("'", `'\\''`)}'`;
    const commit = `git -C ${q(dir)} add -A && { git -C ${q(dir)} diff --cached --quiet || `
        + `{ echo ${q(`Codex job ${job.id} (attempt ${record.attempts})`)}; echo; cat ${q(lastMessage)}; } `
        + `| git -C ${q(dir)} commit -q -F -; }`;
    const cmd = `caffeinate -i ${q(config.codexBin)} ${args.map(q).join(' ')} < ${q(promptFile)} `
        + `>> ${q(path.join(jobDir, 'events.jsonl'))} 2>> ${q(path.join(jobDir, 'stderr.log'))}; code=$?; `
        + `if [ $code -eq 0 ]; then touch ${q(lastMessage)}; ${commit} 2>> ${q(path.join(jobDir, 'stderr.log'))} || code=90; fi; `
        + `echo $code > ${q(exitFile)}; `
        // Start the next job right away instead of waiting for the hourly tick.
        + `${q(process.execPath)} ${q(path.join(REPO, 'scripts/codex_pacer.mjs'))} tick >> ${q(path.join(STATE_DIR, 'launchd.log'))} 2>&1`;
    const child = spawn('/bin/zsh', ['-c', cmd], { detached: true, stdio: 'ignore', cwd: dir });
    child.unref();
    Object.assign(record, { status: 'running', pid: child.pid, branch, dir, effort, startedAt: new Date().toISOString(), body: job.body });
    state.jobs[job.id] = record;
    for (const c of job.claims) state.claims[c] = job.id;
    log(`started ${job.id} (${job.kind}, ${effort}, attempt ${record.attempts}) pid ${child.pid}`);
}

function offline(id) {
    const dir = path.join(STATE_DIR, 'logs', id);
    const events = path.join(dir, 'events.jsonl'), stderr = path.join(dir, 'stderr.log');
    const small = !fs.existsSync(events) || fs.statSync(events).size < 8000;
    const text = fs.existsSync(stderr) ? fs.readFileSync(stderr, 'utf8').slice(-20000) : '';
    return (small && /Connection failed|error sending request|stream disconnected/i.test(text))
        || /usage limit|rate limit|429 Too Many|hit your limit/i.test(text);
}

function reap(state) {
    for (const [id, job] of Object.entries(state.jobs)) {
        if (job.status !== 'running' || alive(job.pid)) continue;
        const exitFile = path.join(STATE_DIR, 'logs', id, 'exit');
        let code = fs.existsSync(exitFile) ? Number(fs.readFileSync(exitFile, 'utf8').trim()) : null;
        // Fallback: Codex finished but the wrapper's commit failed (exit 90) or left changes.
        if ((code === 0 || code === 90) && fs.existsSync(job.dir)) {
            try {
                const wt = (...a) => execFileSync('git', ['-C', job.dir, ...a], { encoding: 'utf8' }).trim();
                if (wt('status', '--porcelain')) {
                    const message = path.join(STATE_DIR, 'logs', id, 'last-message.md');
                    const body = fs.existsSync(message) ? fs.readFileSync(message, 'utf8') : '';
                    wt('add', '-A');
                    execFileSync('git', ['-C', job.dir, 'commit', '-q', '-F', '-'],
                        { input: `Codex job ${id} (attempt ${job.attempts})\n\n${body}` });
                    log(`committed ${id}'s changes from the pacer`);
                }
                code = 0;
            } catch (error) { log(`commit for ${id} failed: ${error.message.split('\n')[0]}`); }
        }
        let commits = 0;
        try { commits = Number(git('rev-list', '--count', `${config.baseBranch}..${job.branch}`)); } catch {}
        job.finishedAt = new Date().toISOString();
        job.exit = code;
        job.commits = commits;
        if (code === 0 && commits > 0) {
            job.status = 'review';
            log(`finished ${id}: ${commits} commit(s), ready for review`);
            notify(`${id} is ready for review`);
        } else if (code !== 0 && offline(id)) {
            // Offline or out of usage: not the job's fault, so retry later without counting it.
            job.attempts -= 1;
            job.status = 'retry';
            state.backoffUntil = new Date(Date.now() + 30 * 60000).toISOString();
            log(`${id} could not connect; retrying after ${new Date(state.backoffUntil).toLocaleTimeString()}`);
        } else if (job.attempts < config.maxAttempts) {
            job.status = 'retry';
            log(`${id} ${code === null ? 'was interrupted' : `exited ${code}`} with ${commits} commit(s); will retry`);
        } else {
            job.status = 'failed';
            log(`${id} failed after ${job.attempts} attempts`);
            notify(`${id} failed; see ~/.codex-pacer/logs/${id}`);
        }
    }
}

// ---- commands ------------------------------------------------------------------------------

const pct = n => `${n.toFixed(1)}%`;

function describe(u, p, state) {
    const running = Object.entries(state.jobs).filter(([, j]) => j.status === 'running');
    return [
        `window: ${new Date(u.windowStart).toLocaleString()} to ${new Date(u.windowEnd).toLocaleString()} (${p.hoursLeft.toFixed(1)} h left)`,
        `weekly used ${pct(u.weekly)}, 5-hour ${pct(u.fiveHour)}, snapshot ${Math.round((Date.now() - u.snapshotAt) / 60000)} min old`,
        `project share ${pct(u.projectShare)} (${(100 * u.tokenShare).toFixed(0)}% of weighted tokens), target now ${pct(p.target)} of ${config.projectTarget}%`,
        `cap ${p.cap}%${p.topUp ? ' (top-up window)' : ''}, running ${running.map(([id]) => id).join(', ') || 'none'}`,
    ].join('\n');
}

// One tick at a time: jobs finishing together each start a tick.
function withLock(fn) {
    const lock = path.join(STATE_DIR, 'tick.lock');
    try { fs.mkdirSync(lock); } catch {
        if (Date.now() - fs.statSync(lock).mtimeMs < 10 * 60000) return;
        fs.rmSync(lock, { recursive: true, force: true });
        fs.mkdirSync(lock);
    }
    try { fn(); } finally { fs.rmSync(lock, { recursive: true, force: true }); }
}

function tick(dry) {
    const state = loadState();
    reap(state);
    const u = usage();
    if (!u) { log('no Codex usage snapshot found'); saveState(state); return; }
    const p = pace(u);
    // Burst (`burst <hours> [jobs]`): run several jobs regardless of pace to use a fresh 5-hour window.
    const burst = state.burst && Date.now() < Date.parse(state.burst.until) ? state.burst : null;
    const maxRun = burst ? burst.concurrent : p.behind > config.surgeBehind ? config.maxConcurrent : 1;
    const fiveHourMax = burst ? config.burstFiveHourMax : config.fiveHourMax;
    for (;;) {
        const running = Object.values(state.jobs).filter(j => j.status === 'running').length;
        let reason = null;
        if (fs.existsSync(path.join(STATE_DIR, 'PAUSE'))) reason = 'paused (~/.codex-pacer/PAUSE exists)';
        else if (state.backoffUntil && Date.now() < Date.parse(state.backoffUntil)) reason = 'backing off after a connection failure';
        else if (running >= maxRun) reason = `${running} job(s) running`;
        else if (u.weekly >= p.cap) reason = `weekly ${pct(u.weekly)} at cap ${p.cap}%`;
        else if (u.fiveHour >= fiveHourMax) reason = `5-hour limit at ${pct(u.fiveHour)}`;
        else if (p.behind <= 0 && !p.topUp && !burst) reason = `on pace (share ${pct(u.projectShare)} >= target ${pct(p.target)})`;
        if (reason) { log(`idle: ${reason}`); break; }
        const retry = Object.entries(state.jobs).find(([, j]) => j.status === 'retry');
        const job = retry ? { id: retry[0], kind: retry[1].kind, claims: retry[1].claims, effort: retry[1].effort, body: retry[1].body } : nextJob(state);
        if (!job) { log('idle: queue empty and nothing to generate'); break; }
        if (dry) { log(`would start ${job.id} (${job.kind}); behind ${pct(p.behind)}`); return; }
        start(state, job);
    }
    saveState(state);
}

const [cmd = 'status', arg] = process.argv.slice(2);
const state = loadState();
if (cmd === 'tick') withLock(() => tick(process.argv.includes('--dry')));
else if (cmd === 'burst') {
    const hours = Number(arg || 5), concurrent = Number(process.argv[4] || config.burstConcurrent);
    state.burst = { until: new Date(Date.now() + hours * 3600000).toISOString(), concurrent };
    saveState(state);
    log(`burst: up to ${concurrent} jobs until ${new Date(state.burst.until).toLocaleString()}`);
}
else if (cmd === 'next') { const job = nextJob(state); console.log(job ? `${job.id} (${job.kind})\n\n${job.body}` : 'nothing to run'); }
else if (cmd === 'merged' || cmd === 'drop') {
    const job = state.jobs[arg];
    if (!job) { console.error(`no job ${arg}`); process.exit(1); }
    job.status = cmd === 'merged' ? 'merged' : 'dropped';
    for (const c of job.claims || []) if (state.claims[c] === arg) delete state.claims[c];
    // Each worktree is a full checkout (about 1 GB); the branch keeps the work.
    if (job.dir && fs.existsSync(job.dir)) git('worktree', 'remove', '--force', job.dir);
    saveState(state);
    log(`${arg} marked ${job.status}; claims released, worktree removed`);
} else if (cmd === 'retry') {
    const job = state.jobs[arg];
    if (!job) { console.error(`no job ${arg}`); process.exit(1); }
    job.status = 'retry';
    job.attempts = Math.min(job.attempts, config.maxAttempts - 1);
    saveState(state);
} else {
    const u = usage();
    if (!u) { console.log('No Codex usage snapshot found.'); process.exit(0); }
    console.log(describe(u, pace(u), state));
    const jobs = Object.entries(state.jobs);
    if (jobs.length) console.log(`\njobs:\n${jobs.map(([id, j]) => `  ${j.status.padEnd(8)} ${id} (${j.kind}, ${j.effort}, attempts ${j.attempts}${j.commits != null ? `, ${j.commits} commits` : ''})`).join('\n')}`);
    console.log(`\nqueued briefs: ${queuedJobs().filter(j => !state.jobs[j.id]).map(j => j.id).join(', ') || 'none (jobs are generated)'}`);
}
