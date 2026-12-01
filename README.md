# CampusFit

A Flask application for exploring colleges and developing preference-based comparisons using official College Scorecard data.

**San José State University · CS 122 — Advanced Programming with Python**

**Project partners:** Yug Amol More and Sean Aminov

## Project overview

Students comparing colleges must consider location, tuition, graduation rates, and
student outcomes, often across different sources and reporting years. CampusFit
organizes public U.S. Department of Education College Scorecard information in one
interface. The College Explorer lets students search institutions, combine filters,
and examine available costs and outcomes. Individual college profiles and CSV
downloads use the same normalized local records.

The Decision Simulator lets students set how much affordability, graduation rate,
and earnings matter to them, then ranks colleges with a weighted score and a
Matplotlib chart. This CS 122 final project connects Python web-data access, local
data organization, a Flask interface, and pandas-based analysis and visualization.

## Current project status

| Component | Status | Owner |
|---|---|---|
| College Scorecard data retrieval | Complete | Yug Amol More |
| Local CSV and metadata storage | Complete | Yug Amol More |
| College Explorer | Complete | Yug Amol More |
| Filtering and sorting | Complete | Yug Amol More |
| College profiles and matching CSV export | Complete | Yug Amol More |
| Partner data contract | Complete | Yug Amol More |
| Decision Simulator | Complete | Sean Aminov |
| Weighted college analysis | Complete | Sean Aminov |
| Preference-based rankings | Complete | Sean Aminov |
| Matplotlib visualization | Complete | Sean Aminov |
| Simulator tests | Complete | Sean Aminov |
| Partner integration | Complete | Yug Amol More and Sean Aminov |

## Features

### College Explorer and data workflow

- Official College Scorecard API retrieval of every operating institution in the
  Scorecard (6,196 at the December 1, 2026 refresh).
- Validated local CSV records, separate JSON metadata, and preservation of the
  last usable cache when refresh fails.
- A genuine committed sample for demonstrations without an API key or live access.
- College-name, city, state, institution-type, tuition, graduation-rate, and
  enrollment-range filters that can be combined.
- Individual college profile pages using only the fields already in the data contract.
- CSV export of every matching record in the selected order, regardless of display limit.
- Six sort options and limits of 10, 20, 50, or all matching local records.
- A **Hide colleges with missing data** checkbox that shows only colleges with every
  field available.
- Honest missing-value display, input validation, result counts, and manual refresh.
- Shared Flask/Jinja pages with responsive controls, a horizontally scrollable
  results table, labeled inputs, and visible keyboard focus.

### Decision Simulator

- Adjustable affordability, graduation-rate, and median-earnings weights from 0 to 10,
  turned into percentages that add up to 100%.
- State and institution-type filters that match the College Explorer.
- Configurable result limits of 5, 10 (default), 20, or all ranked colleges.
- The same **Hide colleges with missing data** checkbox as the Explorer.
- Missing-data reporting with considered, excluded, ranked, and displayed counts.
- Ranked comparison results with location, type, tuition, graduation rate, median
  earnings, and the weighted score.
- A top-five Matplotlib bar chart of weighted scores that matches the ranked table.

## Screenshots

![College Explorer with filters](docs/images/college-explorer.png)

*College Explorer with city and enrollment filters, data-source status, and the official sample.*

![Decision Simulator with equal weights and the top-five chart](docs/images/decision-simulator.png)

*Decision Simulator with equal weights on the committed official sample, showing the counts and top-five chart.*

## Technology stack

| Technology | Current use |
|---|---|
| Python 3.10+ | Data workflow, validation, filtering, and application logic |
| Flask and Jinja | Routes, shared templates, and server-rendered pages |
| Requests | HTTP retrieval from the official API |
| pandas | Filtering, min-max scaling, weighted scores, and ranking for the Decision Simulator |
| Matplotlib | Top-five weighted-score bar chart, drawn in memory |
| HTML and CSS | Forms, results, navigation, and responsive layout |
| CSV and JSON | Local college records, metadata, and test fixtures |
| College Scorecard API | Official institution data |
| `unittest` and `unittest.mock` | Automated tests without live API calls |

