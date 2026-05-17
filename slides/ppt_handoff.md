# PPT Handoff

## Goal

Produce a 10-slide PPT for the KOSSDA DataViz 2026 project.

Main analytical question:

- `대학원 진학은 성장의 선택일까, 취업 유예의 선택일까`

The deck must not frame this as a simple good/bad judgment.
It must present graduate-school progression as a structurally different choice across majors.

## Non-Negotiables

- Keep the deck to 10 slides.
- Keep Slide 9 as a limitations / defense slide.
- Do not present KGSS and KEDI as merged individual-level data.
- Do not imply causal proof.
- Avoid strong deterministic labels.
- Distinguish long-run trend charts from repeated-wave comparison charts.

## Slide Structure

1. 질문 제시
2. 왜 이 질문이 중요한가
3. 데이터 해석 프레임
4. 학과 단위 분포
5. 계열 매핑과 해석 신뢰도
6. 노동시장 안정성 인식
7. 성공 경로와 교육·공정성 인식
8. 통합 해석
9. 한계와 방어 논리
10. 결론

Detailed wording and speaker logic:

- `slides/slide_outline.md`
- `slides/slide_script.md`

## Required Visuals

- Slide 4:
  - `outputs/charts/kedi_major_quadrant.svg`
- Slide 5:
  - `outputs/charts/kedi_major_mapping_methods.svg`
  - optional support: `outputs/tables/kedi_major_quadrant_summary.csv`
- Slide 6:
  - `outputs/charts/kgss_job_preference_trends.svg`
- Slide 7:
  - `outputs/charts/kgss_success_path_trends.svg`
  - support: `outputs/charts/kgss_education_fairness_trends.svg`
  - note: `EQEDUC`, `FAIR`, `GOVEQINC`를 병치한 보조 차트이며 교육 단독 시계열이 아님

Reference selection file:

- `outputs/tables/kgss_ppt_chart_selection.csv`

## Required Quantitative Points

- KEDI total departments: `12,989`
- Mapped departments: `12,594`
- Mapping coverage: `96.96%`
- `college_department_exact`: `8,474`
- `exact`: `4,000`
- `manual`: `114`
- `alias`: `6`
- `unmapped`: `395`

KGSS points to preserve:

- Labor-market stability:
  - `WGSTAB` positive share is roughly `82~89%`
  - usable years: `2003, 2004, 2006-2014, 2016, 2018, 2021, 2023`
- Success path:
  - `노력` 중요도 `76~86%`
  - `능력` 중요도 `75~78%`
  - `정치적 연줄` 중요도 `26~34%`
  - wave comparison only: `2009, 2014, 2021, 2023`
- Education and fairness:
  - `교육기회는 평등하다` `41.9~51.9%`
  - `사회는 대체로 공정하다` `68.5~92.6%`
  - `정부는 소득격차를 줄여야 한다` `54.7~80.3%`

## Citation Requirement

The presentation must include or append a source note that cites KGSS/KOSSDA properly.

Use this citation form:

`Kim, Jibum. Korean General Social Survey, 2003-2023 [Cumulative File] [Dataset]. Survey Research Center, Sungkyunkwan University [Producers]. Korea Social Science Data Archive (KOSSDA) [Distributors], 2025-04-22, https://doi.org/10.22687/KOSSDA-A1-CUM-0062-V3.`

## Design Direction

- Keep the layout editorial and restrained, not flashy.
- Prioritize legibility over decorative effects.
- Use chart-first storytelling.
- Avoid crowded text blocks.
- Keep tone analytical and defensible.

## Delivery Standard

The deck should be ready for review by a skeptical judge.

That means:

- every chart has one clear message
- no slide should overclaim
- the flow from KEDI to KGSS must feel intentional
- Slide 9 must explicitly state what the analysis does and does not claim
