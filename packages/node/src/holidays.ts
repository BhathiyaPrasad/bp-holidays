import { readFileSync } from "node:fs";
import { resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import type { Holiday, Locale } from "./types.js";

const cache: Record<number, Holiday[]> = {};

function getDataDir(): string {
  // Works in both ESM and CJS (tsup injects __dirname shim for ESM)
  if (typeof __dirname !== "undefined") {
    return resolve(__dirname, "..", "data");
  }
  return resolve(dirname(fileURLToPath(import.meta.url)), "..", "data");
}

function load(year: number): Holiday[] {
  if (cache[year]) return cache[year];
  const filePath = resolve(getDataDir(), `${year}.json`);
  const raw = readFileSync(filePath, "utf-8");
  cache[year] = JSON.parse(raw) as Holiday[];
  return cache[year];
}

export function getMercantileHolidays(year?: number): Holiday[] {
  const y = year ?? new Date().getFullYear();
  const all = load(y);
  return all.filter((h) => h.type.includes("mercantile"));
}

export function isMercantileHoliday(date: Date | string): boolean {
  const iso =
    typeof date === "string" ? date : date.toISOString().split("T")[0];
  const year = parseInt(iso.split("-")[0]);
  const holidays = getMercantileHolidays(year);
  return holidays.some((h) => h.date === iso);
}

export function getHolidayName(
  date: Date | string,
  locale: Locale = "en"
): string | null {
  const iso =
    typeof date === "string" ? date : date.toISOString().split("T")[0];
  const year = parseInt(iso.split("-")[0]);
  const holidays = getMercantileHolidays(year);
  return holidays.find((h) => h.date === iso)?.name[locale] ?? null;
}