The direct packages in `requirements.txt` are Flask, requests, pandas, and
Matplotlib. NumPy is installed with pandas and Matplotlib and does the math
underneath them; CampusFit does not import it directly.

## Project structure

```text
CampusFit/
├── app.py
├── college_analysis.py
├── college_data.py
├── college_filters.py
├── college_visualization.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── data/
│   ├── sample_colleges.csv
│   └── sample_metadata.json
├── docs/
│   ├── analysis_method.md
│   ├── data_contract.md
│   └── images/
│       ├── college-explorer.png
│       └── decision-simulator.png
├── templates/
│   ├── base.html
│   ├── explorer.html
│   ├── college_detail.html
│   └── simulator.html
├── static/
│   └── css/
│       └── style.css
└── tests/
    ├── fixtures/
    │   └── scorecard_sample.json
    ├── test_college_analysis.py
    ├── test_college_data.py
    ├── test_college_filters.py
    ├── test_college_visualization.py
    ├── test_explorer_tools.py
    └── test_routes.py
```

- `app.py` handles Flask requests and passes data to templates.
- `college_data.py` retrieves, normalizes, validates, stores, and loads records.
- `college_filters.py` validates query values, filters, sorts, and limits results.
- `college_analysis.py` validates simulator settings, then filters, scores, and ranks
  colleges with pandas.
- `college_visualization.py` draws the top-five weighted-score chart with Matplotlib.
- `data/` contains the committed official sample; generated runtime files stay local.
- `docs/data_contract.md` defines the supported integration interface.
- `docs/analysis_method.md` explains the simulator's scoring method with a worked example.
- `templates/` and `static/` provide shared page structure and styling.
- `tests/` contains deterministic tests and an explicitly synthetic API fixture.

## Setup and installation

Use **Python 3.10 or newer**; the complete application was verified with Python
3.13.1. The commands below use `python`; use your system's `python3` command if needed.

### 1. Clone the repository

```bash
git clone https://github.com/Yug-More/CampusFit.git
cd CampusFit
python -m venv .venv
```

Until the Decision Simulator pull request is merged into `main`, add
`--branch feature/decision-simulator-analysis` to the clone command.

