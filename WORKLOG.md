# Worklog

## Project

KOSSDA 대학생 데이터 시각화 공모전 2026 준비 프로젝트.

목표는 한국 사회의 중요한 변화를 데이터 기반 질문으로 포착하고, KOSSDA 데이터 1건 이상과 외부 2차 데이터를 결합해 PPT 10장 이내의 설득력 있는 데이터 시각화 결과물을 만드는 것이다.

## Current Status

현재까지 완료된 작업:

- `Step1_KOSSDA_핵심분석_및_타겟팅.md` 작성 완료
  - 공모전 요강, 심사 기준, 데이터 조건, 차별화 전략 정리
  - 핵심 전략: KOSSDA/SRC 조사 데이터를 중심축으로 두고 외부 데이터는 보강 근거로 활용
  - AI 활용은 출품작의 전면 키워드가 아니라 데이터 탐색, 변수 매칭, 해석 검증, 시각화 QA용 내부 생산성 도구로 사용
- `Step2_주제선정.md` 작성 완료
  - 최종 주제 선정 완료
  - 최종 질문: "대학원 진학은 성장의 선택인가, 취업 유예의 선택인가?"
  - 대학원 진학률 증가를 고학력화, 전문성 투자, 취업 유예, 학력 인플레이션의 관점에서 분석하는 방향으로 확정
- `Step3_데이터수집_및_분석설계.md` 작성 완료
  - 실제 데이터 수집 경로와 공식 출처 정리
  - KEDI 학과별 졸업 후 상황 CSV를 주 데이터로 확정
  - KGSS 2003-2025 누적자료를 KOSSDA 연결 데이터로 배치
  - 취업률, 전체진학률, 대학원진학률 계산식과 4분면 유형 분류 기준 정리
  - PPT 10장 상세 스토리보드 초안 작성
- 분석용 기본 폴더 구조 생성 완료
  - `data/raw`, `data/processed`, `notebooks`, `scripts`, `outputs/charts`, `outputs/tables`, `slides`
  - 각 빈 폴더는 Git 추적을 위해 `.gitkeep` 포함
- `Step4_KEDI_원자료처리_및_1차분석.md` 작성 완료
  - conda 환경 `kossda-dataviz` 생성
  - `requirements.txt` 작성 및 패키지 설치
  - KEDI 학과별 졸업 후 상황 CSV 원자료 확보
  - 최신 2026-01-21 등록본 다운로드, 원자료 조사기준일은 2024-12-31
  - 실제 컬럼명 검증
  - `scripts/prepare_kedi.py`를 pandas/matplotlib/seaborn 기반으로 리팩터링 및 실행
  - 학과별 지표 CSV, 단과대학명 기준 4분면 요약표, SVG 차트 초안 생성
  - 대학알리미 학과 리스트 XLSX 확보
  - `scripts/build_major_mapping.py`로 학과명 기준 전공계열 매핑 후보 사전 생성
  - `prepare_kedi.py`에 전공계열 매핑 옵션 추가
  - 전공계열 기준 4분면 요약표와 SVG 차트 초안 생성
  - 학과명 별칭 기반 fallback 매핑 추가로 커버리지 개선

## Final Topic

**대학원 진학은 성장의 선택인가, 취업 유예의 선택인가?**

핵심 분석 질문:

- 대학원 진학률 증가는 전문성 강화를 위한 합리적 투자일까?
- 아니면 청년 취업난과 노동시장 진입 지연 속에서 나타나는 취업 유예 전략일까?
- 전공계열, 취업률, 학력 프리미엄, 청년고용 지표, 사회 인식 데이터에 따라 대학원 진학의 의미가 어떻게 달라질까?

이 주제는 대학원 진학을 긍정 또는 부정으로 단정하지 않는다. 전공과 노동시장 조건에 따라 "전문성 투자형"과 "취업 유예 의심형"을 구분하는 것이 핵심이다.

## Key Files

- `Step1_KOSSDA_핵심분석_및_타겟팅.md`
  - 공모전 분석, 심사위원 관점, 전략 문서
- `Step2_주제선정.md`
  - 최종 주제, 가설, 데이터 설계, 분석 프레임, 시각화 아이디어
- `Step3_데이터수집_및_분석설계.md`
  - 데이터 출처, 변수 후보, 계산식, 분석 파이프라인, PPT 스토리보드
- `Step4_KEDI_원자료처리_및_1차분석.md`
  - KEDI 원자료 확보, 실제 컬럼 검증, 처리 스크립트, 1차 산출물 요약
- `scripts/prepare_kedi.py`
  - pandas 기반 KEDI 원자료 처리 스크립트
  - 취업률, 전체진학률, 대학원진학률 계산
  - 단과대학명 기준 4분면 요약표와 SVG 차트 생성
  - 선택적 전공계열 매핑 병합 지원
- `scripts/build_major_mapping.py`
  - 대학알리미 XLSX에서 학과명 기준 전공계열 매핑 후보 사전 생성
  - alias 기반 fallback 매핑 사전 생성
- `requirements.txt`
  - conda 환경 `kossda-dataviz`에 설치한 분석 패키지 목록
