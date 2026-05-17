# Worklog

## Project

KOSSDA 데이터 시각화 공모전 2026 준비 프로젝트.

핵심 질문:

- 대학원 진학은 성장의 선택일까, 취업 유예의 선택일까

분석 프레임:

- KEDI는 전공별 실제 취업률·대학원진학률 분포를 보여준다.
- KGSS는 노동시장 안정성, 교육·공정성, 성공 경로에 대한 인식을 보여준다.
- 두 데이터를 개인 수준으로 결합하지 않고, 현상과 인식의 구조를 함께 읽는다.

## Current Status

현재 기준으로 발표 제작에 직접 필요한 산출물은 최신화 완료 상태다.

완료된 핵심 작업:

- KEDI 전처리 완료
- 전공계열 매핑 완료
  - 전체 학과 `12,989`
  - 매핑 학과 `12,594`
  - 매핑 커버리지 `96.96%`
  - `college_department_exact 8,474`
  - `exact 4,000`
  - `manual 114`
  - `alias 6`
  - `unmapped 395`
- KEDI 발표용 차트 재디자인 완료
  - `outputs/charts/kedi_college_quadrant.svg`
  - `outputs/charts/kedi_major_quadrant.svg`
  - `outputs/charts/kedi_major_mapping_methods.svg`
- KGSS 추출 및 가용성 재정리 완료
  - 결측/비대상 코드 `-1~-9`를 유효응답에서 제외
  - `outputs/tables/kgss_variable_availability.csv`
  - `outputs/tables/kgss_variable_availability_by_year.csv`
- KGSS 차트 3종 재정의 및 재생성 완료
  - `kgss_job_preference_trends.svg`
    - 기존 `RSECJOB/RHINC/RPROMOTN` 중심 해석에서 철수
    - `WGSTAB` 기반 장기 시계열로 재정의
  - `kgss_education_fairness_trends.svg`
    - `GOODSCHL/UNIVEQUL` 2시점 한계를 인정
    - `EQEDUC`, `FAIR`, `GOVEQINC/GOVEQINC23` 기반 장기 시계열로 재정의
  - `kgss_success_path_trends.svg`
    - `2009, 2014, 2021, 2023` 반복 관측 파동 비교 차트로 명시
- 발표 문서 최신화 완료
  - `slides/slide_outline.md`
  - `slides/slide_script.md`
  - `slides/ppt_handoff.md`
  - `outputs/tables/kgss_ppt_chart_selection.csv`
- 프로젝트 문서 최신화 완료
  - `README.md`
  - `docs/steps/Step5_KGSS_변수확정_및_KOSSDA분석설계.md`
  - `docs/steps/Step6_PPT_스토리라인_초안.md`
  - `docs/steps/Step7_KGSS_원자료확보_및_추출준비.md`

## Current KGSS Interpretation

### 1. Labor-market stability

메인 차트:

- `outputs/charts/kgss_job_preference_trends.svg`

현재 해석:

- 이 차트는 더 이상 “좋은 일자리 기준 일반” 차트가 아니다.
- `WGSTAB` 기준의 노동시장 안정성 인식 장기 시계열이다.
- usable years:
  - `2003, 2004, 2006-2014, 2016, 2018, 2021, 2023`
- 대체로 긍정 응답은 `82~89%` 범위다.

### 2. Education and fairness

메인 차트:

- `outputs/charts/kgss_education_fairness_trends.svg`

현재 해석:

- 이 차트는 더 이상 `GOODSCHL/UNIVEQUL` 단일 문항 추세 차트가 아니다.
- 교육·공정성 인식 장기 시계열이다.
- 사용 변수:
  - `EQEDUC`
  - `FAIR`
  - `GOVEQINC`
  - `GOVEQINC23`

중요한 사실:

- `GOODSCHL` 유효연도는 `2009, 2014`뿐이다.
- `UNIVEQUL` 유효연도도 `2009, 2014`뿐이다.
- 따라서 이 둘은 메인 장기 추세 차트에서 제외했다.

### 3. Success path

메인 차트:

- `outputs/charts/kgss_success_path_trends.svg`

현재 해석:

- 이 차트는 연간 장기 추세가 아니다.
- 반복 관측 파동 비교 차트다.
- 사용 변수:
  - `SUCDEFRT`
  - `SUCDKNOW`
  - `SUCDPOL`
- usable waves:
  - `2009, 2014, 2021, 2023`

보조 해석:

- `노력`과 `능력` 중요도는 높게 유지된다.
- `정치적 연줄`도 완전히 배제되지는 않는다.

## Key Files

분석 스크립트:

- `scripts/build_major_mapping.py`
- `scripts/prepare_kedi.py`
- `scripts/prepare_mapping_chart.py`
- `scripts/prepare_kgss.py`
- `scripts/prepare_kgss_charts.py`
- `scripts/chart_style.py`

발표용 문서:

- `slides/slide_outline.md`
- `slides/slide_script.md`
- `slides/ppt_handoff.md`

핵심 산출물:

