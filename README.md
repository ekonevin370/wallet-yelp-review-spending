# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun bounty](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![make.fun rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/ekonevin370/wallet-yelp-review-spending/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![make.fun reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/ekonevin370/wallet-yelp-review-spending/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

An entry for the make.fun bounty
[Your Wallet's One-Line Yelp Review of Your Spending](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd).

## Entry

> ★★☆☆☆ Sat on all day, fed lint and expired coupons, then dragged out at 1:47am for 'limited' LED toilet lights and a gym subscription he last used in March. Would not be owned again.

182 characters, one line, UTF-8.

## Why it works

The wallet reviews its owner like a bad restaurant: a two-star verdict up
front, then evidence only a wallet could testify to — being sat on all day,
carrying lint and expired coupons, and getting pulled out at 1:47am for a
"limited" impulse buy plus a forgotten gym subscription. The closing
"Would not be owned again" lands the Yelp-review punchline in the wallet's
own voice.

## Run

```sh
python3 main.py
```

Writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`), creating the directory if needed, and prints it.
The program asserts the entry is a single line of 1–199 characters before
writing.

To test locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/wallet-yelp-review-spending-out python3 main.py
cat /tmp/wallet-yelp-review-spending-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
