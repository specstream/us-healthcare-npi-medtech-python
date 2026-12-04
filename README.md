# New US health care providers, hospitals, home health and FDA device clearances in Python

Python recipes for four US health care datasets, kept by [SpecStream](https://specstream.ai/data/new-health-providers?src=gh-npi-medtech), the live web data engine: every new NPI from the NPPES register by state and specialty, Medicare hospitals with their star ratings and payment penalties, Medicare home health agencies with their quality scores, and FDA 510(k) and PMA device decisions. Every row carries the official record it was read from. Standard library only, no key for the free sample.

| Dataset | Rows on December 2, 2026 | Period | Page |
|---|---|---|---|
| New health care providers (NPIs) | 90,756 in California, 39,228 in Texas, one list per state and specialty | NPIs issued November 15, 2025 to November 14, 2026 | [/data/new-health-providers](https://specstream.ai/data/new-health-providers) |
| US hospitals | 5,435 | Medicare records as of October 26, 2026 | [/data/hospitals](https://specstream.ai/data/hospitals) |
| US home health agencies | 12,409 | Medicare records as of September 21, 2026 | [/data/home-health](https://specstream.ai/data/home-health) |
| FDA device clearances and approvals | 11,085 | 510(k) and PMA decisions December 2, 2024 to November 22, 2026 | [/data/fda-clearances](https://specstream.ai/data/fda-clearances) |

Each recipe prints its list's live count first, so you see today's number.

## Run

```bash
git clone https://github.com/specstream/us-healthcare-npi-medtech-python
cd us-healthcare-npi-medtech-python

python recipes/new_health_providers.py       # no key, no install
python recipes/hospitals.py
python recipes/home_health.py
python recipes/fda_clearances.py
```

```
FDA device clearances and approvals: 11,085 rows, FDA 510(k) and PMA decisions dated December 2, 2024 to November 22, 2026
https://specstream.ai/data/fda-clearances

Decision date  Number        Pathway  Device name                               Applicant                          Panel                     Applicant state
2026-11-22     K263868       510(k)   Heel Incision Safety Lancet (SteriHeel,   SteriLance Medical (Suzhou), Inc.  General, Plastic Surgery
...
```

Without a key, each prints the 10 newest rows. Narrow any dataset by state, specialty, ownership, rating, review panel or year:

```bash
python find_lists.py texas --family npi
#    39,228  $   472.28  /data/new-health-providers/state/texas
#    11,379  $   193.79  /data/new-health-providers/practices/texas
python find_lists.py "nurse practitioner" --family npi
#     2,018  $   100.18  /data/new-health-providers/state/florida/specialty/family-nurse-practitioner
python find_lists.py florida --family home-health
#     1,157  $    57.85  /data/home-health/state/florida
#       811  $    40.55  /data/home-health/state/florida/for-profit
python find_lists.py orthopedic --family fda-clearances
#     1,059  $    52.95  /data/fda-clearances/panel/orthopedic
#       512  $    25.60  /data/fda-clearances/panel/orthopedic/year/2026

python recipes/new_health_providers.py --list /data/new-health-providers/practices/texas
python recipes/hospitals.py --list /data/hospitals/state/texas/excess-readmissions
python recipes/home_health.py --list /data/home-health/state/florida/for-profit
python recipes/fda_clearances.py --list /data/fda-clearances/state/california
```

With a key, pull the rows and write a CSV:

```bash
export SPECSTREAM_API_KEY=your_key
python recipes/new_health_providers.py --list /data/new-health-providers/practices/texas --rows --max-cents 0      # only prices them
python recipes/new_health_providers.py --list /data/new-health-providers/practices/texas --rows --max-cents 2000 --csv new-texas-practices.csv
```

## A weekly feed

```bash
# cron: every Monday at 8
0 8 * * 1  cd /path/to/us-healthcare-npi-medtech-python && SPECSTREAM_API_KEY=... python recipes/fda_clearances.py --list /data/fda-clearances/panel/orthopedic --rows --new-only --max-cents 300 --csv new-orthopedic-clearances.csv
```

Each run takes only the rows your key has not had. A medical billing, credentialing or EHR team reaches each new practice the week its NPI is issued; a staffing firm or a home care supplier works the agencies in its states; a medtech competitor, distributor or investor sees every new clearance in its panel. For alerts on any FDA search, see the [FDA monitor](https://specstream.ai/fda-monitor).

## The rows, in code

```python
from specstream_lists import describe, sample, find_lists, rows, write_csv

describe("/data/fda-clearances")                                      # rows, columns, period, last update
sample("/data/home-health")                                           # the 10 newest rows, free
find_lists("cardiovascular", family="fda-clearances")                 # sub-lists by panel, state, pathway and year
rows("/data/new-health-providers/state/florida", max_cents=0)        # only prices the rows waiting
rows("/data/hospitals/state/texas", max_cents=500, new_only=True)    # only the rows your key has not had
```

`specstream_lists.py` is one file, standard library only, Python 3.9+. `rows` reads `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)) and never spends more than `max_cents`. A row costs 5¢ the first time your account takes it, and a row it had comes again free. The same file also has `web_search()` and `extract()` for the live web.

## Test

```bash
python -m unittest discover -s tests -v
```

The tests run against a local fake of the API, with null and empty fields, so they need no key and spend nothing.

## Prices

| | Price |
|---|---|
| Free sample and list search | free, no key |
| Rows by API | 5¢ a row the first time, free after |
| A whole list as CSV or Excel, from its page | 5¢ a row for the first 2,000 rows and 1¢ after, $15 at least |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |
| Free credit on sign-up | $2, which is 2,000 fast searches, no card |
| Fast web search / Extract API | $1 per 1,000 searches / $0.80 per 1,000 pages |

## Links

* New health care providers: [specstream.ai/data/new-health-providers](https://specstream.ai/data/new-health-providers)
* Hospitals: [specstream.ai/data/hospitals](https://specstream.ai/data/hospitals)
* Home health: [specstream.ai/data/home-health](https://specstream.ai/data/home-health)
* FDA clearances: [specstream.ai/data/fda-clearances](https://specstream.ai/data/fda-clearances)
* FDA monitor: [specstream.ai/fda-monitor](https://specstream.ai/fda-monitor)
* For healthcare staffing: [specstream.ai/for/healthcare-staffing](https://specstream.ai/for/healthcare-staffing)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Related data and plans

* FDA data kept current: [every device clearance](https://specstream.ai/data/fda-clearances), the [FDA monitor](https://specstream.ai/fda-monitor) and the free [510(k) device lookup](https://specstream.ai/tools/fda-510k-device-lookup)
* Open samples with DOIs: [FDA 510(k) predicates and testing standards 2026](https://zenodo.org/records/24816789) and [FDA warning letters December 2024 to November 2026](https://zenodo.org/records/24814053)
* API reference, quickstarts and the MCP server: [specstream.ai/docs](https://specstream.ai/docs)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT. The data keeps the terms of its official source.
