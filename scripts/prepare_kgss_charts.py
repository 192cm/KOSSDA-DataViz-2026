from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.ticker import MultipleLocator

from chart_style import ACCENT, TEXT, add_header, add_source_note, configure_theme, style_axes


ROOT = Path(__file__).resolve().parents[1]
INPUT_PATH = ROOT / "data" / "processed" / "kgss_selected_variables.csv"
TABLE_DIR = ROOT / "outputs" / "tables"
CHART_DIR = ROOT / "outputs" / "charts"

WEIGHT_COLUMN = "FINALWT"
YEAR_COLUMN = "YEAR"
MISSING_CODES = {-1, -2, -3, -4, -5, -6, -7, -8, -9}

SERIES_CONFIG = {
    "job_preference": {
        "title": "KGSS 노동시장 인식 변화: 현재 일자리는 얼마나 안정적인가",
        "subtitle": "가중치 적용, 연도별 유효응답 기준. 취업자 대상 일자리 안정성 인식 추세",
        "ylabel": "긍정 응답 비율(%)",
        "table_output": TABLE_DIR / "kgss_job_preference_summary.csv",
        "chart_output": CHART_DIR / "kgss_job_preference_trends.svg",
        "source_note": "WGSTAB 기준. 응답 1만 긍정으로 처리했고, 미취업자/비대상 응답은 제외.",
        "variables": [
            {
                "variable": "WGSTAB",
                "label": "현재 일자리가 안정적이다",
                "valid_codes": {1, 2, 3, 4},
                "positive_codes": {1},
            },
        ],
    },
    "success_path": {
        "title": "KGSS 성공 경로 인식 변화: 무엇이 앞서가게 만든다고 보는가",
        "subtitle": "가중치 적용, 관측 파동별 유효응답 기준. 2009·2014·2021·2023 비교",
        "ylabel": "중요하다고 본 비율(%)",
        "table_output": TABLE_DIR / "kgss_success_path_summary.csv",
        "chart_output": CHART_DIR / "kgss_success_path_trends.svg",
        "source_note": "성공 경로 문항은 반복 관측 파동만 연결했다. 긍정 비율은 1·2코드 기준이며, 연속 연간 추세로 해석하면 과하다.",
        "variables": [
            {
                "variable": "SUCDEFRT",
                "label": "노력",
                "valid_codes": {1, 2, 3, 4, 5},
                "positive_codes": {1, 2},
            },
            {
                "variable": "SUCDKNOW",
                "label": "능력",
                "valid_codes": {1, 2, 3, 4, 5},
                "positive_codes": {1, 2},
            },
            {
                "variable": "SUCDPOL",
                "label": "정치적 연줄",
                "valid_codes": {1, 2, 3, 4, 5},
                "positive_codes": {1, 2},
            },
        ],
    },
    "education_fairness": {
        "title": "KGSS 교육기회·공정성·재분배 인식 변화",
        "subtitle": "가중치 적용, 연도별 유효응답 기준. 개념이 다른 배경 인식 문항을 보조 비교",
        "ylabel": "긍정 응답 비율(%)",
        "table_output": TABLE_DIR / "kgss_education_fairness_summary.csv",
        "chart_output": CHART_DIR / "kgss_education_fairness_trends.svg",
        "source_note": "교육기회 단독 문항은 시점이 적어, 장기 비교를 위해 사회 공정성·재분배 태도 문항을 병치한 보조 차트다. 재분배 태도는 GOVEQINC 단일 변수 기준이다.",
        "y_range": (0, 100),
        "variables": [
            {
                "variable": "EQEDUC",
                "label": "교육기회는 평등하다",
                "valid_codes": {1, 2, 3, 4, 5},
                "positive_codes": {1, 2},
            },
            {
                "variable": "FAIR",
                "label": "사회는 대체로 공정하다",
                "valid_codes": {1, 2, 3},
                "positive_codes": {1, 2},
            },
            {
                "variable": "GOVEQINC",
                "label": "정부는 소득격차를 줄여야 한다",
                "valid_codes": {1, 2, 3, 4, 5},
                "positive_codes": {1, 2},
            },
        ],
    },
}


def adjust_endpoint_positions(
    endpoints: list[tuple[str, float, float, str]],
    min_gap: float = 2.4,
) -> list[tuple[str, float, float, float, str]]:
    if not endpoints:
        return []

    ordered = sorted(endpoints, key=lambda item: item[2], reverse=True)
    adjusted: list[tuple[str, float, float, float, str]] = []
    previous_y: float | None = None
    for label, year, value, color in ordered:
        label_y = value if previous_y is None else min(value, previous_y - min_gap)
        adjusted.append((label, year, value, label_y, color))
        previous_y = label_y
    return adjusted

