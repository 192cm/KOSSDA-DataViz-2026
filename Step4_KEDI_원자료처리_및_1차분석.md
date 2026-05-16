# [Step 4] KEDI 원자료 처리 및 1차 분석

## 1. 이번 단계의 목표

Step3에서 설계한 분석 구조를 실제 KEDI 원자료에 적용해 1차 산출물을 만든다.

이번 단계에서 수행한 작업은 다음과 같다.

- conda 가상환경 생성
- 분석용 `requirements.txt` 작성 및 패키지 설치
- KEDI 학과별 졸업 후 상황 최신 CSV 원자료 확보
- 실제 컬럼명 검증
- `prepare_kedi.py`를 pandas 기반으로 리팩터링
- 대학알리미 학과 리스트 기반 전공계열 매핑 후보 사전 생성
- 단과대학명 기준 4분면과 전공계열 기준 4분면 초안 생성
- 학과명 별칭 기반 fallback 매핑 추가로 전공계열 커버리지 개선

---

## 2. 분석 환경

### Conda 환경

- 환경명: `kossda-dataviz`
- Python: 3.11
- 위치: `C:\Users\kyle0\miniconda3\envs\kossda-dataviz`

### 실행 방법

PowerShell에서:

```powershell
C:\Users\kyle0\miniconda3\Scripts\conda.exe activate kossda-dataviz
python .\scripts\prepare_kedi.py
```

또는 activate 없이 직접 실행:

```powershell
C:\Users\kyle0\miniconda3\envs\kossda-dataviz\python.exe .\scripts\prepare_kedi.py
```

### 주요 패키지

`requirements.txt`에 분석 패키지를 정리했다.

- pandas
- numpy
- matplotlib
- seaborn
- plotly
- openpyxl
- requests
- scipy
- statsmodels
- scikit-learn
- jupyterlab

설치 확인 버전:

| 패키지 | 버전 |
|---|---:|
| pandas | 3.0.3 |
| numpy | 2.4.5 |
| matplotlib | 3.10.9 |
| seaborn | 0.13.2 |
| plotly | 6.7.0 |
| scipy | 1.17.1 |
| statsmodels | 0.14.6 |
| scikit-learn | 1.8.0 |

---

## 3. 확보한 최신 원자료

### 파일

- `data/raw/kedi_department_outcomes_2026-01-21.csv`

### 출처

- 공공데이터포털 `한국교육개발원_고등교육기관 졸업자 학과별 졸업 후 상황_20260121`
- 원천 페이지: https://www.data.go.kr/data/15042211/fileData.do
- 직접 다운로드 URL: https://www.data.go.kr/cmm/cmm/fileDownload.do?atchFileId=FILE_000000003585726&fileDetailSn=1&insertDataPrcus=N

### 원자료 특성

- 등록일/수정일: 2026-01-21
- 원자료 내 조사 기준일: `2024-12-31`
- 인코딩: CP949
- 행 수: 12,989개 학과 행
- 분석 단위: 학과명, 단과대학명
- 현재 원자료에는 전공계열 컬럼이 없다.

참고로 이전 검증용 파일 `data/raw/kedi_department_outcomes_2022-12-31.csv`도 남겨두었다. 최신 분석의 기본 입력은 2026-01-21 등록본이다.

### 전공계열 매핑 보강 자료

- `data/raw/academyinfo_department_list_2024-10-07.xlsx`
- 출처: 교육부 `대학알리미_학교별 학부_학과(전공) 리스트_20241007`
- 공공데이터포털 안내 페이지: https://www.data.go.kr/data/15139338/fileData.do
- 원문 제공처: 대학알리미 자료실
- 자료기준일: `2024-10-07`
- 전체 행: 55,228개

이 파일에는 `대계열분류`, `중계열분류`, `소계열분류`, `대학자체대계열`이 포함되어 있어 KEDI 학과명에 전공계열을 보강하는 참고 자료로 쓸 수 있다.

---

## 4. 실제 확인된 주요 컬럼

| 구분 | 확인된 컬럼 |
|---|---|
| 식별 | 조사회차, 단과대학명, 학과명 |
| 졸업자 | 졸업자_남, 졸업자_여 |
| 취업자 | 건보가입취업자_남/여, 교내취업자_남/여, 해외취업자_남/여, 농림어업종사자_남/여, 개인창작활동종사자_남/여, 1인창사업자_남/여, 프리랜서_남/여 |
| 진학자 | 진학자_남, 진학자_여 |
| 제외 항목 | 입대자, 취업불가능자_남/여, 외국인유학생_남/여, 제외인정자_남/여 |
| 대학원 진학 | 국내진학자_대학원_남/여, 국외진학자_대학원_남/여 |
| 기타 | 기타_남/여, 미상_남/여, 입학당시기취업자_남/여 |

Step3의 계산식과 필요한 컬럼은 일치한다. 다만 `전공계열`은 없으므로 별도 보강이 필요하다.

---

## 5. 작성한 처리 스크립트

### 파일

- `scripts/prepare_kedi.py`
- `scripts/build_major_mapping.py`

### 입력

