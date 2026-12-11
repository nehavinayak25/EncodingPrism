# EncodingPrism datasets

Six small synthetic datasets used by EncodingPrism. Each one is built so that one encoding effect shows up clearly. Every file has one row per point, the feature columns in their original units, and a `label` column (0 or 1).

| File | Name | Story used in the tool | Points | Features | Labels | How the label is set |
|---|---|---|---|---|---|---|
| `box_in_ring.csv` | Box in ring | chai quality | 36 | 2 | 0 = Not good, 1 = Good | Class 1 (good) fills a central box: brew time 2.8 to 4.3 min and sugar 1.1 to 2.9 spoons. Class 0 (not good) surrounds it. |
| `ratio.csv` | Ratio | sweet or savoury recipe | 30 | 2 | 0 = Savoury, 1 = Sweet | Class depends only on the ratio sugar/salt: class 1 (sweet) has ratio 1.6 to 2.7, class 0 (savoury) has ratio 0.35 to 0.57, at many different scales. |
| `xor.csv` | XOR | jacket comfort | 32 | 2 | 0 = Uncomfortable, 1 = Comfortable | Class 1 (comfortable) is a warm jacket on a cold day or a light jacket on a hot day; class 0 is the mixed cases. |
| `sparse_8d.csv` | Sparse 8-D | machine fault | 60 | 8 | 0 = Normal, 1 = Fault | Eight sensor features. Class 1 (fault) occurs exactly when vibration >= 12 mm/s and temperature >= 71 C; the other six features carry no class information. |
| `two_cycle_periodic.csv` | Two-cycle periodic | metro crowd | 48 | 2 | 0 = Normal, 1 = Crowded | Class 1 (crowded) when hour of day is in [5, 9) or [17, 21); temperature is irrelevant. The label has two cycles across the hour range. |
| `scaled_copies.csv` | Scaled copies | order size | 36 | 2 | 0 = Small order, 1 = Bulk order | Both classes use the same direction range (angle 0.3 to 1.25 rad); class 0 (small order) has length 1 to 3 kg, class 1 (bulk order) 5 to 9 kg. |

The `two_cycle_periodic` and `scaled_copies` files were generated with a seeded random number generator (seed 2027); see `gen.js` in the repository. The values are rounded to one decimal place.
