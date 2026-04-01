export type Locale = "en" | "si" | "ta";

export interface Holiday {
  date: string;
  type: string[];
  name: {
    en: string;
    si: string;
    ta: string;
  };
}
