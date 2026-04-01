from datetime import date

from sri_lanka_holidays import get_holiday_name, get_mercantile_holidays, is_mercantile_holiday


def test_get_mercantile_holidays_returns_list():
    holidays = get_mercantile_holidays(2026)
    assert isinstance(holidays, list)
    assert len(holidays) == 8


def test_get_mercantile_holidays_structure():
    holidays = get_mercantile_holidays(2026)
    for h in holidays:
        assert "date" in h
        assert "type" in h
        assert "mercantile" in h["type"]
        assert "name" in h
        assert "en" in h["name"]
        assert "si" in h["name"]
        assert "ta" in h["name"]


def test_is_mercantile_holiday_with_date():
    assert is_mercantile_holiday(date(2026, 1, 15)) is True
    assert is_mercantile_holiday(date(2026, 1, 16)) is False


def test_is_mercantile_holiday_with_string():
    assert is_mercantile_holiday("2026-12-25") is True
    assert is_mercantile_holiday("2026-06-15") is False


def test_get_holiday_name_english():
    name = get_holiday_name(date(2026, 1, 15))
    assert name == "tamil thai Pongal Day"


def test_get_holiday_name_sinhala():
    name = get_holiday_name(date(2026, 1, 15), locale="si")
    assert name == "දෙමළ තෛපොංගල් දිනය"


def test_get_holiday_name_tamil():
    name = get_holiday_name(date(2026, 1, 15), locale="ta")
    assert name == "தமிழ் தைப்பொங்கல் நாள்"


def test_get_holiday_name_returns_none_for_non_holiday():
    assert get_holiday_name(date(2026, 3, 15)) is None


def test_all_2026_mercantile_dates():
    holidays = get_mercantile_holidays(2026)
    dates = [h["date"] for h in holidays]
    assert dates == [
        "2026-01-15",
        "2026-02-04",
        "2026-04-13",
        "2026-04-14",
        "2026-05-01",
        "2026-05-02",
        "2026-08-26",
        "2026-12-25",
    ]