### 2. Activate the virtual environment

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```bat
.venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Optionally configure live refresh

**An API key is optional for viewing local data and required for live refresh.**
Obtain a private key through the [official API documentation](https://collegescorecard.ed.gov/data/api-documentation/).
Set it in the terminal before starting Flask.

macOS/Linux:

```bash
export COLLEGE_SCORECARD_API_KEY="your_api_key_here"
```

Windows PowerShell:

```powershell
$env:COLLEGE_SCORECARD_API_KEY="your_api_key_here"
```

Windows Command Prompt:

```bat
set COLLEGE_SCORECARD_API_KEY=your_api_key_here
```

Never commit a key or environment file. The application reads this variable with
`os.environ.get`; it does not automatically read `.env` files. Requests send the
key in the `X-Api-Key` header, and local data files never contain it.

### 5. Start the application

```bash
python app.py
```

Open [College Explorer](http://127.0.0.1:5000/explorer) or the
[Decision Simulator](http://127.0.0.1:5000/simulator). The home route redirects to
the Explorer. Debug mode is disabled.

## Using CampusFit

The Explorer has **15 functional widgets**: eleven input, select, and checkbox controls
and the Apply Filters, Export Matching Results, Reset Filters, and Refresh Data buttons.
Navigation links, static text, and result tables are not included in that count.

| Control | Behavior |
|---|---|
| College name | Case-insensitive partial matching; surrounding spaces are ignored |
| City | Case-insensitive partial matching; surrounding spaces are ignored |
| State | All states or a state present in the loaded data; options are alphabetical |
| Institution type | All types or one ownership type present in the loaded data |
| Maximum in-state tuition | Non-negative dollar amount, including fees; matches values at or below it |
| Minimum graduation rate (%) | A percentage from 0–100; matches rates at or above it |
| Minimum student enrollment | Non-negative lower enrollment bound, inclusive |
| Maximum student enrollment | Non-negative upper enrollment bound, inclusive |
| Sort results | Name A–Z; in-state tuition low–high or high–low; graduation rate, median earnings, or student size high–low |
| Results limit | 10, 20 (default), 50, or All matching local records |
| Hide colleges with missing data | Checkbox, off by default; shows only colleges with no Not available fields |
| Apply Filters | Submits a GET form and preserves selections in the URL and form |
| Export Matching Results | Downloads all matching records with the current filters and sort order; ignores the display limit |
| Reset Filters | Submits an empty GET form to `/explorer`; restores name sorting and the 20-result limit |
| Refresh Data | Submits a separate POST request; saves validated data and redirects to the default Explorer on success |

Filters combine, then sorting and the display limit apply. The page reports loaded,
matching, and displayed counts, plus data source and UTC retrieval time. Filtering
never calls the API and does not change saved records.

The tuition filter uses **in-state tuition only**, never a combination with
out-of-state tuition. Active tuition and graduation filters exclude unavailable
values, even when their threshold is zero. Graduation input is converted from a
percentage to a fraction: 60 is compared with 0.60. Enrollment bounds are inclusive;
missing enrollment is excluded only when a valid enrollment bound is active.
The minimum must not exceed the maximum. If it does, both enrollment bounds are
ignored with a message, while other filters remain active. Numeric sorts put missing
values last in either direction, using college name to break ties.

Invalid numeric filters are ignored with a message. Unknown state/type selections
are ignored; unknown sort/limit values fall back to name/20. Other valid filters
still apply. Empty matches show guidance. Reset clears filters without erasing data.
If refresh has no key or fails, the page explains the problem and continues using
available local data without exposing raw request details.

### College profiles and CSV downloads

Select an institution name in the results table to open `/college/<school_id>`.
The profile shows name, city, state, ownership type, enrollment, both tuition
amounts, graduation rate, and median earnings from the existing local loader.
Formatting and missing-value display match the Explorer. Use **Back to College
Explorer** to retain the submitted filters, sort, and limit. Profiles do not make
live requests. IDs outside the currently loaded dataset return a helpful HTTP 404.

**Export Matching Results** submits the same filter form to `/explorer/export`.
The download includes all matching records in the chosen sort order, even when
only 10 results are displayed. Submitted form values are validated exactly as in
the Explorer; invalid values are ignored using the same defaults. The download is
named `campusfit_colleges.csv`, has a CSV header with the normalized columns below,
and is created in memory without a permanent server file. Money and enrollment
remain numeric, graduation rates remain fractions from 0 to 1, and missing values
remain blank. CSV quoting preserves commas, quotation marks, and line breaks.

Profiles and exports use only the limited currently loaded dataset. A profile may
become unavailable after a refresh, and export does not download more institutions.
Neither feature adds ranking, scoring, or simulator behavior.

Example reproducible URL:

[Arizona public institutions with tuition and graduation filters](http://127.0.0.1:5000/explorer?name=Arizona&state=AZ&institution_type=Public&maximum_tuition=13000&minimum_graduation=60&sort=tuition_asc&limit=10)

### Short demonstration

1. Open College Explorer and identify the official College Scorecard source.
2. Show the current data source, retrieval time, and loaded count.
3. Search for `Arizona`.
4. Combine State `AZ`, City `Tempe`, and enrollment bounds of 60,000–70,000
   (enter `60000` and `70000`, without commas).
5. Open a matching college profile and return with the back link.
6. Change the sorting method and result limit, then use Export Matching Results.
   Explain that the CSV includes every matching record, not only displayed rows.
7. Use Reset Filters to restore the default view.
8. Explain the sample fallback and use Refresh Data: without a key it shows setup
   guidance; with a key it downloads every operating institution in the College
   Scorecard, which takes about a minute.

## Using the Decision Simulator

Open the [Decision Simulator](http://127.0.0.1:5000/simulator) from the navigation bar.

1. Set the affordability, graduation-rate, and median-earnings weights from 0 to 10.
   A higher number means that factor matters more, and 0 ignores it.
2. Optionally choose a state, an institution type, the number of results, and whether
   to hide colleges with missing data.
3. Select **Calculate Rankings**. The settings stay in the URL and the form.
4. Read the weight percentages and the considered, excluded, ranked, and displayed counts.
5. Compare the top-five chart with the ranked table, then change the weights to try
   a different what-if choice.
6. Select **Reset** to return to equal weights of 5 and 10 results.

| Control | Behavior |
|---|---|
| Affordability weight | 0–10; lower in-state tuition scores higher |
| Graduation rate weight | 0–10; higher graduation rate scores higher |
| Median earnings weight | 0–10; higher median earnings score higher |
| State | All states or a state present in the loaded data |
| Institution type | All types or one ownership type present in the loaded data |
| Number of results | 5, 10 (default), 20, or All ranked colleges |
| Hide colleges with missing data | Checkbox, off by default; leaves out colleges with any missing field before ranking |
| Calculate Rankings | Submits a GET form and keeps the selections in the URL and form |
| Reset | Submits an empty GET form to `/simulator`; restores equal weights and 10 results |

Each factor is scaled from 0 to 100 within the current list, then combined using the
weight percentages. Colleges missing a value for a factor with a weight above 0 are
left out and counted; missing values in unweighted factors show as **Not available**.
All-zero weights, negative weights, weights above 10, and non-numbers show a message
instead of rankings. The [analysis method](docs/analysis_method.md) explains every
formula with a worked example. Scores reflect the selected priorities; they are not
an official measure of college quality.

Example reproducible URL:

[Affordability-focused ranking of Texas public institutions](http://127.0.0.1:5000/simulator?affordability=8&graduation=3&earnings=2&state=TX&institution_type=Public&limit=5)

### Presentation demonstration

1. Run the College Explorer short demonstration above.
2. Open the Decision Simulator with the default equal weights. Point out the weight
   percentages, the considered and excluded counts, the chart, and the ranked table.
3. Set affordability to 10 and the other weights to 0. Lower-cost colleges such as
   Tarrant County College District move to the top.
4. Set median earnings to 10 and the other weights to 0. Universities with higher
   earnings, such as The University of Texas at Austin, move to the top.
5. Choose State `TX` and Institution type `Public` to compare a smaller group.
6. Set all three weights to 0 to show the validation message, then use Reset.
7. Explain one score with the worked example in the
   [analysis method](docs/analysis_method.md).

<a id="official-source-and-verified-fields"></a>

## Data source and field definitions

Data comes from the **U.S. Department of Education College Scorecard**:

- [Official API documentation](https://collegescorecard.ed.gov/data/api-documentation/)
- [Official data dictionary](https://collegescorecard.ed.gov/files/CollegeScorecardDataDictionary.xlsx)
- [Institution-level technical documentation](https://collegescorecard.ed.gov/files/InstitutionDataDocumentation.pdf)

The schools endpoint is `https://api.data.gov/ed/collegescorecard/v1/schools`.
Fields and cohort definitions were verified on November 5, 2026.

