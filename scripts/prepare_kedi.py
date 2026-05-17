from __future__ import annotations

import argparse
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.lines import Line2D

from chart_style import add_header, add_quadrant_background, add_source_note, configure_theme, style_axes


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "data" / "raw" / "kedi_department_outcomes_2026-01-21.csv"
DEFAULT_MAPPING_INPUT = ROOT / "data" / "processed" / "academyinfo_department_major_mapping_reliable.csv"
DEFAULT_ALL_MAPPING_INPUT = ROOT / "data" / "processed" / "academyinfo_department_major_mapping_all.csv"
DEFAULT_COLLEGE_DEPARTMENT_MAPPING_INPUT = (
    ROOT / "data" / "processed" / "academyinfo_college_department_major_mapping_reliable.csv"
)
DEFAULT_ALIAS_MAPPING_INPUT = ROOT / "data" / "processed" / "academyinfo_department_major_mapping_alias.csv"
DEFAULT_MANUAL_MAPPING_INPUT = ROOT / "data" / "processed" / "academyinfo_department_major_mapping_manual.csv"
DEPARTMENT_OUTPUT = ROOT / "data" / "processed" / "kedi_department_metrics.csv"
SUMMARY_OUTPUT = ROOT / "outputs" / "tables" / "kedi_college_quadrant_summary.csv"
CHART_OUTPUT = ROOT / "outputs" / "charts" / "kedi_college_quadrant.svg"
MAJOR_SUMMARY_OUTPUT = ROOT / "outputs" / "tables" / "kedi_major_quadrant_summary.csv"
MAJOR_CHART_OUTPUT = ROOT / "outputs" / "charts" / "kedi_major_quadrant.svg"


PAIR_COLUMNS = {
    "graduates": ("졸업자_남", "졸업자_여"),
    "health_insurance_employed": ("건보가입취업자_남", "건보가입취업자_여"),
    "campus_employed": ("교내취업자_남", "교내취업자_여"),
    "overseas_employed": ("해외취업자_남", "해외취업자_여"),
    "agriculture_fishery_employed": ("농림어업종사자_남", "농림어업종사자_여"),
    "creative_worker": ("개인창작활동종사자_남", "개인창작활동종사자_여"),
    "startup_worker": ("1인창사업자_남", "1인창사업자_여"),
    "freelancer": ("프리랜서_남", "프리랜서_여"),
    "continuing_education": ("진학자_남", "진학자_여"),
    "unable_to_work": ("취업불가능자_남", "취업불가능자_여"),
    "international_student": ("외국인유학생_남", "외국인유학생_여"),
    "excluded": ("제외인정자_남", "제외인정자_여"),
    "other": ("기타_남", "기타_여"),
    "unknown": ("미상_남", "미상_여"),
    "employed_at_admission": ("입학당시기취업자_남", "입학당시기취업자_여"),
    "domestic_junior_college": ("국내진학자_전문대학_남", "국내진학자_전문대학_여"),
    "domestic_university": ("국내진학자_대학_남", "국내진학자_대학_여"),
    "domestic_graduate_school": ("국내진학자_대학원_남", "국내진학자_대학원_여"),
    "overseas_junior_college": ("국외진학자_전문대학_남", "국외진학자_전문대학_여"),
    "overseas_university": ("국외진학자_대학_남", "국외진학자_대학_여"),
    "overseas_graduate_school": ("국외진학자_대학원_남", "국외진학자_대학원_여"),
}

EMPLOYMENT_COMPONENTS = [
    "health_insurance_employed",
    "campus_employed",
    "overseas_employed",
    "agriculture_fishery_employed",
    "creative_worker",
    "startup_worker",
    "freelancer",
]

DEPARTMENT_COLUMNS = [
    "survey_date",
    "college_name",
    "college_name_normalized",
    "department_name",
    "department_name_normalized",
    "department_alias_key",
    "major_group",
    "mid_major_group",
    "small_major_group",
    "mapping_method",
    "mapping_confidence",
    "mapping_source_count",
    "graduates",
    "employed",
    "continuing_education",
    "graduate_school_continuing",
    "military_service",
    "unable_to_work",
    "international_student",
    "excluded",
    "employment_target",
    "employment_rate",
    "continuing_education_rate",
    "graduate_school_rate",
]

SUMMARY_COLUMNS = [
    "group_name",
    "group_type",
    "department_count",
    "graduates",
    "employed",
    "continuing_education",
    "graduate_school_continuing",
    "employment_target",
    "employment_rate",
    "continuing_education_rate",
    "graduate_school_rate",
    "quadrant",
]

QUADRANT_COLORS = {
    "고취업-고진학형": "#1f7a5c",
    "고취업-저진학형": "#2f5597",
    "저취업-고진학형": "#b35c1e",
    "저취업-저진학형": "#6c757d",
}


