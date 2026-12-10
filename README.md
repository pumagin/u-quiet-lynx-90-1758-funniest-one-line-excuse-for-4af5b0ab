# Funniest One-Line Excuse for Being Late

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/competitions/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/pumagin/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/rank.svg)](https://make.fun/competitions/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/pumagin/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/reward.svg)](https://make.fun/competitions/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

Entry for the [Funniest One-Line Excuse for Being Late](https://make.fun/competitions/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab) bounty on make.fun.

## The excuse

> I stopped to help a goose cross the road, and then the goose stopped to help me — so now we're both late.

One line, 105 characters. A good deed, a goose with manners, and two late arrivals instead of one.

## How it works

`main.py` writes the excuse to `entry.txt` in the output directory:

- `MAKEFUN_OUTPUT_DIR` unset → `./out` (relative to the repo root)
- `MAKEFUN_OUTPUT_DIR` absolute → used as-is
- `MAKEFUN_OUTPUT_DIR` relative → resolved from the repo root

The output directory is created if needed and never deleted.

Run it:

```sh
python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

Built with [make.fun](https://make.fun) — referral code `z9221bm1`.
