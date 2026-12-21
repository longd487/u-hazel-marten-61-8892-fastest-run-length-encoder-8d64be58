# Fastest Run-Length Encoder

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/longd487/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/longd487/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Entry: https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58

Reads one line of lowercase letters from `/input/<id>.in` and writes its
run-length encoding (letter + count for every run) to `/output/<id>.out`.

Method: the first 2,048 bytes are sampled for run density, then one of three
encoders runs — `str.translate` expansion plus a regex collapse for mostly
single-letter runs, a plain byte loop for short runs, and `itertools.groupby`
for long runs. Each was benchmarked fastest in its regime on 900,000-letter
inputs (alternating, random, run lengths 2–100, single run).

<sub>Entered on make.fun — Fastest Run-Length Encoder.</sub>
