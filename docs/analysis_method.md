# Decision Simulator analysis method

The Decision Simulator ranks colleges by what matters most to the user. It reads
the normalized records from the existing data loader (see the
[data contract](data_contract.md)) and never changes them. The final score reflects
the user's chosen priorities. It is not an official measure of college quality and
does not predict admission, success, salary, or satisfaction.

The scoring code is in `college_analysis.py`, and the chart code is in
`college_visualization.py`.

## Inputs

| Field | Allowed values | Default |
|---|---|---|
| Affordability weight | 0 to 10 | 5 |
| Graduation rate weight | 0 to 10 | 5 |
| Median earnings weight | 0 to 10 | 5 |
| State | All states, or a state in the loaded data | All states |
| Institution type | All types, or a type in the loaded data | All institution types |
| Number of results | 5, 10, 20, or All | 10 |
| Hide colleges with missing data | Checked or not | Not checked |

The form uses a GET request, so the chosen values appear in the URL and stay in the
form after each calculation. A weight of 0 turns that factor off.

Each factor uses one field from the data contract:

- **Affordability:** `tuition_in_state` (in-state tuition and fees)
- **Graduation rate:** `graduation_rate` (completion within 150% of normal time)
- **Median earnings:** `median_earnings` (ten years after entry)

## Step 1: Apply the filters

The state and institution type filters keep exact matches, the same way the College
Explorer does. The dropdown choices come from the loaded data, and an unknown
selection is ignored with a message. When **Hide colleges with missing data** is
checked, any college with a missing field (city, state, type, enrollment, either
tuition amount, graduation rate, or earnings) is removed first, so nothing in the
results shows Not available. The colleges left after filtering are the colleges
**considered**.

## Step 2: Leave out colleges missing weighted data

A college is excluded when it is missing a value for any factor with a weight above
0. Missing data in a factor with a weight of 0 does not exclude the college; the
table just shows that value as **Not available**. Missing values are never treated
as zero, but a real $0 tuition still counts as a value. The page reports how many
colleges were excluded.

## Step 3: Scale each factor from 0 to 100

Each weighted factor uses min-max normalization within the colleges still in the
list. The lowest value becomes 0 and the highest becomes 100:

```text
graduation score = (rate - lowest rate) / (highest rate - lowest rate) * 100
earnings score   = (earnings - lowest earnings) / (highest earnings - lowest earnings) * 100
```

Lower tuition is better, so the affordability formula is flipped:

```text
affordability score = (highest tuition - tuition) / (highest tuition - lowest tuition) * 100
```

If every college in the list has the same value for a factor, there is nothing to
compare, so each of them gets a neutral score of **50** instead of dividing by zero.
This also happens when only one college is left.

Because the scale depends on the list, the same college can score differently after
the filters change.

## Step 4: Turn the weights into percentages

```text
weight share = weight / (affordability weight + graduation weight + earnings weight)
```

For example, weights of 2, 1, and 1 become 50%, 25%, and 25%. If all three weights
are 0, the page asks for at least one weight above zero and ranks nothing. Negative
weights, weights above 10, and non-numbers are rejected with a message.

## Step 5: Calculate the final weighted score

```text
final score = affordability score * affordability share
            + graduation score    * graduation share
            + earnings score      * earnings share
```

Scores keep full precision for ranking and are rounded to one decimal place only on
the page. Colleges are sorted from the highest score to the lowest, and ties are
ordered by name. The number-of-results setting then limits how many rows appear.

## Example calculation

These are made-up example values, not real colleges.

| College | In-state tuition | Graduation rate | Median earnings |
|---|---|---|---|
| Example A | $10,000 | 50% | $40,000 |
| Example B | $20,000 | 90% | $70,000 |
| Example C | $30,000 | 70% | $55,000 |

Category scores (lowest tuition $10,000, highest $30,000; and so on):

| College | Affordability | Graduation | Earnings |
|---|---|---|---|
| Example A | (30,000 - 10,000) / 20,000 * 100 = 100 | 0 | 0 |
| Example B | (30,000 - 20,000) / 20,000 * 100 = 50 | 100 | 100 |
| Example C | 0 | 50 | 50 |

With weights of 2, 1, and 1 (shares of 50%, 25%, and 25%):

- Example B: 50 * 0.50 + 100 * 0.25 + 100 * 0.25 = **75.0**
- Example A: 100 * 0.50 + 0 * 0.25 + 0 * 0.25 = **50.0**
- Example C: 0 * 0.50 + 50 * 0.25 + 50 * 0.25 = **25.0**

The ranking is B, A, C. The automated tests check this same example.

## Visualization

After a successful ranking, Matplotlib draws a horizontal bar chart of the top five
final scores, or fewer when fewer colleges are ranked. The highest score is at the
top, each bar is labeled with the same rounded score shown in the table, and long
names wrap onto more than one line. The chart is drawn in memory with a Matplotlib
`Figure` and embedded in the page as a PNG, so no image files are saved and no
shared figure is left open. Its alternative text lists each charted college and
score. No chart appears when the settings are invalid or no college can be ranked.

## Limitations

- Rankings depend entirely on the chosen weights and filters.
- Only three measures are scored. Net price, financial aid, location, programs, and
  campus life are not included.
- Colleges missing a weighted measure are left out, which can remove some
  institutions from a comparison.
- College Scorecard measures can come from different reporting years and describe
  different groups of students (see the
  [README](../README.md#official-source-and-verified-fields)).
- Min-max scores are relative to the current list, so a score of 100 means the best
  value in this list, not the best overall.
- Without a refresh, the app uses the committed 40-institution sample. A refresh loads
  every operating institution in the College Scorecard, including small specialty
  schools. Their extreme values, such as $0 tuition or a 100% graduation rate from a
  small group of students, can stretch the 0 to 100 scale and rise to the top.
