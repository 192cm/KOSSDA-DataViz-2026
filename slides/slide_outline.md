# KOSSDA DataViz 2026 PPT Outline

## Slide 1
Title: 대학원 진학은 성장의 선택일까, 취업 유예의 선택일까

Key message:
- 같은 진학이라도 전공과 노동시장 조건에 따라 의미가 다르다.

## Slide 2
Title: 왜 이 질문이 중요한가

Key message:
- 청년층에게 진학과 취업은 동시에 고려되는 구조적 선택이다.

## Slide 3
Title: 데이터 해석 프레임

Key message:
- KEDI는 실제 진학·취업 분포를, KGSS는 그 선택을 둘러싼 인식 구조를 보여준다.

Body:
- KEDI: 학과 단위 취업률과 대학원진학률 분포
- KGSS: 노동시장 인식, 교육·공정성 인식, 성공 경로 인식
- 두 데이터를 직접 결합하지 않고 현상과 인식을 나눠 해석한다.

## Slide 4
Title: 학과 단위 분포를 보면 진학은 하나의 경로가 아니다

Key message:
- 같은 계열 내부에서도 취업과 진학의 조합이 크게 다르다.

Visual:
- `outputs/charts/kedi_major_quadrant.svg`

## Slide 5
Title: 계열 분포 해석은 안정적인 매핑 위에 서 있다

Key message:
- 학과-전공계열 매핑 커버리지가 높아 계열 비교 해석이 가능하다.

Visual:
- `outputs/charts/kedi_major_mapping_methods.svg`
- support: `outputs/tables/kedi_major_quadrant_summary.csv`

## Slide 6
Title: 사람들이 체감하는 노동시장 안정성

Key message:
- 좋은 일자리 기준을 직접 묻는 문항보다, 현재 일자리의 안정성 인식이 장기 시계열로 더 안정적이다.

Body:
- `WGSTAB` 기준으로 취업자 대상 일자리 안정성 인식을 본다.
- 2003, 2004, 2006-2014, 2016, 2018, 2021, 2023 시점을 비교한다.
- 발표 메시지는 “좋은 일자리 기준 일반”보다 “노동시장 안정성 인식”에 맞춘다.

Visual:
- `outputs/charts/kgss_job_preference_trends.svg`

## Slide 7
Title: 교육·공정성 인식과 성공 경로 인식

Key message:
- 사람들은 성공을 노력 하나로 보지 않으며, 보조 차트는 교육 단독 지표가 아니라 공정성 인식의 배경 축이다.

Body:
- 메인: 성공 경로 인식 비교(`노력`, `능력`, `정치적 연줄`)
- 보조: 교육기회, 사회 공정성, 재분배 태도 비교(`EQEDUC`, `FAIR`, `GOVEQINC`)
- `GOODSCHL`, `UNIVEQUL` 2시점 문항은 메인 차트에서 제외했다.

Visual:
- `outputs/charts/kgss_success_path_trends.svg`
- support: `outputs/charts/kgss_education_fairness_trends.svg`

## Slide 8
Title: 통합 해석

Key message:
- KEDI는 결과 분포를, KGSS는 그 결과가 놓인 배경 인식을 보여주며, 같은 진학도 전공별로 다른 의미를 가진다.

## Slide 9
Title: 한계와 방어 논리

Key message:
- 이 분석은 개인 수준 인과를 입증하지 않으며, 구조와 인식을 함께 읽는 해석이다.

Body:
- KEDI와 KGSS는 다른 수준의 데이터다.
- KGSS는 직접 동기가 아니라 구조적 배경 지표로 사용한다.
- KGSS의 일부 문항은 모든 연도에 반복되지 않는다.
- 성공 경로 문항은 2009·2014·2021·2023 파동 비교로 해석해야 한다.

## Slide 10
Title: 결론

Key message:
- 공학·자연과학에서는 진학이 전문성 투자에 가깝고, 인문사회·예체능에서는 더 분산된 대응 경로로 나타난다.