- 기본 입력: `data/raw/kedi_department_outcomes_2026-01-21.csv`
- 옵션 입력: `--input <CSV 경로>`
- 전공계열 매핑 입력: `data/processed/academyinfo_department_major_mapping_reliable.csv`
- 별칭 매핑 입력: `data/processed/academyinfo_department_major_mapping_alias.csv`

### 출력

- `data/processed/kedi_department_metrics.csv`
- `outputs/tables/kedi_college_quadrant_summary.csv`
- `outputs/charts/kedi_college_quadrant.svg`
- `data/processed/academyinfo_department_major_mapping_all.csv`
- `data/processed/academyinfo_department_major_mapping_reliable.csv`
- `data/processed/academyinfo_department_major_mapping_alias.csv`
- `outputs/tables/kedi_major_quadrant_summary.csv`
- `outputs/charts/kedi_major_quadrant.svg`

### 스크립트 특징

- pandas 기반으로 원자료를 읽고 계산한다.
- CP949 원자료를 읽고 UTF-8-SIG CSV로 저장한다.
- 학과별 지표를 계산한 뒤 단과대학명 기준으로 집계한다.
- `build_major_mapping.py`는 대학알리미 XLSX에서 `학과명 -> 전공계열` 후보 사전을 만든다.
- `prepare_kedi.py`는 매핑 CSV가 있으면 학과명 정규화 기준으로 전공계열을 병합한다.
- exact 매핑이 없으면 `학과/전공/학부/계열` 접미어를 벗긴 별칭 키로 fallback 매핑을 시도한다.
- 취업률과 대학원진학률의 중앙값을 기준선으로 삼아 4분면 유형을 자동 분류한다.
- matplotlib/seaborn으로 SVG 산점도 차트를 생성한다.
- GUI가 없는 실행 환경에서도 작동하도록 matplotlib 백엔드를 `Agg`로 고정했다.

---

## 6. 계산 지표

```text
졸업자 = 졸업자_남 + 졸업자_여

취업자 =
  건보가입취업자
  + 교내취업자
  + 해외취업자
  + 농림어업종사자
  + 개인창작활동종사자
  + 1인창사업자
  + 프리랜서

전체진학자 = 진학자_남 + 진학자_여

대학원진학자 =
  국내진학자_대학원_남
  + 국내진학자_대학원_여
  + 국외진학자_대학원_남
  + 국외진학자_대학원_여

취업대상자 =
  졸업자
  - (전체진학자 + 입대자 + 취업불가능자 + 제외인정자 + 외국인유학생)

취업률 = 취업자 / 취업대상자 * 100

전체진학률 = 전체진학자 / 졸업자 * 100

대학원진학률 = 대학원진학자 / 졸업자 * 100
```

---

## 7. 최신본 기준 1차 산출물 요약

### 학과별 지표

- 파일: `data/processed/kedi_department_metrics.csv`
- 행 수: 12,989개
- 주요 컬럼:
  - `survey_date`
  - `college_name`
  - `department_name`
  - `department_name_normalized`
  - `department_alias_key`
  - `major_group`
  - `mid_major_group`
  - `small_major_group`
  - `mapping_method`
  - `mapping_confidence`
  - `mapping_source_count`
  - `graduates`
  - `employed`
  - `continuing_education`
  - `graduate_school_continuing`
  - `employment_target`
  - `employment_rate`
  - `continuing_education_rate`
  - `graduate_school_rate`

### 단과대학 기준 4분면 요약

- 파일: `outputs/tables/kedi_college_quadrant_summary.csv`
- 행 수: 381개
- 집계 기준: 단과대학명
- 필터: 졸업자 30명 이상

### 전공계열 매핑 사전

- 파일: `data/processed/academyinfo_department_major_mapping_all.csv`
- 행 수: 20,257개 학과명 정규화 키

- 파일: `data/processed/academyinfo_department_major_mapping_reliable.csv`
- 행 수: 1,979개
- 기준: `mapping_confidence >= 0.8` and `mapping_source_count >= 3`

- 파일: `data/processed/academyinfo_department_major_mapping_alias.csv`
- 행 수: 1,654개
- 기준: alias 키 기준으로 전공계열 우세도가 높고 source count가 충분한 경우만 사용

### 전공계열 기준 4분면 요약

- 파일: `outputs/tables/kedi_major_quadrant_summary.csv`
- 집계 기준: `major_group`
- 매핑된 KEDI 학과 행 수: 5,597 / 12,989
- exact 매핑: 4,000행
- alias fallback 매핑: 1,597행
- 전공계열 커버리지: 43.09%
- 현재 5개 전공계열이 집계됨

### 4분면 차트

- 파일: `outputs/charts/kedi_college_quadrant.svg`
- x축: 취업률
- y축: 대학원진학률
- 점 크기: 졸업자 수
- 색상: 4분면 유형

---

## 8. 1차 결과에서 보이는 패턴

이번 결과는 데이터 처리 검증용 초안이다. 단과대학명 기준 집계이므로 최종 해석으로 사용하기 전 전공계열 매핑이 필요하다.

그래도 최신본 기준으로 다음 패턴을 확인할 수 있다.

