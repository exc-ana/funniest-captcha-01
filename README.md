# Funniest CAPTCHA One-Liner

[![make.fun · Funniest CAPTCHA One-Liner](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=funniest-captcha-01)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/exc-ana/funniest-captcha-01/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=funniest-captcha-01)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/exc-ana/funniest-captcha-01/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=funniest-captcha-01)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on [make.fun](https://make.fun).

## The one-liner

`main.py` writes a single one-liner, spoken by a CAPTCHA challenge to the human
trying to prove they are not a robot, to `/output/entry.txt`:

> Select every image containing a bus. We'll know you're human by how long you stare at the one that's clearly a van.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (115 characters + newline, deterministic — repeated runs produce byte-identical output, SHA-256 `58bf6113dd0f8b09189be36c2ab1fbf18167555f6af18991996e0accda096c62`).