| Information | Normalized column | Meaning |
|---|---|---|
| Institution ID and name | `school_id`, `name` | IPEDS UNITID and institution name |
| Location | `city`, `state` | City and state abbreviation |
| Institution type | `institution_type` | Public, Private nonprofit, or Private for-profit |
| Student size | `student_size` | Undergraduate certificate/degree-seeking enrollment |
| In-state tuition | `tuition_in_state` | In-state tuition and fees in dollars |
| Out-of-state tuition | `tuition_out_of_state` | Out-of-state tuition and fees in dollars |
| Graduation rate | `graduation_rate` | Applicable first-time, full-time completion rate within 150% of normal time |
| Median earnings | `median_earnings` | Annual earnings of working, non-enrolled federal-aid recipients ten years after entry |

Tuition is not net price or total living cost. Graduation uses the four-year
150%-time measure when available, otherwise the less-than-four-year measure; they
are not averaged. Earnings cover undergraduate Title IV aid recipients, not all
students or only graduates, and do not predict an individual's salary.

At verification, the most-recent dictionary mapped completion to fall 2019 /
2019–20 entry cohorts for four-year institutions and fall 2022 / 2022–23 for shorter
institutions, reported in IPEDS 2025–26. Earnings pooled 2011–12 and 2012–13 entry
cohorts, measured in 2022 and 2023 and adjusted to 2024 dollars. The `latest` fields
can mix reporting years and change with new releases.

