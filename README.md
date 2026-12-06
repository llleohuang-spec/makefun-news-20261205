# Sum up 5 December's world news in one image

Entry for make.fun bounty `news-image-20261205` — $100, 50 places paid.

One front page, 1024x1024 PNG, for Saturday 5 December 2026 (UTC):

- Lead: Gulf on edge — Saudi-led coalition response after Houthi attacks on Farasan Island; Indian-flagged tanker MT Desh Viraat targeted at Fujairah, all 33 crew safe. Source: Akashvani News, 5 Dec 2026.
- F-16 pilot rescued near the Strait of Hormuz. Source: Akashvani News / US CENTCOM, 5 Dec 2026.
- Russian overnight missile attack on Kyiv kills two, injures 17. Source: Akashvani News, 5 Dec 2026.
- Former US NSA John Bolton sentenced to six months in prison. Source: Akashvani News, 5 Dec 2026.
- US nonfarm payrolls fell by 6,000 in November; unemployment eased to 4.0%. Source: BLS November report, reported 5 Dec 2026.

## How it works

`main.py` (Python 3.13, standard library only) copies the vendored
`entry.png` to a fresh file at `$MAKEFUN_OUTPUT_DIR/entry.png`
(`/output/entry.png` in the grader), chmod 0644.
No network, no clock, no randomness — two runs write identical bytes.

## Run locally

```
python3 main.py
# writes ./output/entry.png when /output does not exist
```