- `data/raw/kedi_department_outcomes_2022-12-31.csv`
  - 이전 검증용 KEDI 학과별 졸업 후 상황 원자료, CP949 인코딩
- `data/raw/kedi_department_outcomes_2026-01-21.csv`
  - 최신 KEDI 학과별 졸업 후 상황 원자료, CP949 인코딩
  - 등록일 2026-01-21, 조사기준일 2024-12-31, 12,989행
- `data/processed/kedi_department_metrics.csv`
  - 최신본 기준 학과별 계산 지표, 12,989행
- `data/raw/academyinfo_department_list_2024-10-07.xlsx`
  - 대학알리미 학교별 학부/과(전공) 리스트 원자료
- `data/processed/academyinfo_department_major_mapping_all.csv`
  - 학과명 기준 전공계열 매핑 후보 전체 사전, 20,257행
- `data/processed/academyinfo_department_major_mapping_reliable.csv`
  - 신뢰도 기준 적용 전공계열 매핑 사전, 1,979행
- `data/processed/academyinfo_department_major_mapping_alias.csv`
  - alias 기반 fallback 매핑 사전, 1,654행
- `outputs/tables/kedi_college_quadrant_summary.csv`
  - 최신본 기준 단과대학명 4분면 요약표, 381행
- `outputs/charts/kedi_college_quadrant.svg`
  - 최신본 기준 단과대학명 4분면 차트 초안
- `outputs/tables/kedi_major_quadrant_summary.csv`
  - 전공계열 기준 4분면 요약표, 5행
- `outputs/charts/kedi_major_quadrant.svg`
  - 전공계열 기준 4분면 차트 초안
- `.claude/settings.local.json`
  - Claude 로컬 권한 설정 파일

참고: IDE에는 `Step2_개인주제_대학원진학률_분석.md`, `Step2_주제선정_후보리스트.md`가 열려 있는 것으로 보이지만, 현재 작업 디렉터리에는 해당 파일들이 없고 `Step2_주제선정.md`만 존재한다.

## Important Decisions

- 최종 주제는 대학원 진학률 분석으로 확정한다.
- 자극적인 표현인 "도피", "대학원 도피", "스펙 쌓기용 대학원"은 피한다.
- 최종 산출물에서는 "취업 유예", "노동시장 진입 지연", "전략적 진학", "구조적 압박" 같은 균형 잡힌 표현을 사용한다.
- KEDI/교육부 행정통계는 진학률과 취업률이라는 현상 측정에 사용한다.
- KOSSDA/KGSS 데이터는 사회 인식, 교육 기대, 직업 안정성 선호, 계층 이동 가능성 인식 등 배경 설명에 사용한다.
- PPT에서는 KOSSDA 분석 장을 최소 2장 이상 확보해 KOSSDA 중심성이 약해 보이지 않도록 한다.
- 핵심 시각화는 전공계열별 취업률-진학률 4분면이다.

## Candidate Data

중심 데이터:

- 교육부·한국교육개발원 고등교육기관 졸업자 취업통계조사 보도자료
- 한국교육개발원 고등교육기관 졸업자 학과별 졸업 후 상황 공공데이터
  - 공공데이터포털: https://www.data.go.kr/data/15042211/fileData.do
  - 주 분석용 CSV
  - 핵심 컬럼: 졸업자, 취업자 구성 항목, 진학자, 국내/국외 대학원 진학자, 입대자, 취업불가능자, 외국인유학생, 제외인정자

KOSSDA 연결 데이터:

- 한국종합사회조사(KGSS) 누적자료
  - KOSSDA 2003-2025 누적자료: https://kossda.snu.ac.kr/handle/20.500.12236/32054
- KGSS 노동지향, 일자리 선택, 불평등, 공정성, 교육 기회, 계층 이동 관련 변수

외부 보강 데이터:

- KOSIS 청년실업률
- KOSIS 청년 고용률
- 임금근로자 학력별 임금
- 산업별 석·박사 인력 수요
- 대학알리미 전공별 졸업 후 진로 현황
- 고용노동부 직종별 구인·구직 데이터

## Analysis Frame

1. 전공계열별 진학률-취업률 4분면
   - 취업률 높음 + 진학률 높음: 전문성 투자형
   - 취업률 높음 + 진학률 낮음: 즉시 취업형
   - 취업률 낮음 + 진학률 높음: 취업 유예 의심형
   - 취업률 낮음 + 진학률 낮음: 취약 진로형
   - 현재 1차 구현은 단과대학명 기준과 학과명 기반 전공계열 매핑 기준을 모두 생성한다.
   - 전공계열 매핑은 5,597 / 12,989행까지 올라왔지만 아직 커버리지가 낮다.
   - exact 매핑 4,000행, alias fallback 매핑 1,597행

2. 진학률 증가와 청년고용 지표의 동조성
   - 연도별 대학원 진학률, 청년실업률, 청년고용률 비교
   - 인과관계로 단정하지 않고 동조 패턴으로 해석

