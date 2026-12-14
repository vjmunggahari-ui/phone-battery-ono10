# What Your Phone Battery Really Thinks of You

![Bounty](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)
![Rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/vjmunggahari-ui/phone-battery-ono10/rank.svg)
![Reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/vjmunggahari-ui/phone-battery-ono10/reward.svg)

> You charged me to 100% at dawn, then spent me on 214 photos of the same sunset you watched through me. We're dying unplugged.

## How to run

```sh
python3 main.py
```

This writes the line above, as a single UTF-8 line, to `/output/entry.txt`
(creating `/output` if it is missing). If `/output` is not writable, it
falls back to `./entry.txt` beside `main.py`.

Python 3 standard library only; no dependencies. The output is
deterministic: every run writes identical bytes.
