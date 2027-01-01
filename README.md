<img width="100%" src="https://raw.githubusercontent.com/ddhhd00/ddhhd00/main/portfolio.svg" alt="Hyuna Song · Applications / Systems / Security">

<p align="center"><b>대학 정보시스템 개발 · 운영 · 정보보호</b><br>
학사 평가자료 처리를 자동화하고, 대학의 LMS 백업 장애 조치 결과를 확인하고 공기업의 보안 점검 이력을 관리했습니다.</p>

<p align="center"><a href="https://github.com/ddhhd00/Creative-N-Tree-office-automation/blob/main/auto.py">학사 자동화 코드</a>　·　<a href="https://github.com/ddhhd00/ddhhd00/blob/main/review.py">보안 점검 코드</a>　·　<a href="https://github.com/ddhhd00/ddhhd00/blob/main/CASE-STUDIES.md">실무 사례집</a></p>

## 대표 프로젝트

### 01　학사 평가자료 통합과 결과표 생성
`Python` `pandas` `Excel`　 창의 NTree 대표 조교 · 개인 개발

평가자료와 제출자료가 여러 파일에 나뉘어 있어 결과를 산출할 때마다 대조가 필요했습니다. 자료 통합과 입력 오류 확인을 한 흐름으로 묶고, 최종 집계표를 **result.xlsx**로 출력하도록 구현했습니다.

[처리 코드 ↗](https://github.com/ddhhd00/Creative-N-Tree-office-automation/blob/main/auto.py)　 [프로젝트 설명 ↗](https://github.com/ddhhd00/Creative-N-Tree-office-automation)

### 02　분기별 보안 점검과 접근권한 검토
`Python` `SQL` `SQLite`　 한국남부발전 정보보안실 · 실무 기반 공개용 예제

인턴으로 근무하며 CISA ICS 권고문의 영향 제품과 버전, CVE·CVSS, 권고 조치를 정리했습니다. 분기별로 신규·잔존 항목을 구분하고 개인정보처리시스템 접근권한 점검을 지원했습니다.

**공개용 데모**에서는 가상 데이터로 두 가지 판단 과정을 재현했습니다.

| 점검 기준 | 예제 실행 결과 |
| --- | --- |
| 자산과 점검 항목을 한 쌍으로 비교 | 신규 1건 · 잔존 1건 · 재확인 1건 |
| 계정·서비스·역할별 승인 기간 대조 | 4건 중 미승인·만료·승인 시작 전 각 1건 검토 |

이전 분기에만 있던 항목은 점검 누락일 수도 있어 **재확인**으로 남깁니다. 권한 점검 결과도 담당자가 검토할 목록으로만 출력합니다.

[Python과 SQL 코드 ↗](https://github.com/ddhhd00/ddhhd00/blob/main/review.py)　 다운로드 후 `python3 review.py` 실행 · 외부 패키지 불필요

### 03　대학 LMS 백업 서버 장애 조치 확인
`ITSM` `SLA` `Backup`　 국립부경대학교 AI정보혁신본부

통합유지관리 정기점검 보고서와 SLA 이행자료를 검토했습니다. LMS 백업 서버에서 디스크 장애가 발생했을 때는 **장애 기록과 디스크 교체 내역을 대조**해 조치 결과를 확인했습니다.

[장애 대응과 유지관리 사례 ↗](https://github.com/ddhhd00/ddhhd00/blob/main/CASE-STUDIES.md)

## 실무 경험

**국립부경대학교**　AI정보혁신본부 · 계약직　`2026.07 – 2026.10`  
서버·네트워크·보안 장비 현황 관리, 학내 홈페이지 모니터링, 공용 소프트웨어 배포·복구 지원

**한국남부발전**　정보보안실 · 우수인턴　`2025.12 – 2026.06`  
개인정보파일 정합성 점검, 주민등록번호 감축 TF 지원, WSL2·Docker Compose 배포 환경과 서비스 의존관계 검증

**도시재생 청년인턴십**　웹 화면 구현　`2025.06 – 2025.11`  
거점시설 홈페이지 기능 설계와 화면 구현, 신청자료 관리 방식 개선, 사용자 매뉴얼 작성

## 데이터 분석과 연구

- [학교 안전사고 분석](https://github.com/ddhhd00/School)　시설·사고 유형별 예방 방안 제안 · **경진대회 장려상**
- [위암 발생 예측](https://github.com/ddhhd00/RA_----medical)　DNN과 Random Forest 성능 평가 및 SHAP 변수 영향 분석
- [이미지 캡셔닝](https://github.com/ddhhd00/RA-___-Image_captioning)　CNN과 Transformer 기반 이미지 설명 생성 실험

<details>
<summary><b>기술 · 자격 · 학력 · 활동</b></summary>

- **응용 개발**　Python · JavaScript · HTML/CSS · Java 기초
- **데이터와 운영**　SQL · pandas · scikit-learn · Linux · Docker · WSL
- **정보보호**　CVE/CVSS · 접근권한 점검 · MISP/OpenCTI 학습 · CODEGATE CTF 팀 참가
- **자격**　정보처리기사 · 컴퓨터시스템기사 · SQLD · ADsP · 리눅스마스터 2급
- **학력과 어학**　가천대학교 컴퓨터공학과 졸업 (2025.08) · OPIc IH
- **수상**　한국남부발전 우수인턴 · 학교 안전사고 데이터 분석 활용 경진대회 장려상 · 도시재생 지역혁신 아이디어 최우수상(연합뉴스사장상)

</details>

<sub>보안 예제는 포트폴리오를 위해 새로 작성했습니다. 기관 내부 코드, 운영 데이터 및 개인정보는 포함하지 않았습니다.</sub>
