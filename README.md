# Wednesday 25 November 2026 — The World in One Day (NUMBERS)

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b94-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b94-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One image that sums up the world's news of **Wednesday 25 November 2026**:
40 stories across 10 regions, drawn in code — no photographs.

## The day's three biggest stories

1. **Trump hits 14 partners with new tariffs** — China 20% (up to 40% if the
   10 January truce fails), EU 15%, Vietnam 20%, India 17%, Indonesia 18%.
2. **Kospi crashes 6.16%** to 4,697.51 in an AI-chip rout — Samsung −9.87%,
   SK Hynix −11.05%, foreign investors sold ₩1.95 trillion.
3. **Shenzhou-24 docks at Tiangong** with the first foreign astronaut aboard
   China's space station — Pakistan's Zeeshan Ali, 40.

## What's in the image

- A **NUMBERS strip** with the day's six biggest figures (20%, −6.16%, 76, 31,
  9, $740m), a **UTC timeline**, and a **10-segment region bar**.
- **10 more panels**: the flooded Bogor gold mine (9 dead, 17 trapped), the
  Cairo fuel-tanker fire (31 killed), 76 hostages freed in Cartagena, the
  killing of a Hamas security chief in Gaza, the $740m Australia–Solomon
  Islands pact, the Iowa explosives blast, Abrego Garcia landing in Madrid,
  US Q3 GDP revised up to 4.3%, the first weather delay of the 100th Macy's
  parade, and RSF drone strikes in Sudan reported that day.
- **27 further stories** in the ALSO column, a world map with numbered pins,
  a HOW SURE legend (C = confirmed, R = reported, CL = claim), and a
  **DATE CHECK** box naming the other days' events that were left out.

## How it is built

- `gen.py` renders `entry.png` (1024×1024, under 1 MiB) with Pillow at
  build time. Run it with `python3 gen.py`. Current render: 233,041 bytes,
  sha256 `574be90ffc5c8dc64c26e30ae77a4ba70f7a8cd9e3bcaa205ed6699d7eaf2ac3`.
- `main.py` is standard-library only: it copies the committed `entry.png`
  to `$MAKEFUN_OUTPUT_DIR/entry.png`, exactly as the grader runs it.
  Verify with `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`.

## Licence

MIT — see [LICENSE](LICENSE).
