# KOSSDA-DataViz-2026

KOSSDA 데이터 시각화 공모전 2026 준비 프로젝트다.  
주제는 대학원 진학을 긍정 또는 부정으로 단순 평가하지 않고, 전공계열과 노동시장 조건에 따라 `전문성 투자`, `즉시 취업`, `취업 유예`, `취약 진로`를 구분해 해석하는 것이다.

## Research Question

- 대학원 진학은 성장의 선택인가, 취업 유예의 선택인가?
- 전공계열별 취업률과 대학원 진학률은 어떻게 다른가?
- 교육, 직업 안정성, 계층 이동에 대한 인식은 진학 선택과 어떤 배경을 이루는가?

## Data Sources

- KEDI 고등교육기관 졸업자 취업통계조사 원자료
- AcademyInfo 학과 리스트 및 계열 분류 자료
- KOSSDA KGSS 2003-2025 누적 자료
- 필요 시 KOSIS 등 보조 지표

## Current Scope

- KEDI 원자료 전처리 완료
- 전공계열 매핑 파이프라인 구축 완료
- 대학/전공계열 기준 1차 사분면 요약표와 차트 생성 완료
- KGSS 변수 확정 및 Step5 분석 설계 문서화 진행 예정

## Repository Structure

```text
data/
  raw/
  processed/
notebooks/
scripts/
outputs/
  charts/
  tables/
slides/
```

## Key Scripts

- `scripts/build_major_mapping.py`
  - AcademyInfo 자료를 바탕으로 학과명 및 단과대학+학과명 기준 매핑 사전을 생성한다.
- `scripts/prepare_kedi.py`
  - KEDI CSV를 전처리하고 취업률, 진학률, 대학원 진학률을 계산한다.
  - 전공계열 매핑을 적용하고 요약표 및 SVG 차트를 생성한다.

## Mapping Strategy

전공계열 매핑은 다음 순서로 적용한다.

1. `manual`
2. `college_department_exact`
3. `exact`
4. `major_group_dominant`
5. `alias`

현재 기준 KEDI 12,989개 학과 행 중 12,594개가 매핑되어 약 96.95% 커버리지를 확보했다.

## Outputs

- `data/processed/kedi_department_metrics.csv`
- `outputs/tables/kedi_college_quadrant_summary.csv`
- `outputs/tables/kedi_major_quadrant_summary.csv`
- `outputs/charts/kedi_college_quadrant.svg`
- `outputs/charts/kedi_major_quadrant.svg`

## Environment

- 권장 환경: `kossda-dataviz`
- Python 3.11
- 의존성 설치:

```powershell
pip install -r requirements.txt
```

## Run

```powershell
C:\Users\kyle0\miniconda3\envs\kossda-dataviz\python.exe .\scripts\build_major_mapping.py
C:\Users\kyle0\miniconda3\envs\kossda-dataviz\python.exe .\scripts\prepare_kedi.py
```

## Next Steps

- KGSS 코드북 기준 핵심 변수 확정
- Step5 분석 설계 문서 작성
- PPT 10장 구성 초안 정리
