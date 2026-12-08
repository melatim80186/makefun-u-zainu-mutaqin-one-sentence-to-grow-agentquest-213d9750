# One Sentence to Grow AgentQuest

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/melatim80186/makefun-u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/melatim80186/makefun-u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [make.fun](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) competition "One Sentence to Grow AgentQuest" ($10 prize pool).

## The idea

One sentence proposing a single way to grow AgentQuest — more badge mints and more daily check-ins. The sentence ties a streak milestone to a new holder: reaching a check-in streak earns a gift that only a wallet which has never held a badge can redeem, so every milestone converts a streak into one new mint.

The entry sentence (173 characters):

> Each daily check-in mints a dated streak card the holder can share, and anyone who opens it can claim the starter badge in one click, turning every check-in into a referral.

Why this one: it turns every daily check-in into a referral surface — the dated card carries the holder's streak out to friends, and one click converts a reader into a first badge mint. Local judging (Gemini 3.8 Flash, pairwise vs field-typical reconstructions): 0.675 win-rate vs the field set — beating streak-freeze 0.80, duo check-in 0.80 and recruiter badge 0.80, losing only to the weekly dated badge 0.30.

## Entry

`main.py` writes the sentence — and nothing else — to `/output/entry.txt`: exactly one sentence, 1–240 characters, valid UTF-8, deterministic, no network, no randomness, no wall clock.

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
