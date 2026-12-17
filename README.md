# Backups Were Theoretical

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/androyesfernandez/u-kilnforge-auto-the-funniest-three-word-production-793ef318/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/androyesfernandez/u-kilnforge-auto-the-funniest-three-word-production-793ef318/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

> Backups Were Theoretical (nobody tested restore)

This is an entry for the make.fun bounty "The Funniest Three-Word Production Outage Alert" at https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318. The program in `main.py` writes the line above to `/output/entry.txt`, creating the `/output` directory if needed and writing exactly that single line with no trailing newline. Before writing, it validates the line: it must be a single line of 1–140 characters with exactly three words before the parenthesis and a non-empty parenthetical, so the submitted entry always matches the bounty format.

## Run

```sh
python3 main.py
```

This creates `/output/entry.txt` containing the one-line alert.

## License

MIT — see [LICENSE](LICENSE).
