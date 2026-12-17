# Smart Fridge at 2 AM

![make.fun](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)
![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/ukyo9k/smart-fridge-2am-dec17/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/ukyo9k/smart-fridge-2am-dec17/reward.svg)

Entry for the make.fun bounty
[What Your Smart Fridge Judges You For at 2 AM](https://make.fun/c/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054):
one short sentence a smart fridge would send to the family group chat after
watching someone open its door for the fourth time at 2 AM.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library, is deterministic, and makes
no network calls. It writes the one-line entry to `/output/entry.txt`
(falling back to `./output/entry.txt` when `/output` is not writable).
