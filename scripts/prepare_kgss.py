from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_OUTPUT = ROOT / "data" / "processed" / "kgss_selected_variables.csv"
AVAILABILITY_OUTPUT = ROOT / "outputs" / "tables" / "kgss_variable_availability.csv"
YEARLY_OUTPUT = ROOT / "outputs" / "tables" / "kgss_variable_availability_by_year.csv"
MISSING_CODES = {-1, -2, -3, -4, -5, -6, -7, -8, -9}

PRIORITY_VARIABLES = {
    "background": ["YEAR", "AGE", "SEX", "EDUC", "INCOME", "INCOM0", "INCMR", "EMPLY", "OCC", "OCC08", "OCC16"],
    "job_preference": ["RSECJOB", "RHINC", "RPROMOTN", "RINTJOB", "RWRKINDP", "RHLPSOC", "RFLEXHRS", "PRIPUB", "EMPSELF", "SMALLBIG"],
    "job_experience": ["ATTJB105", "ATTJB205", "ATTJOB34", "FNDNEWJB", "WGSTAB"],
    "education_fairness": ["EQEDUC", "FAIR", "RELIABLE", "GOODSCHL", "UNIVEQUL", "GOVEQINC"],
    "success_path": ["SUCDAMBT", "SUCDEFRT", "SUCDKNOW", "SUCDPOL", "SUCDBRIB", "CRRPTSUCD"],
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Prepare KGSS cumulative data extracts for the KOSSDA DataViz project."
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Path to KGSS cumulative data (.dta preferred, .sav or selected .csv supported).",
    )
    parser.add_argument("--processed-output", type=Path, default=PROCESSED_OUTPUT)
    parser.add_argument("--availability-output", type=Path, default=AVAILABILITY_OUTPUT)
    parser.add_argument("--yearly-output", type=Path, default=YEARLY_OUTPUT)
    return parser.parse_args()


def flatten_priority_variables() -> list[str]:
    seen: set[str] = set()
    ordered: list[str] = []
    for variables in PRIORITY_VARIABLES.values():
        for variable in variables:
            if variable not in seen:
                seen.add(variable)
                ordered.append(variable)
    return ordered


def discover_input_file(raw_dir: Path) -> Path:
    patterns = [
        "*Eng_data*CUM0062*.dta",
        "*eng_data*CUM0062*.dta",
        "*kor_data*CUM0062*.dta",
        "*Kor_data*CUM0062*.dta",
        "*CUM0062*.dta",
        "*CUM0062*.sav",
        "*kgss*.dta",
        "*kgss*.sav",
        "*.dta",
        "*.sav",
    ]
    for pattern in patterns:
        matches = sorted(raw_dir.rglob(pattern))
        if matches:
            return matches[0]
    raise FileNotFoundError(
        "KGSS cumulative raw data was not found in data/raw. "
        "Download the KOSSDA member-access dataset and place the .dta or .sav file there."
    )


def load_dataset(path: Path) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix == ".dta":
        return pd.read_stata(path, convert_categoricals=False)
    if suffix == ".sav":
        return pd.read_spss(path)
    if suffix == ".csv":
        return pd.read_csv(path, encoding="utf-8-sig")
    raise ValueError(f"Unsupported file format: {path.suffix}")


def find_year_column(columns: list[str]) -> str | None:
    for candidate in ["YEAR", "SURVYEAR", "SURVEY_YEAR"]:
        if candidate in columns:
            return candidate
    return None


def get_valid_mask(series: pd.Series) -> pd.Series:
    numeric = pd.to_numeric(series, errors="coerce")
    return numeric.notna() & ~numeric.isin(MISSING_CODES)


def build_availability_table(df: pd.DataFrame, selected_columns: list[str], year_column: str | None) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    total_rows = len(df)

    for group_name, variables in PRIORITY_VARIABLES.items():
        for variable in variables:
            present = variable in df.columns
            valid_response_count = 0
            valid_response_share = 0.0
            available_years = ""
            if present:
                valid_mask = get_valid_mask(df[variable])
                valid_response_count = int(valid_mask.sum())
                valid_response_share = round((valid_response_count / total_rows) * 100, 2) if total_rows else 0.0
                if year_column:
                    year_values = (
                        df.loc[valid_mask, year_column]
                        .dropna()
                        .astype(int)
                        .sort_values()
                        .unique()
                        .tolist()
                    )
                    available_years = ",".join(str(year) for year in year_values)

            rows.append(
                {
                    "variable_group": group_name,
                    "variable": variable,
                    "present_in_file": present,
                    "valid_response_count": valid_response_count,
                    "valid_response_share": valid_response_share,
                    "available_years": available_years,
                }
            )

    return pd.DataFrame(rows)


def build_yearly_availability_table(df: pd.DataFrame, selected_columns: list[str], year_column: str | None) -> pd.DataFrame:
    if not year_column:
        return pd.DataFrame(columns=["year", "variable", "valid_response_count"])

    rows: list[dict[str, object]] = []
    for year, group in df.groupby(year_column, dropna=True):
        year_int = int(year)
        for variable in selected_columns:
            if variable not in group.columns:
                continue
            valid_count = int(get_valid_mask(group[variable]).sum())
            rows.append(
                {
                    "year": year_int,
                    "variable": variable,
                    "valid_response_count": valid_count,
                }
            )
    return pd.DataFrame(rows).sort_values(["year", "variable"]).reset_index(drop=True)


def main() -> None:
    args = parse_args()
    try:
        input_path = args.input or discover_input_file(RAW_DIR)
    except FileNotFoundError as exc:
        print(str(exc))
        raise SystemExit(1) from exc

    df = load_dataset(input_path)
    df.columns = [str(column).upper() for column in df.columns]

    selected_columns = [column for column in flatten_priority_variables() if column in df.columns]
    year_column = find_year_column(df.columns.tolist())
    selected_columns = [column for column in selected_columns if column != year_column]
    extract_columns = [column for column in [year_column, *selected_columns] if column]

    extracted = df[extract_columns].copy()
    availability = build_availability_table(extracted, selected_columns, year_column)
    yearly = build_yearly_availability_table(extracted, selected_columns, year_column)

    args.processed_output.parent.mkdir(parents=True, exist_ok=True)
    args.availability_output.parent.mkdir(parents=True, exist_ok=True)
    extracted.to_csv(args.processed_output, index=False, encoding="utf-8-sig")
    availability.to_csv(args.availability_output, index=False, encoding="utf-8-sig")
    yearly.to_csv(args.yearly_output, index=False, encoding="utf-8-sig")

    print(f"KGSS input: {input_path}")
    print(f"Rows: {len(df)}")
    print(f"Year column: {year_column or 'NOT_FOUND'}")
    print(f"Selected variables present: {len(selected_columns)}")
    print(f"Extract output: {args.processed_output}")
    print(f"Availability output: {args.availability_output}")
    print(f"Yearly availability output: {args.yearly_output}")


if __name__ == "__main__":
    main()