Missing, suppressed, invalid, nonfinite, or out-of-range numerical values remain
missing (`None` in Python, blank in CSV). Missing text becomes an empty string.
The interface displays **Not available**; genuine zeroes stay zeroes. Money uses
dollar signs and commas, enrollment uses commas, and graduation rates use
percentages without altering stored values. See the [data contract](docs/data_contract.md)
for exact API mappings, Python types, and validation rules.

## Data workflow

1. Request only the 11 required source fields for currently operating institutions.
2. Normalize ownership labels, text, and numerical measures.
3. Validate records, skip missing IDs/names, and retain the first valid record per ID.
4. Prepare validated CSV data and separate JSON metadata before publishing them.
5. Preserve the last valid cache after network, response, validation, or ordinary write failures.
6. Use the committed official sample when no usable runtime CSV exists.
7. Load typed records for Flask, then apply local filters, sorting, and display limits.

Live retrieval uses `school.operating=1` and the documented
`sort=latest.student.size:desc`. It starts at page 0, requests 100 records per page,
and continues until a short or empty page or the reported total, with a safety limit
of 100 pages (10,000 institutions). Each request has a 20-second timeout. This
downloads **every operating institution in the College Scorecard**, including online
and small specialty institutions. The December 1, 2026 refresh saved 6,196 institutions
in 62 requests and took about a minute. The College Scorecard covers institutions in
federal student aid programs, so it is not a list of every U.S. school.

Runtime files are `data/colleges.csv` and `data/metadata.json`, both ignored by Git.
Fallback files are [sample_colleges.csv](data/sample_colleges.csv) and
[sample_metadata.json](data/sample_metadata.json), both committed. A usable runtime
CSV takes priority even without a key. Invalid/missing metadata does not discard
usable records; retrieval details are then shown as unavailable.

CSV headers, in order:

```text
school_id,name,city,state,institution_type,student_size,tuition_in_state,tuition_out_of_state,graduation_rate,median_earnings
```

Metadata contains `source`, `endpoint`, `retrieved_at` (ISO 8601 UTC), `record_count`,
`requested_fields`, and `scope_or_limit`. Retrieval time is not a measure's reporting year.

