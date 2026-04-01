# sl-holidays

Sri Lanka mercantile holidays with Sinhala, Tamil, and English names — available as both a **Python** (PyPI) and **Node.js** (npm) package.

Data is scraped from official [Sri Lanka Government Gazette](https://documents.gov.lk) PDFs.

## Monorepo Structure

```
sl-holidays/
├── packages/
│   ├── python/          → PyPI: sri-lanka-holidays
│   └── node/            → npm:  sri-lanka-holidays
├── data/                → Shared pre-scraped JSON (source of truth)
├── scripts/
│   └── scrape.py        → Scraper for government PDFs
├── .github/workflows/   → CI/CD automation
└── README.md
```

---

## Python

### Install

```bash
pip install sri-lanka-holidays
```

### Usage

```python
from datetime import date
from sri_lanka_holidays import (
    get_mercantile_holidays,
    is_mercantile_holiday,
    get_holiday_name,
)

# Get all mercantile holidays for a year
holidays = get_mercantile_holidays(2026)
# [
#   {
#     "date": "2026-01-15",
#     "type": ["mercantile"],
#     "name": {
#       "en": "tamil thai Pongal Day",
#       "si": "දෙමළ තෛපොංගල් දිනය",
#       "ta": "தமிழ் தைப்பொங்கல் நாள்"
#     }
#   },
#   ...
# ]

# Check if a specific date is a mercantile holiday
is_mercantile_holiday(date(2026, 1, 15))   # True
is_mercantile_holiday("2026-01-15")        # True
is_mercantile_holiday(date(2026, 1, 16))   # False

# Get the holiday name in any locale
get_holiday_name(date(2026, 1, 15))              # "tamil thai Pongal Day"
get_holiday_name(date(2026, 1, 15), locale="si") # "දෙමළ තෛපොංගල් දිනය"
get_holiday_name(date(2026, 1, 15), locale="ta") # "தமிழ் தைப்பொங்கல் நாள்"

# Returns None for non-holidays
get_holiday_name(date(2026, 3, 10))  # None
```

### Django Integration

```python
from datetime import date
from sri_lanka_holidays import is_mercantile_holiday, get_mercantile_holidays, get_holiday_name

# In a view or utility
today = date.today()
if is_mercantile_holiday(today):
    print("Closed today!")

# In a DRF serializer or template context
holiday_name = get_holiday_name(today, locale="si")

# Build a list for a calendar widget
holidays = get_mercantile_holidays(2026)
```

---

## Node.js / TypeScript

### Install

```bash
npm install sri-lanka-holidays
```

### Usage

```typescript
import {
  getMercantileHolidays,
  isMercantileHoliday,
  getHolidayName,
} from "sri-lanka-holidays";

// Get all mercantile holidays for a year
const holidays = getMercantileHolidays(2026);

// Check if a specific date is a mercantile holiday
isMercantileHoliday("2026-01-15");   // true
isMercantileHoliday("2026-01-16");   // false

// Get the holiday name in any locale
getHolidayName("2026-01-15");              // "tamil thai Pongal Day"
getHolidayName("2026-01-15", "si");        // "දෙමළ තෛපොංගල් දිනය"
getHolidayName("2026-01-15", "ta");        // "தமிழ் தைப்பொங்கல் நாள்"

// Returns null for non-holidays
getHolidayName("2026-03-10");              // null
```

### CommonJS

```javascript
const { getMercantileHolidays, isMercantileHoliday, getHolidayName } = require("sri-lanka-holidays");
```

---

## API Reference

Both packages expose the same three functions:

| Function | Description |
|---|---|
| `getMercantileHolidays(year?)` | Returns all mercantile holidays for the given year (defaults to current year) |
| `isMercantileHoliday(date)` | Returns `true`/`false` for whether a date is a mercantile holiday |
| `getHolidayName(date, locale?)` | Returns the holiday name in the given locale (`"en"`, `"si"`, `"ta"`), or `null`/`None` |

### Holiday Object Shape

```json
{
  "date": "2026-01-15",
  "type": ["mercantile"],
  "name": {
    "en": "tamil thai Pongal Day",
    "si": "දෙමළ තෛපොංගල් දිනය",
    "ta": "தமிழ் தைப்பொங்கல் நாள்"
  }
}
```

### 2026 Mercantile Holidays

| Date | English Name |
|---|---|
| 2026-01-15 | Tamil Thai Pongal Day |
| 2026-02-04 | Independence Day |
| 2026-04-13 | Day Prior to Sinhala and Tamil New Year Day |
| 2026-04-14 | Sinhala and Tamil New Year Day |
| 2026-05-01 | May Day (International Workers' Day) |
| 2026-05-02 | Day Following Vesak Full Moon Poya Day |
| 2026-08-26 | Milad-Un-Nabi (Holy Prophet's Birthday) |
| 2026-12-25 | Christmas Day |

---

## Updating Holiday Data

### Manually

```bash
pip install requests pdfplumber
python scripts/scrape.py 2027
```

This downloads the official PDFs from `documents.gov.lk`, parses the mercantile holidays, and writes `data/2027.json`. Then copy the data into both packages:

```bash
cp data/2027.json packages/python/src/sri_lanka_holidays/data/
cp data/2027.json packages/node/data/
```

### Automated (CI/CD)

The GitHub Actions workflow (`.github/workflows/scrape-and-publish.yml`) runs automatically:
- **Oct-Dec**: Monthly on the 1st (new calendar season)
- **January 15**: Fallback check
- **Manual trigger**: Via `workflow_dispatch` with an optional `year` input

When new data is found, it commits the changes and publishes to both PyPI and npm.

Required GitHub secrets:
| Secret | Source |
|---|---|
| `PYPI_API_TOKEN` | [pypi.org](https://pypi.org/manage/account/) > API tokens |
| `NPM_TOKEN` | [npmjs.com](https://www.npmjs.com/settings/~/tokens) > Access Tokens |

---

## Development

### Python

```bash
cd packages/python
pip install -e .
pytest tests/ -v
```

### Node.js

```bash
cd packages/node
npm install
npm run build
npm test
```

---

## License

MIT