MAJOR_GROUP_COLORS = {
    "공학계열": "#1f7a5c",
    "자연과학계열": "#2f5597",
    "의학계열": "#8e6c8a",
    "예체능계열": "#d17a22",
    "인문사회계열": "#6c757d",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Prepare KEDI department outcome metrics and a quadrant chart."
    )
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--department-output", type=Path, default=DEPARTMENT_OUTPUT)
    parser.add_argument("--summary-output", type=Path, default=SUMMARY_OUTPUT)
    parser.add_argument("--chart-output", type=Path, default=CHART_OUTPUT)
    parser.add_argument("--mapping-input", type=Path, default=DEFAULT_MAPPING_INPUT)
    parser.add_argument("--all-mapping-input", type=Path, default=DEFAULT_ALL_MAPPING_INPUT)
    parser.add_argument(
        "--college-department-mapping-input",
        type=Path,
        default=DEFAULT_COLLEGE_DEPARTMENT_MAPPING_INPUT,
    )
    parser.add_argument("--alias-mapping-input", type=Path, default=DEFAULT_ALIAS_MAPPING_INPUT)
    parser.add_argument("--manual-mapping-input", type=Path, default=DEFAULT_MANUAL_MAPPING_INPUT)
    parser.add_argument("--major-summary-output", type=Path, default=MAJOR_SUMMARY_OUTPUT)
    parser.add_argument("--major-chart-output", type=Path, default=MAJOR_CHART_OUTPUT)
    parser.add_argument("--encoding", default="cp949")
    parser.add_argument("--min-graduates", type=int, default=30)
    return parser.parse_args()


def validate_columns(df: pd.DataFrame) -> None:
    required = {"조사회차", "단과대학명", "학과명", "입대자"}
    for pair in PAIR_COLUMNS.values():
        required.update(pair)

    missing = sorted(required - set(df.columns))
    if missing:
        raise ValueError(f"Input CSV is missing required columns: {', '.join(missing)}")


