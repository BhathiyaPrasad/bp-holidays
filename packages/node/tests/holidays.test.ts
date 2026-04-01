import { describe, it, expect } from "vitest";
import {
  getMercantileHolidays,
  isMercantileHoliday,
  getHolidayName,
} from "../src/index.js";

describe("getMercantileHolidays", () => {
  it("returns all 8 mercantile holidays for 2026", () => {
    const holidays = getMercantileHolidays(2026);
    expect(holidays).toHaveLength(8);
  });

  it("returns holidays with correct structure", () => {
    const holidays = getMercantileHolidays(2026);
    for (const h of holidays) {
      expect(h).toHaveProperty("date");
      expect(h).toHaveProperty("type");
      expect(h.type).toContain("mercantile");
      expect(h).toHaveProperty("name");
      expect(h.name).toHaveProperty("en");
      expect(h.name).toHaveProperty("si");
      expect(h.name).toHaveProperty("ta");
    }
  });

  it("returns correct dates in order", () => {
    const holidays = getMercantileHolidays(2026);
    const dates = holidays.map((h) => h.date);
    expect(dates).toEqual([
      "2026-01-15",
      "2026-02-04",
      "2026-04-13",
      "2026-04-14",
      "2026-05-01",
      "2026-05-02",
      "2026-08-26",
      "2026-12-25",
    ]);
  });
});

describe("isMercantileHoliday", () => {
  it("returns true for a mercantile holiday string", () => {
    expect(isMercantileHoliday("2026-01-15")).toBe(true);
  });

  it("returns false for a non-holiday string", () => {
    expect(isMercantileHoliday("2026-01-16")).toBe(false);
  });

  it("returns true for Christmas Day", () => {
    expect(isMercantileHoliday("2026-12-25")).toBe(true);
  });
});

describe("getHolidayName", () => {
  it("returns English name by default", () => {
    expect(getHolidayName("2026-01-15")).toBe("tamil thai Pongal Day");
  });

  it("returns Sinhala name", () => {
    expect(getHolidayName("2026-01-15", "si")).toBe("දෙමළ තෛපොංගල් දිනය");
  });

  it("returns Tamil name", () => {
    expect(getHolidayName("2026-01-15", "ta")).toBe(
      "தமிழ் தைப்பொங்கல் நாள்"
    );
  });

  it("returns null for non-holiday", () => {
    expect(getHolidayName("2026-03-15")).toBeNull();
  });
});
