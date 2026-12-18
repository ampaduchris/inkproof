# Build log

Append-only. Read first, written last. One row per session.

| Date | Session | Model | Effort (source) | Minutes | Tiers passed | NOT VERIFIED | PR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-11-19 | 1.1 | Sonnet 5.5 | medium (app session record) | 4 | V1-V6 PASS | 2 | https://github.com/ampaduchris/inkproof/pull/1 |
| 2026-11-19 | 1.2 | Sonnet 5.5 (adopted draft: Fable 5.2 / high, 14 Nov 2026) | high (app session record) | 8 | V1-V6 PASS | 5 | https://github.com/ampaduchris/inkproof/pull/2 |
| 2026-11-19 | 1.2a | Sonnet 5.5 | high (app session record) | ~8 (estimated from clock) | V1-V6 PASS | 5 | https://github.com/ampaduchris/inkproof/pull/3 |
| 2026-11-19 | 1.2b | Sonnet 5.5 | high (app session record) | ~10 (estimated from clock) | V1-V6 PASS | 4 | https://github.com/ampaduchris/inkproof/pull/4 |
| 2026-11-19 | 1.3 | Sonnet 5.5 | medium (app session record) | 9 (from the timer hook start 14:30:25) | V1-V6 PASS | 4 | https://github.com/ampaduchris/inkproof/pull/5 |
| 2026-11-20 | 1.4 | Sonnet 5.5 | high (app session record) | 24 (from the timer hook start 16:46:23Z) | V1-V6 PASS | 9 | https://github.com/ampaduchris/inkproof/pull/6 |
| 2026-11-20 | 1.5 | Sonnet 5.5 | high (app session record) | 14 (from the timer hook start 17:41:36Z) | V1-V6 PASS | 8 | https://github.com/ampaduchris/inkproof/pull/7 |
| 2026-11-20 | 1.6 | Sonnet 5.5 | medium (app session record) | 10 (from the timer hook start 18:05:24Z) | V1-V6 PASS | 4 | https://github.com/ampaduchris/inkproof/pull/8 |
| 2026-11-20 | 1.7 | Opus 5.5 | high (app session record) | 13 (from the timer hook start 18:17:03Z); fourth build session of the day, run on the owner's override of the two-a-day limit | V1-V6 PASS | 9 | https://github.com/ampaduchris/inkproof/pull/13 |
| 2026-11-21 | 1.8 | Sonnet 5.5 | medium (app session record) | 7 (from the timer hook start 16:29:40Z) | V1-V6 PASS | 5 | https://github.com/ampaduchris/inkproof/pull/14 |
| 2026-11-21 | 1.9 | Sonnet 5.5 | medium (app session record) | 25 (from the timer hook start 16:45:17Z) | V1-V6 PASS | 4 | https://github.com/ampaduchris/inkproof/pull/15 |
| 2026-11-21 | 1.10 | Sonnet 5.5 | low (app session record) at start; raised to high by the owner mid-session for the review pass | 34 (from the timer hook start 17:18:17Z to 17:52Z) | V1-V6 PASS | 3 | https://github.com/ampaduchris/inkproof/pull/16 |
| 2026-12-18 | show-1 | Opus 5.5 | medium (requested; not machine-verified) | not timed | 448 tests pass, 1 expected failure; trace 0 untested MUST; GIF frames looked at; publish job not run | 1 | https://github.com/ampaduchris/inkproof/pull/20 |

CI Python versions chosen in session 1.1: 3.11, 3.12, 3.13. Python 3.14 not included; wheel availability for every dependency not checked. Runner: ubuntu-24.04.
