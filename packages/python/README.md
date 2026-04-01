# sri-lanka-holidays

Sri Lanka mercantile holidays with Sinhala, Tamil, and English names.

## Installation

```bash
pip install sri-lanka-holidays
```

## Usage

```python
from datetime import date
from sri_lanka_holidays import (
    get_mercantile_holidays,
    is_mercantile_holiday,
    get_holiday_name,
)

# Get all mercantile holidays for a year
holidays = get_mercantile_holidays(2026)

# Check if a date is a mercantile holiday
is_mercantile_holiday(date(2026, 1, 15))  # True
is_mercantile_holiday("2026-01-15")       # True

# Get the holiday name in any locale
get_holiday_name(date(2026, 1, 15), locale="en")  # "tamil thai Pongal Day"
get_holiday_name(date(2026, 1, 15), locale="si")  # "දෙමළ තෛපොංගල් දිනය"
get_holiday_name(date(2026, 1, 15), locale="ta")  # "தமிழ் தைப்பொங்கல் நாள்"
```

## Data Source

Holiday data is scraped from official Sri Lanka Government Gazette PDFs at `documents.gov.lk`.