3. 학력 프리미엄과 진학 선택의 관계
   - 학사, 석사, 박사 간 취업률 또는 임금 격차 비교
   - 학력 프리미엄이 큰 분야에서는 전문성 투자 가설 강화
   - 프리미엄이 약한데 진학률이 높으면 취업 유예 또는 학력 인플레이션 가능성 검토

4. KOSSDA 인식 데이터와 연결
   - 교육이 성공에 중요하다는 인식
   - 직업 안정성 선호
   - 계층 상승 가능성 인식
   - 공정성 및 교육 기회 인식

## PPT Draft Structure

현재 구상:

1. 질문 제시: "대학원 진학은 성장의 선택인가, 취업 유예의 선택인가?"
2. 전체 추세: 고등교육기관 졸업자의 취업률과 진학률 변화
3. 데이터와 분석 설계: KEDI + KOSSDA + KOSIS 연결
4. 계열별 4분면: 취업률 x 진학률
5. 전공별 진학률 상승 heatmap
6. 학력 프리미엄 비교
7. KOSSDA 인식 데이터: 교육, 직업 안정성, 계층 이동 인식
8. 유형별 해석: 전문성 투자형, 즉시 취업형, 취업 유예 의심형, 취약 진로형
9. 한계와 반론 대응
10. 결론 및 정책/사회적 시사점

## Next Steps

1. 남은 상위 미매핑 학과에 대해 수작업 보정용 매핑 테이블을 추가할지 결정한다.
2. KOSSDA/KGSS 2003-2025 코드북에서 교육, 직업 안정성, 계층 이동, 공정성 관련 실제 변수명을 확정한다.
3. `slides`에 PPT 10장 상세 원고 또는 목차 파일을 만든다.

## Commands And Repo Notes

최근 확인한 상태:

- `git status --short` 기준으로 아직 추적되지 않은 파일들이 있다.
- `.claude/`, `WORKLOG.md`, Step 문서들, 분석용 폴더, KEDI 원자료/처리 산출물들이 untracked 상태로 보인다.
- `git status` 실행 시 `C:\Users\kyle0/.config/git/ignore` 접근 권한 경고가 표시된다. 작업에는 큰 문제는 없지만, 전역 git ignore 파일 권한 문제일 수 있다.

다음 AI 에이전트에게:

- 작업 전 `git status --short`를 먼저 확인한다.
- 기존 문서를 함부로 삭제하거나 되돌리지 않는다.
- 새 분석 문서는 기존 Step 번호 체계를 이어서 만든다.
- 파일명은 한글을 유지해도 되지만, 코드/데이터 폴더는 ASCII 이름을 권장한다.

## Suggested Folder Structure

아래 구조를 생성했다.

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

## Recommended Prompt For Another AI

```text
WORKLOG.md를 먼저 읽고 현재 프로젝트 맥락을 이어서 작업해줘.
기존 변경사항은 되돌리지 말고, 먼저 git status를 확인해줘.
현재 목표는 KOSSDA 대학생 데이터 시각화 공모전 2026의 대학원 진학률 주제를 바탕으로 데이터 수집 경로, 변수 후보, 분석 설계, PPT 10장 구성을 구체화하는 거야.
지금은 Step4까지 작성되어 있고 KEDI 2026-01-21 등록본(조사기준일 2024-12-31) 기준 1차 처리 산출물이 생성되어 있어.
conda 환경은 `kossda-dataviz`이고, `requirements.txt` 패키지는 설치 완료됐어.
전공계열 매핑 자료 확보와 `prepare_kedi.py` 매핑 옵션 추가는 끝났다.
자동 매핑 기준 커버리지는 43.09%까지 올랐다.
다음 작업은 남은 미매핑 상위 학과 수작업 보정 여부 결정, KGSS 코드북 변수 확정, PPT 원고 초안 작성이야.
```
## Update 2026-05-17

- `scripts/prepare_kedi.py`에 2단계 매핑 fallback을 추가했다.
- KEDI 원자료에 `학교명`이 없어 `학교명 + 학과명` exact는 불가능하므로 `단과대학명 + 학과명` exact를 최우선 매핑으로 사용한다.
- `academyinfo_college_department_major_mapping_reliable.csv`를 추가해 `단과대학명 + 학과명` exact 매핑을 분리했다.
- `academyinfo_department_major_mapping_all.csv`에서는 `mapping_confidence >= 0.8`인 학과명에 한해 대계열 fallback만 허용한다.
- `data/processed/academyinfo_department_major_mapping_manual.csv`를 추가해 명확한 학과명만 수작업 보정한다.
- KEDI 재처리 결과 전공계열 매핑 커버리지는 `12,594 / 12,989 (96.95%)`까지 상승했다.
- 현재 method 분포는 `college_department_exact 8,474`, `exact 4,000`, `manual 114`, `alias 6`, `unmapped 395`이다.
- `major_group_dominant` 단계는 이번 데이터에서는 추가 매핑을 만들지 못했다. 남은 395건은 `식품공학과`, `생명공학과`, `자유전공학부`, `심리치료학과`처럼 끝까지 애매한 조합이다.
- 다음 우선 작업은 KGSS 코드북 변수 확정과 `Step5` 문서 초안 작성이다.