def add_pair_sums(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    numeric_columns = sorted({column for pair in PAIR_COLUMNS.values() for column in pair} | {"입대자"})
    df[numeric_columns] = df[numeric_columns].apply(pd.to_numeric, errors="coerce").fillna(0)

    for target, (male_col, female_col) in PAIR_COLUMNS.items():
        df[target] = df[male_col] + df[female_col]

    return df


def add_metrics(df: pd.DataFrame) -> pd.DataFrame:
    df = add_pair_sums(df)
    output = pd.DataFrame(
        {
            "survey_date": df["조사회차"].astype(str),
            "college_name": df["단과대학명"].fillna("").astype(str).str.strip(),
            "department_name": df["학과명"].fillna("").astype(str).str.strip(),
            "graduates": df["graduates"],
            "employed": df[EMPLOYMENT_COMPONENTS].sum(axis=1),
            "continuing_education": df["continuing_education"],
            "graduate_school_continuing": df["domestic_graduate_school"]
            + df["overseas_graduate_school"],
            "military_service": df["입대자"],
            "unable_to_work": df["unable_to_work"],
            "international_student": df["international_student"],
            "excluded": df["excluded"],
        }
    )

    output["college_name"] = output["college_name"].replace("", "미분류")
    output["college_name_normalized"] = output["college_name"].map(normalize_department_name)
    output["department_name_normalized"] = output["department_name"].map(normalize_department_name)
    output["department_alias_key"] = output["department_name"].map(alias_key)
    output["employment_target"] = output["graduates"] - (
        output["continuing_education"]
        + output["military_service"]
        + output["unable_to_work"]
        + output["excluded"]
        + output["international_student"]
    )
    output["employment_rate"] = safe_rate(output["employed"], output["employment_target"])
    output["continuing_education_rate"] = safe_rate(
        output["continuing_education"], output["graduates"]
    )
    output["graduate_school_rate"] = safe_rate(
        output["graduate_school_continuing"], output["graduates"]
    )
    for column in [
        "major_group",
        "mid_major_group",
        "small_major_group",
        "mapping_method",
        "mapping_confidence",
        "mapping_source_count",
    ]:
        output[column] = pd.NA
    return output[DEPARTMENT_COLUMNS]


def normalize_department_name(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"\s+", "", value)
    value = re.sub(r"[^0-9a-z가-힣]", "", value)
    return value


def alias_key(value: str) -> str:
    value = normalize_department_name(value)
    value = re.sub(r"(학과|전공|학부|계열|학전공|트랙)$", "", value)
    return value


def safe_rate(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    rate = numerator.div(denominator.where(denominator > 0)).mul(100)
    return rate.fillna(0).round(2)


def load_exact_mapping(path: Path) -> pd.DataFrame | None:
    if not path.exists():
        return None

    mapping = pd.read_csv(path, encoding="utf-8-sig")
    required = [
        "department_name_normalized",
        "major_group",
        "mid_major_group",
        "small_major_group",
        "mapping_confidence",
        "mapping_source_count",
    ]
    missing = set(required) - set(mapping.columns)
    if missing:
        raise ValueError(f"Mapping CSV is missing required columns: {', '.join(sorted(missing))}")

    mapping = mapping[required].drop_duplicates("department_name_normalized")
    return mapping


def load_college_department_mapping(path: Path) -> pd.DataFrame | None:
    if not path.exists():
        return None

    mapping = pd.read_csv(path, encoding="utf-8-sig")
    required = [
        "college_name_normalized",
        "department_name_normalized",
        "major_group",
        "mid_major_group",
        "small_major_group",
        "mapping_confidence",
        "mapping_source_count",
    ]
    missing = set(required) - set(mapping.columns)
    if missing:
        raise ValueError(
            "College-department mapping CSV is missing required columns: "
            + ", ".join(sorted(missing))
        )

    mapping = mapping[required].drop_duplicates(
        ["college_name_normalized", "department_name_normalized"]
    )
    return mapping


def load_major_group_dominant_mapping(path: Path, excluded_names: set[str]) -> pd.DataFrame | None:
    if not path.exists():
        return None

    mapping = pd.read_csv(path, encoding="utf-8-sig")
    required = [
        "department_name_normalized",
        "major_group",
        "mid_major_group",
        "small_major_group",
        "mapping_confidence",
        "mapping_source_count",
        "unique_major_group_count",
    ]
    missing = set(required) - set(mapping.columns)
    if missing:
        raise ValueError(
            f"All-mapping CSV is missing required columns: {', '.join(sorted(missing))}"
        )

    mapping = mapping[
        (mapping["mapping_confidence"] >= 0.8)
        & (mapping["mapping_source_count"] >= 2)
        & (~mapping["department_name_normalized"].isin(excluded_names))
    ]
    mapping = mapping[
        [
            "department_name_normalized",
            "major_group",
            "mapping_confidence",
            "mapping_source_count",
        ]
    ].drop_duplicates("department_name_normalized")
    return mapping


def load_manual_mapping(path: Path) -> pd.DataFrame | None:
    if not path.exists():
        return None

    mapping = pd.read_csv(path, encoding="utf-8-sig")
    required = [
        "department_name_normalized",
        "major_group",
        "mid_major_group",
        "small_major_group",
        "mapping_confidence",
        "mapping_source_count",
    ]
    missing = set(required) - set(mapping.columns)
    if missing:
        raise ValueError(
            f"Manual mapping CSV is missing required columns: {', '.join(sorted(missing))}"
        )

    mapping = mapping[required].drop_duplicates("department_name_normalized")
    return mapping


def load_alias_mapping(path: Path) -> pd.DataFrame | None:
    if not path.exists():
        return None

    mapping = pd.read_csv(path, encoding="utf-8-sig")
    required = [
        "department_alias_key",
        "major_group",
        "mid_major_group",
        "small_major_group",
        "mapping_confidence",
        "alias_source_count",
    ]
    missing = set(required) - set(mapping.columns)
    if missing:
        raise ValueError(
            f"Alias mapping CSV is missing required columns: {', '.join(sorted(missing))}"
        )

    mapping = mapping[required].drop_duplicates("department_alias_key")
    mapping = mapping.rename(columns={"alias_source_count": "mapping_source_count"})
    return mapping


def apply_mapping(
    department_metrics: pd.DataFrame,
    manual_mapping: pd.DataFrame | None,
    college_department_mapping: pd.DataFrame | None,
    mapping: pd.DataFrame | None,
    major_group_dominant_mapping: pd.DataFrame | None,
    alias_mapping: pd.DataFrame | None,
) -> pd.DataFrame:
    output = department_metrics.copy()
    for column in [
        "major_group",
        "mid_major_group",
        "small_major_group",
        "mapping_method",
        "mapping_confidence",
        "mapping_source_count",
    ]:
        output[column] = pd.NA

    if manual_mapping is not None:
        manual = manual_mapping.rename(
            columns={
                "major_group": "major_group_manual",
                "mid_major_group": "mid_major_group_manual",
                "small_major_group": "small_major_group_manual",
                "mapping_confidence": "mapping_confidence_manual",
                "mapping_source_count": "mapping_source_count_manual",
            }
        )
        output = output.merge(manual, on="department_name_normalized", how="left")
        manual_mask = output["major_group_manual"].notna()
        output.loc[manual_mask, "major_group"] = output.loc[manual_mask, "major_group_manual"]
        output.loc[manual_mask, "mid_major_group"] = output.loc[manual_mask, "mid_major_group_manual"]
        output.loc[manual_mask, "small_major_group"] = output.loc[manual_mask, "small_major_group_manual"]
        output.loc[manual_mask, "mapping_confidence"] = output.loc[manual_mask, "mapping_confidence_manual"]
        output.loc[manual_mask, "mapping_source_count"] = output.loc[manual_mask, "mapping_source_count_manual"]
        output.loc[manual_mask, "mapping_method"] = "manual"
        output = output.drop(
            columns=[
                "major_group_manual",
                "mid_major_group_manual",
                "small_major_group_manual",
                "mapping_confidence_manual",
                "mapping_source_count_manual",
            ]
        )

    if college_department_mapping is not None:
        college_department = college_department_mapping.rename(
            columns={
                "major_group": "major_group_college_department",
                "mid_major_group": "mid_major_group_college_department",
                "small_major_group": "small_major_group_college_department",
                "mapping_confidence": "mapping_confidence_college_department",
                "mapping_source_count": "mapping_source_count_college_department",
            }
        )
        output = output.merge(
            college_department,
            on=["college_name_normalized", "department_name_normalized"],
            how="left",
        )
        college_department_mask = output["major_group"].isna() & output[
            "major_group_college_department"
        ].notna()
        output.loc[college_department_mask, "major_group"] = output.loc[
            college_department_mask, "major_group_college_department"
        ]
        output.loc[college_department_mask, "mid_major_group"] = output.loc[
            college_department_mask, "mid_major_group_college_department"
        ]
        output.loc[college_department_mask, "small_major_group"] = output.loc[
            college_department_mask, "small_major_group_college_department"
        ]
        output.loc[college_department_mask, "mapping_confidence"] = output.loc[
            college_department_mask, "mapping_confidence_college_department"
        ]
        output.loc[college_department_mask, "mapping_source_count"] = output.loc[
            college_department_mask, "mapping_source_count_college_department"
        ]
        output.loc[college_department_mask, "mapping_method"] = "college_department_exact"
        output = output.drop(
            columns=[
                "major_group_college_department",
                "mid_major_group_college_department",
                "small_major_group_college_department",
                "mapping_confidence_college_department",
                "mapping_source_count_college_department",
            ]
        )

    if mapping is not None:
        exact = mapping.rename(
            columns={
                "major_group": "major_group_exact",
                "mid_major_group": "mid_major_group_exact",
                "small_major_group": "small_major_group_exact",
                "mapping_confidence": "mapping_confidence_exact",
                "mapping_source_count": "mapping_source_count_exact",
            }
        )
        output = output.merge(exact, on="department_name_normalized", how="left")
        exact_mask = output["major_group_exact"].notna()
        output.loc[exact_mask, "major_group"] = output.loc[exact_mask, "major_group_exact"]
        output.loc[exact_mask, "mid_major_group"] = output.loc[exact_mask, "mid_major_group_exact"]
        output.loc[exact_mask, "small_major_group"] = output.loc[exact_mask, "small_major_group_exact"]
        output.loc[exact_mask, "mapping_confidence"] = output.loc[exact_mask, "mapping_confidence_exact"]
        output.loc[exact_mask, "mapping_source_count"] = output.loc[exact_mask, "mapping_source_count_exact"]
        output.loc[exact_mask, "mapping_method"] = "exact"
        output = output.drop(
            columns=[
                "major_group_exact",
                "mid_major_group_exact",
                "small_major_group_exact",
                "mapping_confidence_exact",
                "mapping_source_count_exact",
            ]
        )

    if major_group_dominant_mapping is not None:
        dominant_major = major_group_dominant_mapping.rename(
            columns={
                "major_group": "major_group_dominant",
                "mapping_confidence": "mapping_confidence_dominant",
                "mapping_source_count": "mapping_source_count_dominant",
            }
        )
        output = output.merge(dominant_major, on="department_name_normalized", how="left")
        dominant_major_mask = output["major_group"].isna() & output["major_group_dominant"].notna()
        output.loc[dominant_major_mask, "major_group"] = output.loc[
            dominant_major_mask, "major_group_dominant"
        ]
        output.loc[dominant_major_mask, "mapping_confidence"] = output.loc[
            dominant_major_mask, "mapping_confidence_dominant"
        ]
        output.loc[dominant_major_mask, "mapping_source_count"] = output.loc[
            dominant_major_mask, "mapping_source_count_dominant"
        ]
        output.loc[dominant_major_mask, "mapping_method"] = "major_group_dominant"
        output = output.drop(
            columns=[
                "major_group_dominant",
                "mapping_confidence_dominant",
                "mapping_source_count_dominant",
            ]
        )

    if alias_mapping is not None:
        alias = alias_mapping.rename(
            columns={
                "major_group": "major_group_alias",
                "mid_major_group": "mid_major_group_alias",
                "small_major_group": "small_major_group_alias",
                "mapping_confidence": "mapping_confidence_alias",
                "mapping_source_count": "mapping_source_count_alias",
            }
        )
        output = output.merge(alias, on="department_alias_key", how="left")
        alias_mask = output["major_group"].isna() & output["major_group_alias"].notna()
        output.loc[alias_mask, "major_group"] = output.loc[alias_mask, "major_group_alias"]
        output.loc[alias_mask, "mid_major_group"] = output.loc[alias_mask, "mid_major_group_alias"]
        output.loc[alias_mask, "small_major_group"] = output.loc[alias_mask, "small_major_group_alias"]
        output.loc[alias_mask, "mapping_confidence"] = output.loc[alias_mask, "mapping_confidence_alias"]
        output.loc[alias_mask, "mapping_source_count"] = output.loc[alias_mask, "mapping_source_count_alias"]
        output.loc[alias_mask, "mapping_method"] = "alias"
        output = output.drop(
            columns=[
                "major_group_alias",
                "mid_major_group_alias",
                "small_major_group_alias",
                "mapping_confidence_alias",
                "mapping_source_count_alias",
            ]
        )

    return output[DEPARTMENT_COLUMNS]


def classify_quadrants(summary: pd.DataFrame) -> pd.DataFrame:
    summary = summary.copy()
    employment_cutoff = summary["employment_rate"].median()
    graduate_cutoff = summary["graduate_school_rate"].median()

    high_employment = summary["employment_rate"] >= employment_cutoff
    high_graduate = summary["graduate_school_rate"] >= graduate_cutoff

    summary.loc[high_employment & high_graduate, "quadrant"] = "고취업-고진학형"
    summary.loc[high_employment & ~high_graduate, "quadrant"] = "고취업-저진학형"
    summary.loc[~high_employment & high_graduate, "quadrant"] = "저취업-고진학형"
    summary.loc[~high_employment & ~high_graduate, "quadrant"] = "저취업-저진학형"
    return summary


def build_group_summary(
    department_metrics: pd.DataFrame,
    group_column: str,
    group_type: str,
    min_graduates: int,
) -> pd.DataFrame:
    grouped = (
        department_metrics.groupby(group_column, as_index=False)
        .agg(
            department_count=("department_name", "count"),
            graduates=("graduates", "sum"),
            employed=("employed", "sum"),
            continuing_education=("continuing_education", "sum"),
            graduate_school_continuing=("graduate_school_continuing", "sum"),
            employment_target=("employment_target", "sum"),
        )
        .query("graduates >= @min_graduates")
    )
    grouped = grouped.rename(columns={group_column: "group_name"})
    grouped["group_name"] = grouped["group_name"].fillna("미매핑").replace("", "미매핑")
    grouped["group_type"] = group_type

    grouped["employment_rate"] = safe_rate(grouped["employed"], grouped["employment_target"])
    grouped["continuing_education_rate"] = safe_rate(
        grouped["continuing_education"], grouped["graduates"]
    )
    grouped["graduate_school_rate"] = safe_rate(
        grouped["graduate_school_continuing"], grouped["graduates"]
    )

    summary = classify_quadrants(grouped)
    quadrant_order = {
        "고취업-고진학형": 0,
        "고취업-저진학형": 1,
        "저취업-고진학형": 2,
        "저취업-저진학형": 3,
    }
    summary["_quadrant_order"] = summary["quadrant"].map(quadrant_order)
    summary = summary.sort_values(
        ["_quadrant_order", "graduate_school_rate"], ascending=[True, False]
    )
    return summary[SUMMARY_COLUMNS]


def write_chart(summary: pd.DataFrame, path: Path, survey_date: str, title: str, subtitle: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False
    sns.set_theme(style="whitegrid", font="Malgun Gothic")

    employment_cutoff = summary["employment_rate"].median()
    graduate_cutoff = summary["graduate_school_rate"].median()

    fig, ax = plt.subplots(figsize=(13, 8))
    sns.scatterplot(
        data=summary,
        x="employment_rate",
        y="graduate_school_rate",
        hue="quadrant",
        size="graduates",
        sizes=(30, 550),
        palette=QUADRANT_COLORS,
        alpha=0.75,
        edgecolor="#333333",
        linewidth=0.35,
        ax=ax,
    )

    ax.axvline(employment_cutoff, color="#777777", linestyle="--", linewidth=1)
    ax.axhline(graduate_cutoff, color="#777777", linestyle="--", linewidth=1)
    ax.set_title(title, fontsize=17, weight="bold")
    ax.set_xlabel("취업률 (%)")
    ax.set_ylabel("대학원진학률 (%)")
    ax.text(
        0.01,
        0.98,
        f"조사기준일 {survey_date} / {subtitle}",
        transform=ax.transAxes,
        va="top",
        fontsize=10,
        color="#555555",
    )
    ax.text(
        employment_cutoff,
        ax.get_ylim()[1],
        f" 취업률 중앙값 {employment_cutoff:.1f}%",
        va="top",
        ha="left",
        fontsize=9,
        color="#555555",
    )
    ax.text(
        ax.get_xlim()[0],
        graduate_cutoff,
        f" 대학원진학률 중앙값 {graduate_cutoff:.1f}%",
        va="bottom",
        ha="left",
        fontsize=9,
        color="#555555",
    )

    top_labels = summary.nlargest(12, "graduates")
    for _, row in top_labels.iterrows():
        ax.annotate(
            row["group_name"],
            (row["employment_rate"], row["graduate_school_rate"]),
            xytext=(4, 4),
            textcoords="offset points",
            fontsize=8,
            color="#333333",
        )

    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles, labels, loc="center left", bbox_to_anchor=(1.01, 0.5), frameon=False)
    fig.tight_layout()
    fig.savefig(path, format=path.suffix.lstrip(".") or "svg", bbox_inches="tight")
    plt.close(fig)


def write_department_scatter(
    department_metrics: pd.DataFrame,
    path: Path,
    survey_date: str,
    title: str,
    subtitle: str,
    min_graduates: int,
) -> None:
    scatter = department_metrics.dropna(subset=["major_group"]).copy()
    scatter = scatter[scatter["graduates"] >= min_graduates].copy()
    if scatter.empty:
        return

    path.parent.mkdir(parents=True, exist_ok=True)
    plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False
    sns.set_theme(style="whitegrid", font="Malgun Gothic")

    employment_cutoff = scatter["employment_rate"].median()
    graduate_cutoff = scatter["graduate_school_rate"].median()
    palette = {
        group: MAJOR_GROUP_COLORS.get(group, "#666666")
        for group in sorted(scatter["major_group"].dropna().unique())
    }

    fig, ax = plt.subplots(figsize=(13.5, 9))
    sns.scatterplot(
        data=scatter,
        x="employment_rate",
        y="graduate_school_rate",
        hue="major_group",
        size="graduates",
        sizes=(18, 220),
        palette=palette,
        alpha=0.6,
        edgecolor="none",
        ax=ax,
    )

    ax.axvline(employment_cutoff, color="#777777", linestyle="--", linewidth=1)
    ax.axhline(graduate_cutoff, color="#777777", linestyle="--", linewidth=1)
    ax.set_title(title, fontsize=17, weight="bold")
    ax.set_xlabel("취업률(%)")
    ax.set_ylabel("대학원진학률(%)")
    ax.text(
        0.01,
        0.98,
        f"조사기준일 {survey_date} / {subtitle}",
        transform=ax.transAxes,
        va="top",
        fontsize=10,
        color="#555555",
    )
    ax.text(
        employment_cutoff,
        ax.get_ylim()[1],
        f" 취업률 중앙값 {employment_cutoff:.1f}%",
        va="top",
        ha="left",
        fontsize=9,
        color="#555555",
    )
    ax.text(
        ax.get_xlim()[0],
        graduate_cutoff,
        f" 대학원진학률 중앙값 {graduate_cutoff:.1f}%",
        va="bottom",
        ha="left",
        fontsize=9,
        color="#555555",
    )

    top_labels = scatter.nlargest(15, "graduates")
    for _, row in top_labels.iterrows():
        ax.annotate(
            row["department_name"],
            (row["employment_rate"], row["graduate_school_rate"]),
            xytext=(4, 4),
            textcoords="offset points",
            fontsize=7,
            color="#333333",
        )

    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles, labels, loc="center left", bbox_to_anchor=(1.01, 0.5), frameon=False)
    fig.tight_layout()
    fig.savefig(path, format=path.suffix.lstrip(".") or "svg", bbox_inches="tight")
    plt.close(fig)


def write_chart_styled(
    summary: pd.DataFrame,
    path: Path,
    survey_date: str,
    title: str,
    subtitle: str,
    min_graduates: int,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    configure_theme()
    sns.set_theme(style="white", font="Malgun Gothic")
    if path.name == CHART_OUTPUT.name:
        title = "KEDI 단과대학별 취업률·대학원진학률 분포"
        subtitle = "단과대학 단위 집계"

    employment_cutoff = summary["employment_rate"].median()
    graduate_cutoff = summary["graduate_school_rate"].median()

    fig, ax = plt.subplots(figsize=(13.2, 8.4))
    sns.scatterplot(
        data=summary,
        x="employment_rate",
        y="graduate_school_rate",
        hue="quadrant",
        size="graduates",
        sizes=(55, 640),
        palette=QUADRANT_COLORS,
        alpha=0.9,
        edgecolor="#fffdfa",
        linewidth=1.1,
        ax=ax,
    )

    ax.set_xlim(summary["employment_rate"].min() - 3, summary["employment_rate"].max() + 3)
    ax.set_ylim(summary["graduate_school_rate"].min() - 2, summary["graduate_school_rate"].max() + 3)
    add_quadrant_background(
        ax,
        employment_cutoff,
        graduate_cutoff,
        ("#e6efe7", "#e7edf7", "#f3e3d6", "#ece8e1"),
    )
    ax.axvline(employment_cutoff, color="#8f867b", linestyle=(0, (4, 4)), linewidth=1.15, zorder=1)
    ax.axhline(graduate_cutoff, color="#8f867b", linestyle=(0, (4, 4)), linewidth=1.15, zorder=1)
    style_axes(ax, y_grid=True, x_grid=True)
    add_header(ax, title, f"조사기준 {survey_date} · {subtitle}")
    ax.set_xlabel("취업률(%)")
    ax.set_ylabel("대학원진학률(%)")
    ax.text(
        employment_cutoff,
        ax.get_ylim()[1],
        f" 취업률 중앙값 {employment_cutoff:.1f}%",
        va="top",
        ha="left",
        fontsize=9,
        color="#6f6860",
    )
    ax.text(
        ax.get_xlim()[0],
        graduate_cutoff,
        f" 대학원진학률 중앙값 {graduate_cutoff:.1f}%",
        va="bottom",
        ha="left",
        fontsize=9,
        color="#6f6860",
    )

    top_labels = pd.concat(
        [
            summary.nlargest(8, "graduates"),
            summary.nlargest(2, "employment_rate"),
            summary.nlargest(2, "graduate_school_rate"),
        ]
    ).drop_duplicates("group_name")
    for _, row in top_labels.iterrows():
        ax.annotate(
            row["group_name"],
            (row["employment_rate"], row["graduate_school_rate"]),
            xytext=(6, 6),
            textcoords="offset points",
            fontsize=8,
            color="#2c2a28",
            bbox={"boxstyle": "round,pad=0.15", "facecolor": "#fffdfa", "edgecolor": "none", "alpha": 0.8},
        )

    handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor=color, markersize=9, label=label)
        for label, color in QUADRANT_COLORS.items()
    ]
    ax.legend(handles=handles, loc="upper left", ncol=2, frameon=False, bbox_to_anchor=(0, -0.14))
    add_source_note(
        ax,
        f"사분면 기준선은 각 축 중앙값. 집계 그룹은 졸업자 수 {min_graduates}명 이상만 포함. 버블 크기는 졸업자 수.",
    )
    fig.tight_layout()
    fig.savefig(path, format=path.suffix.lstrip(".") or "svg", bbox_inches="tight")
    plt.close(fig)