COLOR_MAP = {
    "현재 일자리가 안정적이다": "#1c7c54",
    "노력": "#1c7c54",
    "능력": "#bc6c25",
    "정치적 연줄": "#8f4d7a",
    "교육기회는 평등하다": "#1c7c54",
    "사회는 대체로 공정하다": "#315c9b",
    "정부는 소득격차를 줄여야 한다": "#bc6c25",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build KGSS trend tables and charts for PPT slides.")
    parser.add_argument("--input", type=Path, default=INPUT_PATH)
    return parser.parse_args()


def weighted_share(
    frame: pd.DataFrame,
    variable: str,
    valid_codes: set[int],
    positive_codes: set[int],
) -> tuple[float, float, int]:
    values = pd.to_numeric(frame[variable], errors="coerce")
    valid = frame[values.isin(valid_codes)].copy()
    if valid.empty:
        return 0.0, 0.0, 0

    valid_values = pd.to_numeric(valid[variable], errors="coerce")
    weights = valid[WEIGHT_COLUMN] if WEIGHT_COLUMN in valid.columns else pd.Series(1.0, index=valid.index)
    total_weight = float(weights.sum())
    positive_weight = float(weights[valid_values.isin(positive_codes)].sum())
    share = round((positive_weight / total_weight) * 100, 2) if total_weight else 0.0
    return share, round(total_weight, 2), int(len(valid))


def build_series_table(df: pd.DataFrame, config: dict[str, object]) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    for item in config["variables"]:
        variable = item["variable"]
        label = item["label"]
        valid_codes = item["valid_codes"]
        positive_codes = item["positive_codes"]
        if variable not in df.columns:
            continue
        for year, group in df.groupby(YEAR_COLUMN, dropna=True):
            share, weighted_n, valid_n = weighted_share(group, variable, valid_codes, positive_codes)
            if valid_n == 0:
                continue
            rows.append(
                {
                    "year": int(year),
                    "variable": variable,
                    "label": label,
                    "weighted_positive_share": share,
                    "weighted_valid_n": weighted_n,
                    "valid_n": valid_n,
                }
            )
    summary = pd.DataFrame(rows)
    if summary.empty:
        return summary
    summary = summary.sort_values(["label", "year"]).reset_index(drop=True)
    return collapse_duplicate_labels(summary)


def collapse_duplicate_labels(summary: pd.DataFrame) -> pd.DataFrame:
    deduped_rows: list[dict[str, object]] = []
    for (label, year), group in summary.groupby(["label", "year"], as_index=False):
        best = group.sort_values(["valid_n", "weighted_valid_n"], ascending=False).iloc[0].to_dict()
        deduped_rows.append(best)
    return pd.DataFrame(deduped_rows).sort_values(["label", "year"]).reset_index(drop=True)


def write_line_chart(summary: pd.DataFrame, config: dict[str, object]) -> None:
    path: Path = config["chart_output"]
    path.parent.mkdir(parents=True, exist_ok=True)

    configure_theme()
    sns.set_theme(style="white", font="Malgun Gothic")

    fig, ax = plt.subplots(figsize=(12.8, 7.2))
    endpoints: list[tuple[str, float, float, str]] = []
    for label, group in summary.groupby("label"):
        color = COLOR_MAP.get(label, "#444444")
        ordered = group.sort_values("year")
        ax.plot(
            ordered["year"],
            ordered["weighted_positive_share"],
            marker="o",
            linewidth=3.0,
            markersize=7,
            markeredgewidth=1.6,
            markeredgecolor="#fffdfa",
            solid_capstyle="round",
            color=color,
            zorder=3,
        )
        last_row = ordered.iloc[-1]
        endpoints.append((label, float(last_row["year"]), float(last_row["weighted_positive_share"]), color))

    style_axes(ax, y_grid=True, x_grid=False)
    add_header(ax, config["title"], config["subtitle"])
    ax.set_xlabel("조사연도")
    ax.set_ylabel(config["ylabel"])
    years = sorted(summary["year"].unique())
    ax.set_xticks(years)
    ax.yaxis.set_major_locator(MultipleLocator(10))
    ax.margins(x=0.08)

    y_range = config.get("y_range")
    if y_range is None:
        y_min = max(0, summary["weighted_positive_share"].min() - 8)
        y_max = min(100, summary["weighted_positive_share"].max() + 8)
    else:
        y_min, y_max = y_range
    ax.set_ylim(y_min, y_max)
    for label, year, value, label_y, color in adjust_endpoint_positions(endpoints):
        ax.text(
            year + 0.25,
            label_y,
            f"{label} {value:.1f}%",
            fontsize=10,
            color=color,
            va="center",
            ha="left",
            fontweight="bold",
        )

    if summary["label"].nunique() == 1:
        peak = summary.loc[summary["weighted_positive_share"].idxmax()]
        ax.scatter(
            peak["year"],
            peak["weighted_positive_share"],
            s=120,
            facecolor=ACCENT,
            edgecolor="#fffdfa",
            linewidth=1.5,
            zorder=4,
        )
        ax.annotate(
            f"최고치 {peak['weighted_positive_share']:.1f}%",
            (peak["year"], peak["weighted_positive_share"]),
            xytext=(0, 16),
            textcoords="offset points",
            ha="center",
            fontsize=9,
            color=TEXT,
            bbox={"boxstyle": "round,pad=0.25", "facecolor": "#f4dfd1", "edgecolor": "none"},
        )

    add_source_note(ax, config["source_note"])
    fig.tight_layout()
    fig.savefig(path, format="svg", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    args = parse_args()
    df = pd.read_csv(args.input, encoding="utf-8-sig")
    if YEAR_COLUMN not in df.columns:
        raise ValueError(f"Missing required column: {YEAR_COLUMN}")

    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    for column in df.columns:
        if column == YEAR_COLUMN:
            continue
        df[column] = pd.to_numeric(df[column], errors="coerce")
        df.loc[df[column].isin(MISSING_CODES), column] = pd.NA

    for config in SERIES_CONFIG.values():
        summary = build_series_table(df, config)
        summary.to_csv(config["table_output"], index=False, encoding="utf-8-sig")
        write_line_chart(summary, config)
        print(f"Saved table: {config['table_output']}")
        print(f"Saved chart: {config['chart_output']}")


if __name__ == "__main__":
    main()
