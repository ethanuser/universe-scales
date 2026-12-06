## 2026-11-23 FLOPS draft and source audit (Codex)

- FLOPS went from 0 Draft entries of 29 to 33 of 33. Added IBM 704, Cray-2, ASCI Red
  and Roadrunner. Preserved the original display IDs and deprecated four duplicate raw records.
- Corrected 15 values. Linpack results identify the machine and report date, GPU peaks
  identify the precision, and the 1,024-H100 cluster sums dense BF16 Tensor Core peaks.
  The two inference examples now have one-second targets. GPT-3 uses a hypothetical
  one-day target and retains the published operation count in the source metadata.
- Rebuilt only FLOPS. Node 285 pass, Python 189 run with one skip, dataset verifier with
  `--skip-determinism`, content audit, status and version checks pass. See
  `handoff/draft-flops-1123/REPORT.md` for the value audit and source definitions.