def write_department_scatter_styled(
    department_metrics: pd.DataFrame,
    path: Path,
    survey_date: str,
    title: str,
    subtitle: str,
    min_graduates: int,
) -> None:
    scatter = department_metrics.dropna(subset=["major_group"]).copy()
    scatter = scatter[scatter["graduates"] >= min_graduates].copy()
    if scatter.empty:
        return
    title = "KEDI 학과 단위 취업률·대학원진학률 분포"
    subtitle = "배경은 전체 학과, 강조 색상은 규모가 큰 학과"

    configure_theme()
    sns.set_theme(style="white", font="Malgun Gothic")
    path.parent.mkdir(parents=True, exist_ok=True)

    employment_cutoff = scatter["employment_rate"].median()
    graduate_cutoff = scatter["graduate_school_rate"].median()
    scatter["highlight"] = scatter["graduates"] >= scatter["graduates"].quantile(0.82)
    highlights = scatter[scatter["highlight"]].copy()

    palette = {
        group: MAJOR_GROUP_COLORS.get(group, "#666666")
        for group in sorted(scatter["major_group"].dropna().unique())
    }

    fig, ax = plt.subplots(figsize=(13.5, 9))
    ax.scatter(
        scatter["employment_rate"],
        scatter["graduate_school_rate"],
        s=18,
        color="#b8afa3",
        alpha=0.28,
        linewidths=0,
        zorder=1,
    )
    sns.scatterplot(
        data=highlights,
        x="employment_rate",
        y="graduate_school_rate",
        hue="major_group",
        size="graduates",
        sizes=(40, 260),
        palette=palette,
        alpha=0.88,
        edgecolor="#fffdfa",
        linewidth=0.85,
        legend=False,
        ax=ax,
        zorder=3,
    )

    ax.set_xlim(scatter["employment_rate"].min() - 3, scatter["employment_rate"].max() + 3)
    ax.set_ylim(scatter["graduate_school_rate"].min() - 2, scatter["graduate_school_rate"].max() + 3)
    add_quadrant_background(
        ax,
        employment_cutoff,
        graduate_cutoff,
        ("#e6efe7", "#e7edf7", "#f3e3d6", "#ece8e1"),
    )
    ax.axvline(employment_cutoff, color="#8f867b", linestyle=(0, (4, 4)), linewidth=1.0, zorder=2)
    ax.axhline(graduate_cutoff, color="#8f867b", linestyle=(0, (4, 4)), linewidth=1.0, zorder=2)
    style_axes(ax, y_grid=True, x_grid=True)
    add_header(ax, title, f"조사기준 {survey_date} · {subtitle}")
    ax.set_xlabel("취업률(%)")
    ax.set_ylabel("대학원진학률(%)")

    label_rows = pd.concat(
        [
            highlights.nlargest(10, "graduates"),
            scatter.nlargest(3, "graduate_school_rate"),
            scatter.nlargest(3, "employment_rate"),
        ]
    ).drop_duplicates("department_name")
    for _, row in label_rows.iterrows():
        ax.annotate(
            row["department_name"],
            (row["employment_rate"], row["graduate_school_rate"]),
            xytext=(6, 5),
            textcoords="offset points",
            fontsize=7,
            color="#2c2a28",
            bbox={"boxstyle": "round,pad=0.15", "facecolor": "#fffdfa", "edgecolor": "none", "alpha": 0.75},
            zorder=4,
        )

    handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor=color, markersize=8, label=label)
        for label, color in palette.items()
    ]
    ax.legend(handles=handles, loc="upper left", ncol=3, frameon=False, bbox_to_anchor=(0, -0.14))
    add_source_note(ax, "배경 점은 전체 학과, 강조 점은 졸업자 수 상위 18% 학과.")
    fig.tight_layout()
    fig.savefig(path, format=path.suffix.lstrip(".") or "svg", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    args = parse_args()
    raw = pd.read_csv(args.input, encoding=args.encoding)
    validate_columns(raw)

    mapping = load_exact_mapping(args.mapping_input)
    manual_mapping = load_manual_mapping(args.manual_mapping_input)
    college_department_mapping = load_college_department_mapping(
        args.college_department_mapping_input
    )
    exact_names = set() if mapping is None else set(mapping["department_name_normalized"])
    if manual_mapping is not None:
        exact_names |= set(manual_mapping["department_name_normalized"])
    if college_department_mapping is not None:
        exact_names |= set(college_department_mapping["department_name_normalized"])
    major_group_dominant_mapping = load_major_group_dominant_mapping(
        args.all_mapping_input, exact_names
    )
    alias_mapping = load_alias_mapping(args.alias_mapping_input)
    department_metrics = apply_mapping(
        add_metrics(raw),
        manual_mapping,
        college_department_mapping,
        mapping,
        major_group_dominant_mapping,
        alias_mapping,
    )
    summary = build_group_summary(department_metrics, "college_name", "college", args.min_graduates)
    survey_date = ", ".join(sorted(department_metrics["survey_date"].unique()))
    major_summary = None
    mapped_rows = int(department_metrics["major_group"].notna().sum())
    manual_rows = int((department_metrics["mapping_method"] == "manual").sum())
    college_department_rows = int(
        (department_metrics["mapping_method"] == "college_department_exact").sum()
    )
    exact_rows = int((department_metrics["mapping_method"] == "exact").sum())
    dominant_major_rows = int(
        (department_metrics["mapping_method"] == "major_group_dominant").sum()
    )
    alias_rows = int((department_metrics["mapping_method"] == "alias").sum())

    if department_metrics["major_group"].notna().any():
        major_summary = build_group_summary(
            department_metrics.dropna(subset=["major_group"]),
            "major_group",
            "major_group",
            args.min_graduates,
        )

    args.department_output.parent.mkdir(parents=True, exist_ok=True)
    args.summary_output.parent.mkdir(parents=True, exist_ok=True)
    department_metrics.to_csv(args.department_output, index=False, encoding="utf-8-sig")
    summary.to_csv(args.summary_output, index=False, encoding="utf-8-sig")
    write_chart_styled(
        summary,
        args.chart_output,
        survey_date,
        "KEDI 단과대학별 취업률-대학원진학률 4분면",
        "단과대학명 기준 임시 집계",
        args.min_graduates,
    )
    if major_summary is not None and not major_summary.empty:
        args.major_summary_output.parent.mkdir(parents=True, exist_ok=True)
        major_summary.to_csv(args.major_summary_output, index=False, encoding="utf-8-sig")
        write_chart_styled(
            major_summary,
            args.major_chart_output,
            survey_date,
            "KEDI 전공계열별 취업률-대학원진학률 4분면",
            "대학알리미 학과명 기반 전공계열 매핑",
            args.min_graduates,
        )

    if major_summary is not None and not major_summary.empty:
        write_department_scatter_styled(
            department_metrics,
            args.major_chart_output,
            survey_date,
            "KEDI 학과 단위 취업률-대학원진학률 분포",
            "학과 단위 분포, 색상은 전공계열",
            args.min_graduates,
        )

    print(f"Input rows: {len(raw)}")
    print(f"Survey date: {survey_date}")
    print(f"Mapped major-group rows: {mapped_rows}")
    print(f"Manual mapped rows: {manual_rows}")
    print(f"College-department exact rows: {college_department_rows}")
    print(f"Exact mapped rows: {exact_rows}")
    print(f"Major-group dominant fallback rows: {dominant_major_rows}")
    print(f"Alias mapped rows: {alias_rows}")
    print(f"Department metrics: {args.department_output}")
    print(f"College summary rows: {len(summary)}")
    print(f"College summary: {args.summary_output}")
    print(f"Quadrant chart: {args.chart_output}")
    if major_summary is not None and not major_summary.empty:
        print(f"Major summary rows: {len(major_summary)}")
        print(f"Major summary: {args.major_summary_output}")
        print(f"Major chart: {args.major_chart_output}")


if __name__ == "__main__":
    main()
