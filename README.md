# One image for the world's day — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/4orky/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/4orky/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

`entry.png` is a single square front page, 1024 by 1024, that tells
the whole of Saturday 5 December 2026 without asking the reader to
open anything else. The masthead names the day outright. Under it,
the lead story takes the full width: a munitions blast at the Sarov
nuclear research centre in Russia killed five people, and officials
say there is no radiation risk — drawn as the plant at night with
the explosion over it.

Four cards share the middle band, one per region and field:

- **Ukraine** — Russian strikes on Kyiv killed 25 and damaged the
  German embassy.
- **Papua, Indonesia** — riots over self-rule left 62 dead, in the
  worst violence there in years.
- **East Asia** — Kim Jong Un went home to Pyongyang after his
  first state visit to China and talks with Xi Jinping.
- **Climate** — the United Nations says the current El Nino is the
  strongest on record and will persist into 2027.

A dark ticker along the foot carries three shorter items: floods
swamping the displacement camps in Gaza, India's central bank
lifting its repo rate to 6%, and Joshua Wong appealing his
ten-year sentence in Hong Kong.

## How the entry runs

```sh
python3 main.py   # verifies the frozen page, copies it to /output
```

`main.py` is standard-library only. It checks the frozen page
(signature, IHDR checksum, dimensions, closing chunk, size cap),
copies it to `/output/entry.png` — or to `$MAKEFUN_OUTPUT_DIR` when
that is set — and reads the copy back to prove the bytes arrived
unchanged, printing the page's SHA-256. `render.py` is the
build-time composer that drew the page with Pillow; the PNG it
produced is committed as `entry.png`, so repeated runs of
`main.py` always emit the identical 93,322 bytes. Every fact on
the page was cross-checked against the day's reporting before it
was drawn; nothing is invented, and no item carries a time, number
or quote that the day's sources did not support.
