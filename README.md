# 3 December 2026 in One Image

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/vedreal/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/vedreal/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

A program that draws one image summing up the world news of Thursday
3 December 2026, as a newspaper front page. Entry for the make.fun
bounty [news-image-20261203](https://make.fun/c/news-image-20261203)
($100 shared by the top 50 entries).

## The day, in one image

The lead story is the Russian drone assault on Kyiv: swarms of drones
hit the heart of the capital, damaging the German embassy and the
National Opera, and killing at least 21 people across Ukraine. The
front page also carries five more of the day's stories, from Washington
to Beijing:

- **Kyiv under fire** — Russian drones pound the capital; the German
  embassy and the National Opera are damaged; at least 21 killed across
  Ukraine (Reuters, 3 Dec 2026).
- **Washington** — the US Senate unanimously passes the Epstein Files
  Transparency Act II, a day after the House backed it 419-4; the bill
  goes to President Trump.
- **Mauritania** — a migrant boat from Senegal capsizes off Nouadhibou:
  224 dead of 395 aboard, 171 survived.
- **Beijing** — Xi Jinping welcomes Kim Jong Un with a 21-gun salute,
  the first state visit to China by a North Korean leader since 1982.
- **West Bank** — Israeli troops demolish six settler outposts in a rare
  crackdown on settler violence.
- **Berlin** — Germany plans a 6.7 billion euro space-defence package.

Sources: Reuters, AP, BBC, NPR, CSIS, Oxford University Press, as
reported on the morning of 3 December 2026.

## How it works

`draw_image.py` draws the front page (1024x1024 PNG) with Pillow from
the verified facts above. `main.py` is the entrypoint the grader runs:
standard library only, no network, it copies `entry.png` to
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`) and warns on stderr if
the picture breaks the gate limits. Both runs write identical bytes.

```sh
python3 draw_image.py        # rebuild entry.png from the facts
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
