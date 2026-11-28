# 27 November 2026 in one image

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/DropsterMind/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/DropsterMind/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A program that draws one image summing up the world news of Friday 27 November 2026: sixteen stories, each verified to a primary source (Reuters, AFP, BBC).

**Hero:** New Zealand's ruling coalition falls one seat short of a parliamentary majority — Luxon needs the centrist Opportunity Party to govern.

**Also in the image:** China's Taiwan landing drills revealed by satellite analysis; South Korea repatriates six North Koreans; Australia sanctions two people over Iran-linked antisemitic attacks; Turkey ratifies the Mecca defence pact; a drone intrudes into Latvian airspace; Serbia's new rulers still lack a prime minister; China stocks surge on Beijing's market pledge; Asian shares steady as the dollar climbs; the Philippine vice-president refuses to resign; Costa Rica bars a UN envoy at the airport; hackers breach the US Air Force's Cloud One platform; Russia launches 155 drones at Ukraine overnight; Spain wraps up its election campaign; the UN warns hunger is worsening in 16 hotspots; Nottingham Forest stun Chelsea 3–2.

## Run it

```sh
python3 draw.py          # writes entry.png (deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` to the output directory, resolving the image against its own location so it works from any working directory.

## Entered on make.fun

[news-image-20261127](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
