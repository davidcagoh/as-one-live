# Paired Path-Efficiency Comparisons

Qualifying games are matched with at least four total rounds. Model repetitions are averaged within canonical starting pair. Bootstrap: seed 20251205, 5000 repetitions, two-sided 95% percentile intervals.

| Embedding | Model population | Paired starts | Mean difference | 95% CI |
|---|---|---:|---:|---:|
| MiniLM | deepseek-deepseek | 3 | +0.153 | [+0.082, +0.202] |
| MiniLM | sol-sol | 4 | +0.493 | [+0.389, +0.597] |
| MiniLM | glm-glm | 13 | +0.197 | [+0.017, +0.365] |
| MiniLM | deepseek-glm | 23 | +0.149 | [+0.045, +0.248] |
| MiniLM | glm-sol | 27 | +0.130 | [+0.035, +0.222] |
| MiniLM | sol-glm | 24 | +0.083 | [-0.011, +0.182] |
| MiniLM | deepseek-sol | 25 | +0.035 | [-0.062, +0.138] |
| MiniLM | glm-deepseek | 24 | +0.086 | [-0.019, +0.183] |
| MiniLM | sol-deepseek | 23 | +0.105 | [-0.001, +0.207] |
| Word2Vec | deepseek-deepseek | 2 | +0.122 | [+0.063, +0.182] |
| Word2Vec | sol-sol | 3 | +0.387 | [+0.326, +0.506] |
| Word2Vec | glm-glm | 10 | +0.149 | [-0.021, +0.313] |
| Word2Vec | deepseek-glm | 18 | +0.137 | [+0.030, +0.240] |
| Word2Vec | glm-sol | 23 | +0.126 | [+0.031, +0.221] |
| Word2Vec | sol-glm | 18 | +0.150 | [+0.069, +0.232] |
| Word2Vec | deepseek-sol | 20 | +0.012 | [-0.087, +0.112] |
| Word2Vec | glm-deepseek | 20 | +0.102 | [-0.015, +0.215] |
| Word2Vec | sol-deepseek | 17 | +0.072 | [-0.020, +0.156] |
| GloVe | deepseek-deepseek | 2 | -0.062 | [-0.069, -0.054] |
| GloVe | sol-sol | 3 | +0.486 | [+0.381, +0.671] |
| GloVe | glm-glm | 10 | +0.134 | [+0.005, +0.245] |
| GloVe | deepseek-glm | 19 | +0.172 | [+0.085, +0.253] |
| GloVe | glm-sol | 24 | +0.099 | [+0.011, +0.182] |
| GloVe | sol-glm | 20 | +0.122 | [+0.009, +0.233] |
| GloVe | deepseek-sol | 22 | +0.036 | [-0.043, +0.117] |
| GloVe | glm-deepseek | 20 | +0.126 | [+0.024, +0.229] |
| GloVe | sol-deepseek | 19 | +0.111 | [+0.011, +0.209] |

Positive point estimates: 26/27.
Intervals excluding zero: 18/27.