- `outputs/charts/kedi_college_quadrant.svg`
- `outputs/charts/kedi_major_quadrant.svg`
- `outputs/charts/kedi_major_mapping_methods.svg`
- `outputs/charts/kgss_job_preference_trends.svg`
- `outputs/charts/kgss_education_fairness_trends.svg`
- `outputs/charts/kgss_success_path_trends.svg`
- `outputs/tables/kgss_variable_availability.csv`
- `outputs/tables/kgss_variable_availability_by_year.csv`
- `outputs/tables/kgss_ppt_chart_selection.csv`

## Commands

KEDI 재생성:

```powershell
C:\Users\kyle0\miniconda3\envs\kossda-dataviz\python.exe .\scripts\prepare_kedi.py
C:\Users\kyle0\miniconda3\envs\kossda-dataviz\python.exe .\scripts\prepare_mapping_chart.py
```

KGSS 가용성 및 차트 재생성:

```powershell
C:\Users\kyle0\miniconda3\envs\kossda-dataviz\python.exe .\scripts\prepare_kgss.py
C:\Users\kyle0\miniconda3\envs\kossda-dataviz\python.exe .\scripts\prepare_kgss_charts.py
```

## Remaining Work

직접적인 분석 수정, 차트 생성, 발표 자동 생성까지 완료된 상태다.

우선순위:

1. `outputs/presentations/kossda_dataviz_2026_structural_paths_final.pptx` 최종 수동 검토
2. 심사 피드백이 생기면 `slides/*`, `slides/presentation/*`, `WORKLOG.md`에만 최소 범위 반영
3. 제출본 기준 산출물 경로와 실행 절차를 `README.md`와 일치 상태로 유지

### 2026-05-17 진행 메모

- `slides/presentation/*.mjs` 기반 10장 발표 덱 자동 생성 경로 추가
- 생성 스크립트: `slides/presentation/build_deck.mjs`
- 최종 산출물: `outputs/presentations/kossda_dataviz_2026_structural_paths_final.pptx`
- Slide 8은 "구조와 인식의 만남"으로, Slide 9는 "무엇을 보여주고 무엇을 보여주지 않는가"로 압축
- 최종 보수 작업 완료: Slide 3, 7, 9 레이아웃 경고 해소 및 발표 문장 밀도 축소
- 최종 QA: 전체 10장 `check_layout_quality` 경고/오류 0건 확인

## Notes For Another Session

다른 세션이 바로 이어받을 때 반드시 알아야 할 점:

- KGSS 차트 3종은 서로 같은 종류의 시계열이 아니다.
- `job_preference`는 사실상 `WGSTAB` 장기 시계열이다.
- `education_fairness`는 `GOODSCHL/UNIVEQUL` 차트가 아니라 확장된 교육·공정성 인식 차트다.
- `success_path`는 `2009, 2014, 2021, 2023` 파동 비교다.
- `kgss_variable_availability*.csv`는 유효응답 기준으로 다시 계산되어 있으므로, 예전 문서의 “100% present” 해석을 따르면 안 된다.
- 발표에 직접 쓰는 최신 문서는 `slides/*`와 `ppt_handoff.md`다.

## 2026-05-17 비판 리뷰 후속 계획

- `docs/reviews/CRITICAL_REVIEW.md`를 검토하고 다음 수정 라운드용 실행 계획으로 정리했다.
- 1순위 수정
  - Slide 10 결론을 "경우에 따라 다르다"에서 멈추지 말고 최소 1개의 구체 명제로 다시 쓴다.
  - Slide 8에서 KEDI 결과 분포와 KGSS 인식 추세를 어떻게 함께 읽는지 연결 논리를 명시한다.
  - Slide 6 문구를 수정해 `WGSTAB`가 대학원 진학 동기의 직접 측정이 아니라 노동시장 배경 인식 지표로만 읽히게 한다.
  - `취업 유예 의심형`, `취약 진로형` 같은 사분면 명칭을 더 중립적인 용어로 교체한다.
- 2순위 수정
  - Slide 7에서 `success_path`와 `education_fairness`를 한 장에 둘지, 분리할지 다시 판단한다.
  - Slide 9의 한계 설명을 압축하고, 병합 미시자료 부재·직접 동기 측정 부재·인과 주장 부재를 선명하게 적는다.
  - 중앙값 기준 사용 이유와 최소 졸업생 수 필터 적용 범위를 문서나 각주에 남긴다.
- 방법론 및 차트 점검
  - `education_fairness` 차트가 교육기회, 사회 공정성, 소득재분배 선호를 과도하게 섞고 있는지 검토하고 필요하면 분리하거나 제목을 좁힌다.
  - `GOVEQINC`와 `GOVEQINC23`를 하나의 시계열로 잇는 코드북 근거를 문서화한다.
  - `prepare_kgss_charts.py`의 단일 최고치 주석, 종점 레이블 겹침, Y축 비교 가능성 문제를 점검한다.
  - 성공 경로 변수의 `positive_codes = {1, 2}`는 실질적 발견이 아니라 임계값 선택이라는 점이 드러나도록 해석 문구를 조정한다.
