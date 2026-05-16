from __future__ import annotations

import argparse
import re
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "data" / "raw" / "academyinfo_department_list_2024-10-07.xlsx"
DEFAULT_ALL_OUTPUT = ROOT / "data" / "processed" / "academyinfo_department_major_mapping_all.csv"
DEFAULT_RELIABLE_OUTPUT = (
    ROOT / "data" / "processed" / "academyinfo_department_major_mapping_reliable.csv"
)
DEFAULT_COLLEGE_DEPARTMENT_OUTPUT = (
    ROOT / "data" / "processed" / "academyinfo_college_department_major_mapping_reliable.csv"
)
DEFAULT_ALIAS_OUTPUT = ROOT / "data" / "processed" / "academyinfo_department_major_mapping_alias.csv"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build department-name to major-group mapping from AcademyInfo XLSX."
    )
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--all-output", type=Path, default=DEFAULT_ALL_OUTPUT)
    parser.add_argument("--reliable-output", type=Path, default=DEFAULT_RELIABLE_OUTPUT)
    parser.add_argument("--college-department-output", type=Path, default=DEFAULT_COLLEGE_DEPARTMENT_OUTPUT)
    parser.add_argument("--alias-output", type=Path, default=DEFAULT_ALIAS_OUTPUT)
    parser.add_argument("--header-row", type=int, default=4)
    parser.add_argument("--min-confidence", type=float, default=0.8)
    parser.add_argument("--min-source-count", type=int, default=3)
    parser.add_argument("--alias-min-confidence", type=float, default=0.85)
    parser.add_argument("--alias-min-source-count", type=int, default=4)
    return parser.parse_args()


def normalize_department_name(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"\s+", "", value)
    value = re.sub(r"[^0-9a-z가-힣]", "", value)
    return value


def alias_key(value: str) -> str:
    value = normalize_department_name(value)
    value = re.sub(r"(학과|전공|학부|계열|학전공|트랙)$", "", value)
    return value


def load_source(path: Path, header_row: int) -> pd.DataFrame:
    df = pd.read_excel(path, header=header_row)
    required = {
        "조사년도",
        "학교명",
        "단과대학명",
        "학부·과(전공)명",
        "대계열분류",
        "중계열분류",
        "소계열분류",
        "대학자체대계열",
    }
    missing = sorted(required - set(df.columns))
    if missing:
        raise ValueError(f"Input XLSX is missing required columns: {', '.join(missing)}")
    return df


def build_mapping(df: pd.DataFrame) -> pd.DataFrame:
    source = df[
        [
            "조사년도",
            "학교명",
            "단과대학명",
            "학부·과(전공)명",
            "대계열분류",
            "중계열분류",
            "소계열분류",
            "대학자체대계열",
        ]
    ].copy()
    source = source.rename(
        columns={
            "조사년도": "survey_year",
            "학교명": "school_name",
            "단과대학명": "college_name",
            "학부·과(전공)명": "department_name",
            "대계열분류": "major_group",
            "중계열분류": "mid_major_group",
            "소계열분류": "small_major_group",
            "대학자체대계열": "school_major_group",
        }
    )
    source = source.dropna(subset=["department_name", "major_group"])
    source["department_name"] = source["department_name"].astype(str).str.strip()
    source["department_name_normalized"] = source["department_name"].map(normalize_department_name)
    source["department_alias_key"] = source["department_name"].map(alias_key)
    source = source[source["department_name_normalized"] != ""]

    counts = (
        source.groupby(
            [
                "department_name_normalized",
                "department_name",
                "major_group",
                "mid_major_group",
                "small_major_group",
            ],
            as_index=False,
        )
        .agg(
            mapping_source_count=("school_name", "count"),
            school_count=("school_name", "nunique"),
            college_count=("college_name", "nunique"),
            survey_year_min=("survey_year", "min"),
            survey_year_max=("survey_year", "max"),
        )
    )

    totals = counts.groupby("department_name_normalized", as_index=False).agg(
        total_source_count=("mapping_source_count", "sum"),
        unique_major_group_count=("major_group", "nunique"),
    )
    top = counts.sort_values(
        ["department_name_normalized", "mapping_source_count", "school_count"],
        ascending=[True, False, False],
    ).drop_duplicates("department_name_normalized")
    result = top.merge(totals, on="department_name_normalized", how="left")
    result["mapping_confidence"] = (
        result["mapping_source_count"] / result["total_source_count"]
    ).round(4)
    return result.sort_values(
        ["mapping_confidence", "mapping_source_count", "department_name_normalized"],
        ascending=[False, False, True],
    )


def build_alias_mapping(df: pd.DataFrame) -> pd.DataFrame:
    source = df[
        [
            "학부·과(전공)명",
            "대계열분류",
            "중계열분류",
            "소계열분류",
            "학교명",
            "단과대학명",
            "조사년도",
        ]
    ].copy()
    source = source.rename(
        columns={
            "학부·과(전공)명": "department_name",
            "대계열분류": "major_group",
            "중계열분류": "mid_major_group",
            "소계열분류": "small_major_group",
            "학교명": "school_name",
            "단과대학명": "college_name",
            "조사년도": "survey_year",
        }
    )
    source = source.dropna(subset=["department_name", "major_group"])
    source["department_alias_key"] = source["department_name"].astype(str).map(alias_key)
    source = source[source["department_alias_key"] != ""]

    major_counts = (
        source.groupby(
            ["department_alias_key", "major_group"],
            as_index=False,
        )
        .agg(
            alias_source_count=("school_name", "count"),
            school_count=("school_name", "nunique"),
            college_count=("college_name", "nunique"),
            survey_year_min=("survey_year", "min"),
            survey_year_max=("survey_year", "max"),
        )
    )
    detail_counts = (
        source.groupby(
            ["department_alias_key", "major_group", "mid_major_group", "small_major_group"],
            as_index=False,
        )
        .agg(detail_source_count=("school_name", "count"))
        .sort_values(
            ["department_alias_key", "major_group", "detail_source_count"],
            ascending=[True, True, False],
        )
        .drop_duplicates(["department_alias_key", "major_group"])
    )
    counts = major_counts.merge(
        detail_counts,
        on=["department_alias_key", "major_group"],
        how="left",
    )
    totals = counts.groupby("department_alias_key", as_index=False).agg(
        total_alias_source_count=("alias_source_count", "sum"),
        unique_major_group_count=("major_group", "nunique"),
    )
    top = counts.sort_values(
        ["department_alias_key", "alias_source_count", "school_count"],
        ascending=[True, False, False],
    ).drop_duplicates("department_alias_key")
    result = top.merge(totals, on="department_alias_key", how="left")
    result["mapping_confidence"] = (
        result["alias_source_count"] / result["total_alias_source_count"]
    ).round(4)
    return result.sort_values(
        ["mapping_confidence", "alias_source_count", "department_alias_key"],
        ascending=[False, False, True],
    )


