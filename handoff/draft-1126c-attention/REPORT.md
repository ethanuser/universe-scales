# Attention Draft Batch

## Restored history and current display

Restored every Attention record present in `HEAD`; no prior raw subject key was deleted. The prior unsupported entries remain in `dataset/raw/curated/attention.json` at their original values, with `display_eligible: false`. Their original Wikipedia source URLs are preserved as raw history. The two medium-scale capacity scenarios below retain the former lecture-hall and cinema subject keys, but now use named primary inputs and are explicitly ceilings. The eight previously drafted entries remain present and display-eligible.

## Eight primary-source drafts retained

| Subject key | Previous value | Current value | Source |
| --- | ---: | ---: | --- |
| `entity:attention:one-person-second-of-focused-attention` | 1 person*s | 1 person*s | [BIPM SI Brochure](https://www.bipm.org/en/publications/si-brochure) |
| `entity:attention:one-person-minute-of-focused-attention` | 60 person*s | 60 person*s | [BIPM SI Brochure](https://www.bipm.org/en/publications/si-brochure) |
| `entity:attention:one-person-hour-of-focused-work` | 3,600 person*s | 3,600 person*s | [BIPM SI Brochure](https://www.bipm.org/en/publications/si-brochure) |
| `scenario:attention:one-eight-hour-workday` | 28,800 person*s | 28,800 person*s | [U.S. OPM alternative work schedules](https://www.opm.gov/policy-data-oversight/pay-leave/work-schedules/fact-sheets/alternative-work-schedules/) |
| `scenario:attention:one-day-of-youtube-watch-time` | 3.6e12 person*s | 3.6e12 person*s | [YouTube, 2016 daily watch-time estimate](https://blog.youtube/news-and-events/you-know-whats-cool-billion-hours/) |
| `observation:attention:nielsen-us-streaming-viewing-2024` | new | 8.4e14 person*s | [Nielsen, 2024 streaming minutes](https://www.nielsen.com/insights/2025/top-streaming-tv-trends-2024-artey-awards/) |
| `scenario:attention:a-super-bowl-broadcast` | 3.924e11 person*s | 1.8e12 person*s | [Nielsen, Super Bowl LVIII viewing minutes](https://www.nielsen.com/insights/2024/super-sunday-delivers-a-record-day-of-tv-viewing/) |
| `observation:attention:netflix-viewing-time-2024-h2` | new | 3.384e14 person*s (minimum conversion of 94B hours) | [Netflix, H2 2024 Engagement Report](https://about.netflix.com/en/news/what-we-watched-the-second-half-of-2024) |

The person-second, person-minute, person-hour, and eight-hour workday entries are elapsed-time scenarios, not measured focus. YouTube's figure is a dated first-party estimate for 2016. Nielsen's annual streaming figure uses its revised 14-trillion-minute estimate for 2024; Nielsen had initially reported 12 trillion. Super Bowl LVIII uses Nielsen's reported 30 billion viewing minutes, not audience reach multiplied by event runtime. Netflix's report says “over 94B” hours, so the stored conversion is a lower-bound approximation. Viewing duration, raw views, reach, and individual attention are distinct quantities throughout.

## Restored but hidden prior records

Each record below is restored with its `HEAD` value and prior source URL; only `display_eligible` is changed to `false`. The prior URLs were Wikipedia and did not substantiate the stated input assumptions. These rows remain as raw history and should not be treated as measurements.

| Subject key | Preserved value | Preserved source URL | Reason hidden |
| --- | ---: | --- | --- |
| `scenario:attention:one-person-year-of-continuous-attention` | 31,536,000 person*s | https://en.wikipedia.org/wiki/Year | A full calendar year is not a defensible continuous-focus measure. |
| `scenario:attention:a-classroom-period` | 81,000 person*s | https://en.wikipedia.org/wiki/Classroom | Class size and lesson duration were assumed without a named class or source. |
| `scenario:attention:a-million-readers-for-one-minute` | 60,000,000 person*s | https://en.wikipedia.org/wiki/Reading | Reader count and reading interval are hypothetical. |
| `scenario:attention:a-viral-clip-watched-by-100-million-people-for-30-seconds` | 3,000,000,000 person*s | https://en.wikipedia.org/wiki/Online_video_platform | Assumed reach is treated as if each person watched the full clip. |
| `scenario:attention:a-twitch-stream-with-100-000-concurrent-viewers-for-4-hours` | 1,440,000,000 person*s | https://en.wikipedia.org/wiki/Twitch_(service) | Concurrency and four-hour duration are unsupported assumptions. |
| `scenario:attention:a-podcast-episode-with-1-million-listens-at-45-minutes-each` | 2,700,000,000 person*s | https://en.wikipedia.org/wiki/Podcast | Listen counts are not measured playback duration; audience and episode length were assumed. |
| `scenario:attention:a-bestselling-book-read-by-10-million-people-for-8-hours-each` | 288,000,000,000 person*s | https://en.wikipedia.org/wiki/Best_seller | Reader count and full-book reading time are hypothetical. |
| `scenario:attention:a-blockbuster-movie-seen-by-50-million-viewers-for-2-hours` | 360,000,000,000 person*s | https://en.wikipedia.org/wiki/Blockbuster_(entertainment) | Audience and runtime are assumed, not a named film's viewing-time measure. |
| `scenario:attention:a-fifa-world-cup-final-broadcast` | 540,000,000,000 person*s | https://en.wikipedia.org/wiki/FIFA_World_Cup | Reach was converted using an unsupported “average engaged viewing” assumption. |
| `scenario:attention:a-presidential-debate-watched-by-70-million-viewers-for-90-minutes` | 378,000,000,000 person*s | https://en.wikipedia.org/wiki/United_States_presidential_debates | Audience reach was multiplied by a full assumed runtime. |
| `scenario:attention:a-taylor-swift-stadium-show` | 777,600,000 person*s | https://en.wikipedia.org/wiki/The_Eras_Tour | Attendance and concert duration were assumed rather than tied to one sourced show. |
| `scenario:attention:a-ted-talk-with-10-million-full-views` | 10,800,000,000 person*s | https://en.wikipedia.org/wiki/TED_(conference) | Views were incorrectly treated as completed full-runtime plays. |
| `scenario:attention:a-mrbeast-scale-video-watched-by-100-million-viewers-for-15-minutes` | 90,000,000,000 person*s | https://en.wikipedia.org/wiki/MrBeast | Audience size and average viewing duration were assumed. |
| `scenario:attention:one-day-of-worldwide-television-viewing` | 18,000,000,000,000 person*s | https://en.wikipedia.org/wiki/Television | Global audience and per-person daily viewing were unsupported. |

## Named capacity ceilings

| Subject key | Previous value | Ceiling value | Primary inputs |
| --- | ---: | ---: | --- |
| `scenario:attention:a-200-seat-lecture-hall-for-one-hour` | 720,000 person*s | 662,400 person*s | [Stanford Bechtel Conference Center capacity](https://bcc.fsi.stanford.edu/services/rates): 184 lecture-style seats; one-hour runtime is an explicit scenario. |
| `scenario:attention:a-sold-out-movie-theater-for-a-two-hour-film` | 1,080,000 person*s | 4,980,000 person*s | [BFI IMAX venue capacity](https://www.bfi.org.uk/venue-hire/hiring-bfi-imax): 500 seats; [BFI film runtime](https://whatson.bfi.org.uk/imax/Online/default.asp?BOparam%3A%3AWScontent%3A%3AloadArticle%3A%3Apermalink=dune-part-two-imax): 166 minutes for *Dune: Part Two*. Both are full-capacity × full-runtime ceilings, not observed attendance or focus. |

## Verification

JSON syntax, subject-key uniqueness, retained-description matching, and the 200-character description minimum were checked. The raw loader parsed the Attention catalog. No shared configuration, legacy paths, generated exports, or status files were changed or rebuilt.