The official sample contains 40 records: the 30 largest operating institutions plus
10 operating private institutions by ascending ID for ownership and missing-value
variety. It covers 16 states (AL, AZ, CA, FL, GA, ID, IN, MD, MI, NH, OH, PA, TX, UT,
VA, WV) and all three ownership types. It was retrieved November 5, 2026 Pacific time
(`2026-11-06T00:33:21.684883+00:00` UTC), with rows stored alphabetically by name.
Two small sample requests used the optional public exploratory `DEMO_KEY`, permitted
by the [api.data.gov developer manual](https://api.data.gov/docs/developer-manual/)
within its 30/hour and 50/day per-IP limits. It is never an application default.

## Testing

From the repository root with dependencies installed:

```bash
python -m unittest discover -s tests -v
```

**166 tests pass.** Tests use small synthetic fixtures and mocked requests; they do
not make live API calls. Coverage includes normalization, ownership codes, API
responses and failures, pagination limits, CSV/metadata storage, cache preservation,
sample fallback, portable paths, filters, sorting, limits, validation, Flask routes,
HTML escaping, missing-value/metadata display, college profiles, city/enrollment
filters, in-memory matching CSV exports, weighted scoring, missing-data exclusions,
simulator settings and pages, the score chart, and the missing-data checkbox.

Yug verified the Explorer in a clean clone with Python 3.13.2. The complete
application was then verified in a fresh clone of `feature/decision-simulator-analysis`
with a new Python 3.13.1 virtual environment: `requirements.txt` installed, all tests
passed, and without an API key the committed sample loaded and the Explorer,
profiles, CSV export, simulator rankings, chart, and validation messages worked.
Desktop and 390-pixel layouts, keyboard focus, labels, table headings, and control
behavior were checked manually in a browser; these are separate from the unit tests.

### Yug's responsibility checklist

- [x] Official web-data access, documented fields, and bounded retrieval.
- [x] Validated local CSV, metadata JSON, and committed sample fallback.
- [x] College Explorer with fourteen functional widgets and updated results/counts.
- [x] Honest missing-data handling and portable file paths.
- [x] Installation, run, API-key, test, demo, and integration instructions.
- [x] Limitations and future improvements documented; Sean's unfinished work identified.

This checks Yug's supplied responsibilities, not a final course grade or completion
of Sean's portion.

### Sean's responsibility checklist

- [x] Weighted college analysis with pandas, using the shared loader without changing records.
- [x] Decision Simulator with adjustable weights, filters, result limits, and validation.
- [x] Ranked results with considered, excluded, ranked, and displayed counts.
- [x] Top-five Matplotlib chart that matches the ranked table.
- [x] Analysis, simulator, and chart tests.
- [x] Analysis method documentation and README updates.
- [x] Full College Scorecard refresh and a missing-data checkbox on both pages.

## Partner integration

The Decision Simulator reads normalized records through Yug's existing loader instead
of repeating API retrieval or CSV parsing:

```python
from college_data import get_available_college_data

records, metadata, source, message = get_available_college_data()
```

The loader performs local reads only and returns all records before Explorer
filters. The [data contract](docs/data_contract.md) defines its optional directory
parameter, exact return values, missing-data policy, types, paths, and an example.
The simulator also reuses `get_filter_options` for its state and institution-type
choices. The analysis copies records into a pandas table, keeps missing values
missing, and builds result rows from copies, so the loader's records never change.
An empty dataset shows a message, and the simulator's missing-data policy is
documented in the [analysis method](docs/analysis_method.md).

## Limitations

- A full refresh makes about 62 API requests and takes about a minute. Without a
  refresh, the app uses the 40-institution sample.
- The full dataset includes many small and specialty institutions. About half are
  missing at least one field (3,027 of 6,196 have every field), which the **Hide
  colleges with missing data** checkbox can leave out. Small schools can also report
  extreme values, such as $0 tuition or a 100% graduation rate from a small group of
  students.
- Official records can have missing or suppressed measures, and different measures
  may describe different populations and reporting years.
- The local CSV workflow does not coordinate simultaneous refreshes or provide a
  transaction across CSV and metadata after abrupt process interruption. Use one
  local application process.
- College comparisons support personal decisions; they do not objectively establish
  one institution as the best for every student.
- Decision Simulator rankings depend on the chosen weights and filters, score only
  tuition, graduation rate, and earnings, and are relative to the current list.
- Colleges missing a weighted measure are excluded from simulator rankings, so some
  institutions may not appear.

## Roadmap

- [x] Flask application foundation
- [x] College Scorecard data workflow
- [x] Official sample-data fallback
- [x] College Explorer filters and sorting
- [x] College profiles, city/enrollment filters, and matching CSV export
- [x] Partner data contract
- [x] Weighted scoring model
- [x] Decision Simulator
- [x] Matplotlib comparisons
- [x] Partner integration
- [x] Full College Scorecard refresh of every operating institution
- [ ] Final presentation

Later improvements could include per-metric reporting-year information, net price or
financial aid as additional simulator factors, and a minimum-enrollment option for
the simulator.

## Contributors

- [Yug Amol More](https://github.com/Yug-More) — College Explorer, College Scorecard
  retrieval, local data workflow, filtering, testing, and integration contract.
- [Sean Aminov](https://github.com/SeanAminov) — Decision Simulator, data analysis,
  weighted scoring, visualization, testing, and simulator documentation.

## License

CampusFit is licensed under the [MIT License](LICENSE).
