"""
Scraper for Sri Lanka mercantile holidays.

Downloads official gazette PDFs from documents.gov.lk in all three languages,
extracts holiday data, and writes merged JSON to data/{year}.json.

Dependencies: requests, pdfplumber
    pip install requests pdfplumber
"""

import io
import json
import re
import sys
from pathlib import Path

import pdfplumber
import requests

LANG_CODES = {"en": "E", "si": "S", "ta": "T"}
BASE_URL = "https://documents.gov.lk/view/calander/{year}/{year}_{lang}.pdf"

EN_MONTHS = {
    m.lower(): i + 1
    for i, m in enumerate(
        [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December",
        ]
    )
}

# Holiday line pattern: "Month DD DayOfWeek – Holiday Name*†‡"
# The name ends just before the first * or † or ‡ marker sequence
HOLIDAY_RE = re.compile(
    r"(\w+)\s+(\d{1,2})\s+\w+\s+\u2013\s+(.+?)\s*[*\u2020\u2021]"
)

# Sri Lanka government PDFs use legacy (non-Unicode) fonts for Sinhala/Tamil,
# so pdfplumber extracts garbled Latin characters instead of proper Unicode.
# These are the official Sinhala and Tamil names for standard mercantile holidays.
KNOWN_NAMES = {
    "Tamil Thai Pongal Day": {
        "si": "දෙමළ තෛපොංගල් දිනය",
        "ta": "தமிழ் தைப்பொங்கல் நாள்",
    },
    "Independence Day": {
        "si": "නිදහස් සැමරුම් දිනය",
        "ta": "சுதந்திர தினம்",
    },
    "Day Prior to Sinhala and Tamil New Year Day": {
        "si": "සිංහල හා දෙමළ අලුත් අවුරුදු දිනට පෙර දිනය",
        "ta": "சிங்கள, தமிழ் புத்தாண்டு தினத்துக்கு முந் நாள்",
    },
    "Sinhala and Tamil New Year Day": {
        "si": "සිංහල හා දෙමළ අලුත් අවුරුදු දිනය",
        "ta": "சிங்கள, தமிழ் புத்தாண்டு தினம்",
    },
    "May Day (International Workers' Day)": {
        "si": "ලෝක කම්කරු දිනය",
        "ta": "உலக தொழிலாளர் தினம்",
    },
    "Day Following Vesak Full Moon Poya Day": {
        "si": "වෙසක් පුර පසළොස්වක පෝය දිනට පසු දිනය",
        "ta": "வெசாக் முழு நோய்நாதி தினத்திற்கு அடுத்த தினம்",
    },
    "Milad-Un-Nabi (Holy Prophet's Birthday)": {
        "si": "මීලාද්-උන්-නබි (නබි නායකතුමාගේ උපන් දිනය)",
        "ta": "மீலாதுந் நபி (நபிகள் நாயகத்தின் பிறந்த தினம்)",
    },
    "Christmas Day": {
        "si": "නත්තල් උත්සව දිනය",
        "ta": "நத்தார் பண்டிகை தினம்",
    },
}


def download_pdf(year: int, lang: str) -> bytes:
    url = BASE_URL.format(year=year, lang=LANG_CODES[lang])
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()
    return resp.content


def extract_holiday_text(pdf_bytes: bytes) -> str:
    """Extract text from the left portion of the page to avoid calendar grid interference."""
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        page = pdf.pages[0]
        # Crop left ~55% to isolate the holiday list from the calendar grid
        cropped = page.crop((0, 0, page.width * 0.55, page.height))
        return cropped.extract_text(layout=True) or ""


def parse_en_holidays(text: str, year: int) -> list[dict]:
    """Parse English PDF text to extract mercantile holidays with dates."""
    holidays = []
    for line in text.splitlines():
        if "\u2021" not in line:  # ‡ mercantile marker
            continue
        # Skip the legend line
        if "Mercantile holidays" in line:
            continue
        m = HOLIDAY_RE.search(line.strip())
        if m:
            month_name, day, name = m.groups()
            month = EN_MONTHS.get(month_name.lower())
            if month:
                # Normalize smart quotes to ASCII apostrophe
                clean_name = name.strip().replace("\u2018", "'").replace("\u2019", "'")
                holidays.append({
                    "date": f"{year}-{month:02d}-{int(day):02d}",
                    "name": clean_name,
                })
    return holidays


def parse_noneng_holidays(text: str) -> list[str]:
    """Parse Sinhala/Tamil PDF text to extract holiday names (ordered by appearance)."""
    names = []
    for line in text.splitlines():
        if "\u2021" not in line:
            continue
        # Skip legend lines
        if "\u2021" in line and len(line.strip()) < 40 and not re.search(r"\d{2}", line):
            continue
        # Extract the name portion: everything between "–" and the first marker
        m = re.search(r"\u2013\s+(.+?)\s*[*\u2020\u2021]", line.strip())
        if m:
            name = m.group(1).strip()
            if name:
                names.append(name)
    return names


def _lookup_name(en_name: str, locale: str) -> str:
    """Look up the known Sinhala/Tamil name for a holiday, with case-insensitive matching."""
    # Try exact match first
    if en_name in KNOWN_NAMES:
        return KNOWN_NAMES[en_name].get(locale, "")
    # Try case-insensitive match
    en_lower = en_name.lower()
    for key, translations in KNOWN_NAMES.items():
        if key.lower() == en_lower:
            return translations.get(locale, "")
    return ""


def scrape_year(year: int) -> list[dict]:
    # Parse English PDF for dates + names
    en_pdf = download_pdf(year, "en")
    en_text = extract_holiday_text(en_pdf)
    en_holidays = parse_en_holidays(en_text, year)

    if not en_holidays:
        print(f"Warning: No mercantile holidays found for {year}")
        return []

    # Build merged records using known translations
    # (Government PDFs use legacy non-Unicode fonts, so we use a lookup table)
    merged = []
    for h in en_holidays:
        en_name = h["name"]
        si_name = _lookup_name(en_name, "si")
        ta_name = _lookup_name(en_name, "ta")

        if not si_name:
            print(f"Warning: No Sinhala translation for '{en_name}'")
        if not ta_name:
            print(f"Warning: No Tamil translation for '{en_name}'")

        merged.append({
            "date": h["date"],
            "type": ["mercantile"],
            "name": {
                "en": en_name,
                "si": si_name,
                "ta": ta_name,
            },
        })

    return sorted(merged, key=lambda h: h["date"])


if __name__ == "__main__":
    year = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    data = scrape_year(year)
    out = Path(__file__).resolve().parent.parent / "data" / f"{year}.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Scraped {len(data)} mercantile holidays for {year}")
