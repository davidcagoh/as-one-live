# DeepSeek-A / Sol-B Top-Up Staging

Run: `cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-ddb6307b-a94c8ecd`

## Stage 1 — Dry

- Size: 3 starts, one repetition, one worker.
- Gate criteria set before execution: 3/3 complete; zero result errors; every
  call carries usage; zero unparseable successful responses; at most 20%
  both-invalid rounds; productive non-looping traces; reconciled cost.
- Measurements: 3/3 complete and matched; 16/16 calls carry usage; zero
  errors; zero both-invalid rounds; cost USD 0.0027315; mean latency 781.0 ms
  and p95 1226.6 ms.
- Result: **PASS**.

All three raw records were read:

- `Family`/`Bear`: six total rounds, moving through family and maternal terms
  to `spouse`/`spouse`.
- `Family #`/`sea#`: three total rounds, moving through cruise and ocean terms
  to `ship`/`ship`.
- `bed`/`play`: immediate round-2 match on `room`.

## Stage 2 — Canary

- Size: 8 starts, three repetitions, two workers.
- Gate criteria: 24/24 complete; zero errors; complete usage; zero
  unparseable successful responses; at most 20% both-invalid rounds;
  productive non-looping traces; reconciled cost.
- Measurements: 24/24 matched, 24 distinct units across 8 starts; 140/140
  calls carry usage; zero errors and zero both-invalid rounds; cost USD
  0.0238187; mean 3.917 total rounds; mean latency 812.7 ms and p95 1230.8 ms.
- Result: **PASS**.

New records read:

- `dog`/`bin`: food-to-compost path ending at `compost`/`compost`.
- `big`/`cat`: immediate round-2 match on `tiger`.
- `dog`/`car`: chase-to-racing path ending at `kentucky`/`kentucky`.
- `Tree`/`blue`: sky-to-conifer path ending at `conifer`/`conifer`.

## Stage 3 — Half

- Size: 27 starts, three repetitions, two workers per orientation.
- Concurrency: both orientations ran simultaneously for the first time.
- Gate criteria: 81/81 complete; zero errors; complete usage; zero
  unparseable successful responses; at most 20% both-invalid rounds;
  reconciled cost; no stall or rate-limit traceback.
- Measurements: 81/81 matched across 27 starts; 556/556 calls carry usage;
  zero errors and zero both-invalid rounds; cost USD 0.0963993; mean 4.395
  total rounds; mean latency 799.4 ms and p95 1219.0 ms.
- Result: **PASS**.

New records read:

- `flour`/`bumble`: flower-to-dental path ending at `cavity`.
- `hot`/`blue`: immediate round-2 match on `fire`.
- `red`/`foot`: textile-to-coat path ending at `coat`.
- `fire`/`garden`: wall-to-gymnastics path ending at `gymnastics`.

## Stage 4 — Full

- Size: 53 starts, three repetitions, 159 units, two workers per orientation.
- Gate criteria: 159/159 complete; 53 distinct starts; repetitions 1-3;
  zero errors; complete usage; zero unparseable successful responses; at most
  20% both-invalid rounds; reconciled cost; no stall or rate-limit traceback.
- Measurements: 159/159 matched across 53 starts and all three repetitions;
  1090/1090 calls carry usage; zero errors and zero both-invalid rounds; cost
  USD 0.1887275; mean 4.396 total rounds; mean latency 786.4 ms and p95
  1214.5 ms.
- Result: **PASS**.

New records read:

- `laptop`/`puppy`: device-to-animal path ending at `animal`.
- `apple`/`dog`: collar-to-chew path ending at `chew`.
- `beach`/`sun`: beach-to-umbrella path ending at `umbrella`.
- `one`/`nose`: blood-to-juice path ending at `juice`.