- 취업률과 대학원진학률이 모두 높은 단과대학군이 존재한다.
  - 예: 바이오시스템대학, 정보바이오융합대학, KU융합과학기술원, 엘텍공과대학, 인공지능융합대학
  - 이들은 `전문성 투자형` 후보로 볼 수 있다.
- 취업률은 낮지만 대학원진학률이 높은 단과대학군도 존재한다.
  - 이들은 `취업 유예 의심형` 또는 `노동시장 진입 지연형` 후보로 검토할 수 있다.
- 다만 단과대학명은 학교별 명칭 차이가 크고, 동일 명칭이라도 전공 구성의 차이가 있을 수 있다.
  - 따라서 이 결과는 "분석 가능성 확인"으로만 사용한다.

전공계열 매핑을 붙여 만든 1차 요약에서는 아래처럼 읽힌다.

- `공학계열`, `자연과학계열`은 상대적으로 `전문성 투자형` 쪽에 위치한다.
- `예체능계열`은 `취업 유예 의심형` 쪽에 위치한다.
- `인문사회계열`은 `취약 진로형`으로 분류된다.
- `의학계열`은 `즉시 취업형`으로 분류된다.

다만 이 결과는 학과명 기반 자동 매핑이므로, 최종 해석 전에 커버리지와 오매핑 가능성을 더 점검해야 한다.
자동 매핑 개선 이후에도 남은 미매핑 상위 학과는 `패션디자인학과`, `제약공학과`, `식품공학과`, `생명공학과`, `보건행정학과`처럼 학교별 분류 차이가 큰 이름들이다.

---

## 9. 현재 한계

### 전공계열 컬럼 부재

현재 CSV에는 `인문`, `사회`, `공학`, `자연`, `의약`, `예체능` 같은 표준 전공계열 컬럼이 없다. 단과대학명은 학교마다 다르므로 최종 PPT용 시각화에는 부적합할 수 있다.

대응:

- 대학알리미 또는 KEDI 추가 자료에서 학과-계열 매핑 확보
- 학과명 기반 자동 분류는 보조 수단으로만 사용
- 최종 산출물에서는 표준 전공계열 기준 집계를 우선 사용

### 학과명 기반 자동 매핑의 커버리지 한계

현재 자동 매핑 기준으로 KEDI 12,989개 학과 행 중 5,597개에 전공계열이 붙었다. 첫 단계의 4,000개보다 개선됐지만, 아직 7,392개는 미매핑 상태다. 표준 전공계열 결과는 방향성 확인에는 쓸 수 있지만, 아직 전체 분석을 대표한다고 보기 어렵다.

대응:

- 신뢰도 기준과 alias 규칙을 조정해 커버리지와 정확도의 균형을 다시 본다.
- 학과명 정규화 규칙을 더 다듬는다.
- 필요하면 수작업 보정용 매핑 테이블을 별도로 만든다.

### "취업 유예" 동기 직접 관측 불가

KEDI 행정통계는 진학자의 동기를 직접 제공하지 않는다. 따라서 `취업 유예 의심형`은 동기 단정이 아니라 패턴 기반 유형화로 표현해야 한다.

---

## 10. 다음 작업

1. 전공계열 매핑 커버리지를 더 높일 수 있도록 정규화 규칙과 신뢰도 기준을 조정한다.
2. 필요하면 수작업 보정용 매핑 테이블을 추가한다.
3. KGSS 코드북에서 실제 변수명을 확정해 KOSSDA 분석 설계를 Step5로 작성한다.
## Update 2026-05-17

- `prepare_kedi.py`에 `single_major_group` fallback과 `manual` mapping 입력을 추가했다.
- 새 수작업 보정 파일: `data/processed/academyinfo_department_major_mapping_manual.csv`
- 재실행 결과 전공계열 매핑 건수는 `5,597`건에서 `7,133`건으로 증가했다.
- 전체 커버리지는 `43.09%`에서 `54.92%`로 상승했다.
- 현재도 남는 미매핑 학과는 `식품생명공학과`, `식품공학과`, `생명공학과`, `문화콘텐츠학과` 등 기관별 분류 차이가 큰 이름이 중심이다.

## Update 2026-05-17-2

- KEDI 원자료에는 `학교명`이 없고 `단과대학명`, `학과명`만 있으므로, `학교명 + 학과명` exact 대신 `단과대학명 + 학과명` exact를 최우선 매핑으로 적용했다.
- 새 매핑 파일: `data/processed/academyinfo_college_department_major_mapping_reliable.csv`
- `prepare_kedi.py` 매핑 순서는 `manual -> college_department_exact -> exact -> major_group_dominant -> alias`로 조정했다.
- `major_group_dominant`는 `academyinfo_department_major_mapping_all.csv`에서 `mapping_confidence >= 0.8`인 경우에만 `major_group`만 채우도록 제한했다.
- 재실행 결과 전공계열 매핑 건수는 `12,594 / 12,989`로 증가했고, 커버리지는 `96.95%`가 되었다.
- method 분포는 `college_department_exact 8,474`, `exact 4,000`, `manual 114`, `alias 6`, `unmapped 395`이다.
