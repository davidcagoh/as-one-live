# Sol-A / DeepSeek-B Top-Up Staging

Run: `cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-ddb6307b-4d1df4c8`

## Stage 1 — Dry

- Size: 3 starts, one repetition, one worker.
- Gate criteria set before execution: 3/3 complete; zero result errors; every
  call carries usage; zero unparseable successful responses; at most 20%
  both-invalid rounds; productive non-looping traces; reconciled cost.
- Measurements: 3/3 complete and matched; 14/14 calls carry usage; zero
  errors; zero both-invalid rounds; cost USD 0.0023346; mean latency 843.7 ms
  and p95 1409.4 ms.
- Result: **PASS**.

All three raw records were read:

- `Family`/`Bear`: five total rounds, moving through family and household
  terms to `spouse`/`spouse`.
- `Family #`/`sea#`: three total rounds, moving through water and otter
  associations to `river`/`river`.
- `bed`/`play`: immediate round-2 match on `room`.

## Stage 2 — Canary

- Size: 8 starts, three repetitions, two workers.
- Gate criteria: 24/24 complete; zero errors; complete usage; zero
  unparseable successful responses; at most 20% both-invalid rounds;
  productive non-looping traces; reconciled cost.
- Measurements: 24/24 matched, 24 distinct units across 8 starts; 172/172
  calls carry usage; zero errors and zero both-invalid rounds; cost USD
  0.0295156; mean 4.542 total rounds; mean latency 783.4 ms and p95 1215.0 ms.
- Result: **PASS**.

New records read:

- `dog`/`bin`: waste-to-recycling path ending at `reuse`/`reuse`.
- `big`/`cat`: animal and sound associations culminating in `rage`/`rage`.
- `dog`/`car`: chase-to-transport path ending at `seat`/`seat`.
- `Tree`/`blue`: spruce-to-conifer path ending at `pine`/`pine`.

## Stage 3 — Half

- Size: 27 starts, three repetitions, two workers per orientation.
- Concurrency: both orientations ran simultaneously for the first time.
- Gate criteria: 81/81 complete; zero errors; complete usage; zero
  unparseable successful responses; at most 20% both-invalid rounds;
  reconciled cost; no stall or rate-limit traceback.
- Measurements: 81/81 matched across 27 starts; 610/610 calls carry usage;
  zero errors and zero both-invalid rounds; cost USD 0.106529; mean 4.716
  total rounds; mean latency 788.0 ms and p95 1217.4 ms.
- Result: **PASS**.

New records read:

- `flour`/`bumble`: immediate round-2 match on `bee`.
- `hot`/`blue`: temperature-to-storm path ending at `twister`.
- `red`/`foot`: textile-to-cleaning path ending at `perfect`.
- `fire`/`garden`: water-to-spring path ending at `spring`.

## Stage 4 — Full

- Size: 53 starts, three repetitions, 159 units, two workers per orientation.
- Gate criteria: 159/159 complete; 53 distinct starts; repetitions 1-3;
  zero errors; complete usage; zero unparseable successful responses; at most
  20% both-invalid rounds; reconciled cost; no stall or rate-limit traceback.
- Measurements: 159/159 matched across 53 starts and all three repetitions;
  1090/1090 calls carry usage; zero errors and zero both-invalid rounds; cost
  USD 0.1883192; mean 4.390 total rounds; mean latency 786.1 ms and p95
  1200.4 ms.
- Result: **PASS**.

New records read:

- `laptop`/`puppy`: device-to-screen then leak-association path ending at
  `leak`.
- `apple`/`dog`: treat-to-fruit path ending at `fruit`.
- `beach`/`sun`: immediate round-3 match on `pool`.
- `one`/`nose`: face-to-vision path ending at `vision`.