def build_college_department_mapping(df: pd.DataFrame) -> pd.DataFrame:
    source = df[
        [
            "조사년도",
            "학교명",
            "단과대학명",
            "학부·과(전공)명",
            "대계열분류",
            "중계열분류",
            "소계열분류",
        ]
    ].copy()
    source = source.rename(
        columns={
            "조사년도": "survey_year",
            "학교명": "school_name",
            "단과대학명": "college_name",
            "학부·과(전공)명": "department_name",
            "대계열분류": "major_group",
            "중계열분류": "mid_major_group",
            "소계열분류": "small_major_group",
        }
    )
    source = source.dropna(subset=["college_name", "department_name", "major_group"])
    source["college_name"] = source["college_name"].astype(str).str.strip()
    source["department_name"] = source["department_name"].astype(str).str.strip()
    source["college_name_normalized"] = source["college_name"].map(normalize_department_name)
    source["department_name_normalized"] = source["department_name"].map(normalize_department_name)
    source = source[
        (source["college_name_normalized"] != "") & (source["department_name_normalized"] != "")
    ]

    counts = (
        source.groupby(
            [
                "college_name_normalized",
                "department_name_normalized",
                "college_name",
                "department_name",
                "major_group",
                "mid_major_group",
                "small_major_group",
            ],
            as_index=False,
        )
        .agg(
            mapping_source_count=("school_name", "count"),
            school_count=("school_name", "nunique"),
            survey_year_min=("survey_year", "min"),
            survey_year_max=("survey_year", "max"),
        )
    )
    totals = counts.groupby(
        ["college_name_normalized", "department_name_normalized"], as_index=False
    ).agg(
        total_source_count=("mapping_source_count", "sum"),
        unique_major_group_count=("major_group", "nunique"),
    )
    top = counts.sort_values(
        [
            "college_name_normalized",
            "department_name_normalized",
            "mapping_source_count",
            "school_count",
        ],
        ascending=[True, True, False, False],
    ).drop_duplicates(["college_name_normalized", "department_name_normalized"])
    result = top.merge(
        totals,
        on=["college_name_normalized", "department_name_normalized"],
        how="left",
    )
    result["mapping_confidence"] = (
        result["mapping_source_count"] / result["total_source_count"]
    ).round(4)
    return result.sort_values(
        [
            "mapping_confidence",
            "mapping_source_count",
            "college_name_normalized",
            "department_name_normalized",
        ],
        ascending=[False, False, True, True],
    )


def main() -> None:
    args = parse_args()
    source = load_source(args.input, args.header_row)
    mapping = build_mapping(source)
    college_department_mapping = build_college_department_mapping(source)
    alias_mapping = build_alias_mapping(source)
    reliable = mapping[
        (mapping["mapping_confidence"] >= args.min_confidence)
        & (mapping["mapping_source_count"] >= args.min_source_count)
    ].copy()
    reliable_college_department = college_department_mapping[
        (college_department_mapping["unique_major_group_count"] == 1)
        & (college_department_mapping["mapping_source_count"] >= 1)
    ].copy()
    reliable_alias = alias_mapping[
        (alias_mapping["mapping_confidence"] >= args.alias_min_confidence)
        & (alias_mapping["alias_source_count"] >= args.alias_min_source_count)
        & (alias_mapping["unique_major_group_count"] == 1)
    ].copy()

    args.all_output.parent.mkdir(parents=True, exist_ok=True)
    args.reliable_output.parent.mkdir(parents=True, exist_ok=True)
    args.college_department_output.parent.mkdir(parents=True, exist_ok=True)
    args.alias_output.parent.mkdir(parents=True, exist_ok=True)
    mapping.to_csv(args.all_output, index=False, encoding="utf-8-sig")
    reliable.to_csv(args.reliable_output, index=False, encoding="utf-8-sig")
    reliable_college_department.to_csv(
        args.college_department_output, index=False, encoding="utf-8-sig"
    )
    reliable_alias.to_csv(args.alias_output, index=False, encoding="utf-8-sig")

    print(f"Source rows: {len(source)}")
    print(f"All mapping rows: {len(mapping)}")
    print(f"Reliable mapping rows: {len(reliable)}")
    print(f"Reliable college-department rows: {len(reliable_college_department)}")
    print(f"Reliable alias rows: {len(reliable_alias)}")
    print(f"All mapping: {args.all_output}")
    print(f"Reliable mapping: {args.reliable_output}")
    print(f"Reliable college-department mapping: {args.college_department_output}")
    print(f"Reliable alias mapping: {args.alias_output}")


if __name__ == "__main__":
    main()
