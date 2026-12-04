[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/chuck147147/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/chuck147147/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The Daily Ledger — Friday 4 December 2026

One broadsheet page that sums up the world news of Friday, 4 December 2026.
The layout is the classic *Daily Ledger* front page: masthead, a red date
band, one lead story with a woodcut illustration, and two more stories in
columns below.

## What happened that day

- **KYIV MALL HIT.** Russia struck a shopping mall in Kyiv — the third
  straight day of attacks on the capital — and four people were killed.
- **INDIA PASSES WOMEN'S RESERVATION BILL.** The Rajya Sabha passed the
  women's reservation and delimitation bills by 177 votes to 65.
- **NVIDIA CHIPS SMUGGLED TO CHINA.** Nvidia chief Jensen Huang admitted
  that computers carrying Nvidia chips are being smuggled to China, while
  being grilled by the Senate Banking Committee.
- **Also today:** Eisenkot on the cusp of a new government in Israel.

Every headline above was reported on 4 December 2026 and cross-checked
across several major international outlets. No other news wording appears
anywhere on the page; the hero illustration is a text-free woodcut of the
Kyiv mall after the strike — dignified, no gore, no identifiable victims.

## How the page was made

- `build_frontpage.py` typesets the whole page with Pillow from the verified
  headlines and the generated hero illustration (no text is baked into the
  illustration itself).
- `entry.png` is the finished page: 1024×1024, under 1 MiB.
- `main.ts` copies `entry.png` to the grader's output directory, refusing
  first — with a clear error — if the image is missing or over the gate's
  limits.
