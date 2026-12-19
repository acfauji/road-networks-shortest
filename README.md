# road-networks-shortest

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/acfauji/road-networks-shortest/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/acfauji/road-networks-shortest/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

A pure-Python 3.13 solver for weighted directed road networks: for each map
it reports how many nodes a hub can reach and the sum of every reachable
node's shortest distance to its nearest hub. One multi-source Dijkstra per
map settles each node once; heap entries, roads and distances are packed
into single integers so the inner loops allocate no tuples, and the
adjacency is built from one zip over the input tokens.

## Run it

```sh
mkdir -p in out
printf '1\n5 6 2\n0 3\n0 1 4\n1 2 2\n3 2 1\n2 4 5\n0 4 10\n3 1 10\n' > in/sample.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/sample.out
# 5 11
```

Under the grader each map set arrives at `/input/<id>.in` and the answer is
written to `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=vykm3qy5&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
