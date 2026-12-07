# Packet Routing Planning - Traveling Salesman Problem (TSP)

**Author:** Pedro Dias (Portugal)

## Topic

Problem: Traveling Salesman Problem (TSP). Practical instance: Packet Routing Planning (item 1.C of the list of project topics).

### Scenarios

1. **Network monitoring and data collection (main scenario).** A collection message starts at a central server, must visit every router/sensor of a group exactly once to gather status data, and returns to the server. The cost of a link is its latency. We look for the visiting order with the lowest total latency.
2. **GPS navigation with several stops (everyday people).** Road maps are graphs, like a network of routers; with several stops to visit and a return to the start, the problem is a TSP.
3. **Route planning for postal services.** Mail and parcels pass through distribution centers and delivery addresses, much like packets through a network; minimizing the total route reduces fuel, time and cost.

### Mapping scenario -> model

- Points (cities) = network nodes (routers or sensors); point 0 = the central server where the tour starts and ends.
- Distance between two points = latency of the link between them (illustrative units, not real measurements).
- Solution = order in which the message visits the nodes (permutation of the ids). The return to the start is implicit.
- Objective = minimize the total latency of the closed tour.

### Simplifications

One message (one route), every node is directly reachable from every other node, and the latency is one fixed value per pair (here: Euclidean distance between the node coordinates). Real networks have changing traffic, link failures, bandwidth limits and many messages at once. All numbers are illustrative.

## Environment

Desktop application in Python (command line + matplotlib charts). The algorithms do not know about the interface: `src/algorithms.py` and `src/cost.py` are plain functions; `src/app.py` only loads data, calls them and shows the result.

```
git clone <repository-url>
cd problem-solving-project
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## How to run

```
python data/generate_tsp.py                                           # (re)create the data
python -m pytest                                                      # run the tests
python -m src.app data/small/small-square-01.json --algorithm brute   # exact, small only
python -m src.app data/medium/tsp-n50.json --algorithm nn2opt --plot  # main algorithm + chart
```

Algorithms: `brute`, `nn`, `nn2opt`.

## Data

Instance format (JSON): a list of points with `id`, `x`, `y`. The solution is a permutation of the ids.

- `data/small/` (correctness, brute force can check them):
  - `small-square-01.json` - 4 points on a square, ids in a crossing order. The optimum is 40 and can be found by hand.
  - `small-network-02.json` - 4 points, the tour [0, 1, 2, 3] has length 5 + 5 + sqrt(13) + sqrt(13) = 17.21.
  - `tsp-n8.json` - 8 random points (seed 1).
- `data/medium/` (behaviour, too big for brute force): `tsp-n50.json`, `tsp-n100.json`, `tsp-n200.json`, random points in a 1000 x 1000 area, generated with seed 42 by `data/generate_tsp.py`.

## Algorithm

**Name and type.** Nearest neighbour + 2-opt improvement. Heuristic (no guarantee of the optimum). References: brute force (exact, small only) and plain nearest neighbour (baseline).

**Idea in plain words.** First build a quick tour: start at the central server and always go to the closest node not visited yet. This is fast but leaves some long edges at the end. Then improve it: look at two edges of the tour, and if removing them and reconnecting the tour the other way (reversing the part between them) makes it shorter, do it. Repeat until no such swap helps.

**Steps.**
1. Start at node 0 and mark it as visited.
2. While there are unvisited nodes: go to the nearest unvisited node.
3. For every pair of non-adjacent edges (a,b) and (c,e) in the tour: if d(a,c) + d(b,e) < d(a,b) + d(c,e), reverse the segment between b and c.
4. Repeat step 3 until a full pass makes no change.
5. Return the tour.

**Input and output.** Input: a list of points (`id`, `x`, `y`). Output: a list with the ids in visiting order; the cost is computed by `tour_length`.

**Strengths and weaknesses.** Very fast (a few milliseconds for 200 nodes in the tests) and always at least as good as plain nearest neighbour. It can get stuck in a local optimum, so it does not guarantee the best tour. Brute force is exact but impossible beyond about 10 nodes ((n-1)! orders).

**Why it fits the scenario.** A monitoring round is repeated often, so a good route found in milliseconds is better than a perfect one found in hours.

## Cost function

`tour_length(points, tour)` returns the total length of the closed tour, including the edge from the last point back to the first. `is_valid_tour(points, tour)` checks that every node appears exactly once. Both are tested in `tests/test_cost.py` against values calculated by hand (17.21 and 40).

## First results (medium instances)

| n | nearest neighbour | nn + 2-opt |
|---|---|---|
| 50 | 6656.17 | 5561.53 |
| 100 | 10126.52 | 7842.61 |
| 200 | 14184.74 | 11462.73 |

On the small instances nn + 2-opt matches the brute-force optimum.

## Small random instances benchmark (100 instances, seed=1)

Tested in `tests/test_against_brute_force.py` against the exact brute-force optimum (`n` between 4 and 8):

- **Nearest neighbour:** exact optimum in 32/100 instances (average gap: 5.17%).
- **Nearest neighbour + 2-opt:** exact optimum in 94/100 instances (average gap: 0.12%).