- 영향 파일
  - `slides/presentation/slide-06.mjs`
  - `slides/presentation/slide-07.mjs`
  - `slides/presentation/slide-08.mjs`
  - `slides/presentation/slide-09.mjs`
  - `slides/presentation/slide-10.mjs`
  - `scripts/prepare_kedi.py`
  - `scripts/prepare_kgss_charts.py`

## 2026-05-18 비판 리뷰 반영 내역

- 1순위 수정 실제 반영 완료
  - Slide 6에서 `WGSTAB`를 대학원 진학 동기가 아니라 취업자 기준 노동시장 안정성 배경 인식 지표로 명확히 제한했다.
  - Slide 8에서 KEDI 결과 분포와 KGSS 배경 인식을 나란히 읽는 연결 논리를 더 구체적으로 적었다.
  - Slide 10 결론을 "경우에 따라 다르다" 수준에서 멈추지 않고, 공학·자연과학과 인문사회·예체능의 차이를 직접 명시하는 문장으로 바꿨다.
  - Slide 9 한계 문구를 정리해 개인 수준 동기, 인과 추정, 단정적 낙인을 보여주지 않는다는 점을 더 선명하게 적었다.
- 슬라이드 보조 문서 동기화 완료
  - `slides/slide_outline.md`
  - `slides/slide_script.md`
  - 발표 코드와 해설 문서가 같은 메시지를 유지하도록 문구를 맞췄다.
- KEDI 사분면 명칭 중립화 완료
  - `전문성 투자형`, `즉시 취업형`, `취업 유예 의심형`, `취약 진로형`을
    `고취업-고진학형`, `고취업-저진학형`, `저취업-고진학형`, `저취업-저진학형`으로 교체했다.
  - `scripts/prepare_kedi.py`에서 사분면 분류, 정렬 순서, 범례 색상 라벨을 함께 수정했다.
  - 차트 각주에 중앙값 기준선 사용과 `min_graduates` 필터 적용 사실을 드러나게 했다.
- KGSS 차트 해석 보정 완료
  - `scripts/prepare_kgss_charts.py`에서 `education_fairness` 차트 제목과 각주를 개념 혼합이 드러나도록 수정했다.
  - 다중 시리즈 차트에서 단일 최고치만 강조하던 주석을 제거했다.
  - 종점 레이블 겹침을 줄이도록 레이블 배치 로직을 보정했다.
  - 성공 경로 차트 각주에 `positive_codes = {1, 2}`가 임계값 선택이라는 점이 드러나도록 설명을 보강했다.
- 산출물 재생성 완료
  - `outputs/tables/kedi_college_quadrant_summary.csv`
  - `outputs/tables/kedi_major_quadrant_summary.csv`
  - `outputs/charts/kedi_college_quadrant.svg`
  - `outputs/charts/kedi_major_quadrant.svg`
  - `outputs/charts/kgss_job_preference_trends.svg`
  - `outputs/charts/kgss_success_path_trends.svg`
  - `outputs/charts/kgss_education_fairness_trends.svg`
  - `outputs/presentations/kossda_dataviz_2026_structural_paths_final.pptx`
- 아직 남은 항목
  - `GOVEQINC`와 `GOVEQINC23`를 하나의 시계열로 잇는 코드북 근거 문서화
  - `education_fairness` 차트의 완전 분리 여부 판단

## 2026-05-18 KGSS 변수 정리 후속 메모

- `GOVEQINC23`는 현재 권위 있는 원자료 `Eng_data_CUM0062_V3.DTA`에 존재하지 않는 별도 변수임을 확인했다.
- 기존 `data/processed/kgss_selected_variables.csv`에 남아 있던 `GOVEQINC23`는 예전 추출 CSV를 다시 입력으로 사용하던 흐름에서 유지된 파생 컬럼으로 판단했다.
- 이에 따라 `scripts/prepare_kgss.py`에서 `GOVEQINC23`를 제거하고, `scripts/prepare_kgss_charts.py`에서도 재분배 태도 시계열을 `GOVEQINC` 단일 변수 기준으로 수정했다.
- `scripts/prepare_kgss.py`의 입력 파일 탐색은 하위 폴더까지 찾도록 수정했고, `Eng_data_CUM0062_V3.DTA`를 우선 선택하도록 정리했다.
- 재생성 완료:
  - `data/processed/kgss_selected_variables.csv`
  - `outputs/tables/kgss_variable_availability.csv`
  - `outputs/tables/kgss_variable_availability_by_year.csv`
  - `outputs/tables/kgss_education_fairness_summary.csv`
  - `outputs/charts/kgss_education_fairness_trends.svg`
- 내부 근거 문서:
  - `docs/reviews/KGSS_GOVEQINC_NOTE.md`
- 판단:
  - `education_fairness` 차트는 지금 단계에서 분리하지 않고 보조 차트로 유지한다.
  - 대신 교육기회·사회 공정성·재분배 태도를 병치한 배경 차트라는 점을 제목과 각주에서 명시한다.
