# 인공지능개론 학습 포트폴리오

2026년 2학기 **인공지능개론** 수업에서 1주차부터 13주차까지 수행한 과제와 최종 프로젝트를 한곳에 모은 학습 포트폴리오 웹사이트입니다.

- 이름: 송예진 (안양대학교 소프트웨어학과 3학년, 2024E7447)
- 최종 프로젝트: 이 포트폴리오 사이트 제작 (15주차)

## 사이트 구성

| 섹션 | 내용 |
|---|---|
| 메인 화면 | 2026 · 인공지능개론 포트폴리오 · 소프트웨어학과 2024E7447 송예진. 마우스를 따라 움직이는 라임색 빛 효과 |
| About This Portfolio | 프로필 카드와 포트폴리오 소개. 결과물 수, 다룬 알고리즘 수, 배포한 웹사이트 목록 |
| Learning Journey | 배운 개념 12가지와 각 개념을 적용한 과제 연결 |
| Weekly Archive | 1~13주차 과제 목록과 결과물 카드 22개. 주차별로 걸러 보기 가능 |
| Final Project | 포트폴리오 제작 과정과 Prompt Log |
| Reflection | 할 수 있게 된 것 · 기억에 남는 과제 · AI를 쓰며 바뀐 생각 |
| Contact | 이메일, GitHub |

결과물 카드를 누르면 과제 사진, 결과 웹사이트·GitHub 링크, 제출한 파일(보기·다운로드)을 볼 수 있습니다.

## 주차별 과제

| 주차 | 과제 |
|---|---|
| 1 | 4차 산업혁명 기술과 인공지능 핵심 기술 (조별 발표) |
| 2 | 생성형 AI 탐구 과제 1 · AI 활용 팁 (조별 발표) |
| 3 | PBL 조별 과제: BFS vs A* · 8-puzzle 탐색 |
| 4 | 적대적 탐색 학습 보고서 · 딥페이크 범죄 현황 & 생성형 AI 신뢰성 검증 |
| 5 | 전문가 시스템 이해 & 의료 진단 챗봇 확장 · 디지털 정보 신뢰성 판단 시스템 |
| 6 | NumPy · Pandas · 선형대수 예제 · 넘파이 처리 속도 비교 & 영상 RGB 변환 · 나만의 GPT 만들기 |
| 7·8 | 과제 없음 |
| 9 | 날씨와 따릉이 데이터 분석 · 얼굴 인식 기술 조사 & 선형 회귀 예제 |
| 10 | 대학생 우울증 예측 분석 (로지스틱 회귀) |
| 11 | KNN 예제 구현 · 유방암 진단 보조 시스템 |
| 12 | 결정 트리 · 랜덤 포레스트 · SVM 예제 · AI FESTA 2026 보고서 · 풀어읽기 (바이브코딩) |
| 13 | SVM · 나이브 베이즈 예제 · 이커머스 고객 세분화 |

## 배포한 결과 웹사이트

- [날씨와 따릉이 데이터 분석](https://ddareungi-liard.vercel.app/) (9주차)
- [유방암 진단 보조 시스템](https://breastcancerreport.vercel.app/) (11주차)
- [풀어읽기](https://easy-read-korea.vercel.app/) (12주차)
- [이커머스 고객 세분화](https://customersegmentationreport.vercel.app/) (13주차)

## 폴더 구조

```
.
├── index.html   # 사이트 전체 (HTML · CSS · JavaScript, 과제 데이터 포함)
├── img/         # 썸네일과 과제 상세 사진
└── files/       # 제출한 과제 파일 (PDF, Word, 한글, PPT, 코드, 영상)
```

## 사용 기술

- HTML, CSS, JavaScript (프레임워크 없이 한 파일로 작성)
- Google Fonts: Cinzel Decorative, Cormorant Garamond, Gowun Batang, Noto Sans KR
- 배포: GitHub + Vercel
- 제작 도구: Claude

## 과제 추가·수정하기

과제 내용은 `index.html` 안의 `const A=[...]` 배열에 있습니다. 항목마다 주차(`week`), 제목, 요약, 방법, 결과, 배운 점, 링크를 적으면 카드와 상세 화면이 자동으로 만들어집니다.

- 사진: `img/` 폴더에 넣고 `const IM`과 `const G`에 등록
- 제출 파일: `files/` 폴더에 넣고 `const FL`에 등록
- 주차별 과제 목록: `const T`
