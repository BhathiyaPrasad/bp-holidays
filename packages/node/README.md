# sri-lanka-holidays

Sri Lanka mercantile holidays with Sinhala, Tamil, and English names.

## Installation

```bash
npm install sri-lanka-holidays
```

## Usage

```typescript
import {
  getMercantileHolidays,
  isMercantileHoliday,
  getHolidayName,
} from "sri-lanka-holidays";

// Get all mercantile holidays for a year
const holidays = getMercantileHolidays(2026);

// Check if a date is a mercantile holiday
isMercantileHoliday("2026-01-15"); // true

// Get the holiday name in any locale
getHolidayName("2026-01-15", "en"); // "tamil thai Pongal Day"
getHolidayName("2026-01-15", "si"); // "දෙමළ තෛපොංගල් දිනය"
getHolidayName("2026-01-15", "ta"); // "தமிழ் தைப்பொங்கல் நாள்"
```

## Data Source

Holiday data is scraped from official Sri Lanka Government Gazette PDFs at `documents.gov.lk`.
