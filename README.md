# TSW Studio — Starter

개인 TOEIC Speaking & Writing 공부용 로컬 웹사이트. AI 첨삭·Learning Analytics 제외.

## 실행 (Windows / macOS / Linux)
1. Node.js 설치 (22 이상 권장, https://nodejs.org/).
2. ZIP 압축 풀기 → VS Code에서 `tsw-studio` 폴더 열기.
3. 터미널에서 `npm start` 실행. 별도 npm install 불필요.
4. 브라우저에서 http://localhost:5173 열기.
5. 종료는 터미널 Ctrl+C. 다시 시작하면 동일 브라우저/주소의 저장 데이터 유지.

## 현재 구현
- Home: 120분 루틴 및 파트별 이동
- Speaking 1–5 / Writing 1–3: 개념·템플릿, 어휘·구문, 만능문장, 타이머 및 답안 메모
- Flashcards: 전체/오답/랜덤, 이전/다음, 카드 뒤집기, 검색, 추가·수정·삭제, 파트 및 채널 필터
- 랜덤: 같은 세트 내 중복 없음, 미출제 우선, 소진된 범위에서 재출제
- Daily Reading: 날짜/제목/본문/출처/발음 포인트 수동 추가 및 삭제
- Settings: JSON 백업/복원

## 파일 구조
- index.html: 진입점
- src/app.js: 페이지, 카드 및 타이머 UI
- src/data.js: 초기 학습 콘텐츠 및 예시 카드
- src/store.js: localStorage, 랜덤 출제 및 백업 검증
- src/style.css: 반응형 스타일
- src/store.test.js: 데이터 및 랜덤 출제 테스트 (`npm test`)
- server.mjs: Node 내장 HTTP 로컬 서버

## 다음 단계 / 한계
- 초기 예시 카드와 템플릿만 들어 있음. Notion의 전체 표현, Q7/Q11 PDF, 사진 문제 등은 별도 이전해야 함.
- Daily Reading의 샘플은 직접 작성한 가상 안내문. 뉴스 검색·자동 등록은 미구현.
- 학습 기록은 현재 브라우저 localStorage에 저장. 계정 로그인, 기기 간 동기화, 서버 DB는 미구현. 주기적으로 JSON 백업.
- 실전 연습은 간단한 타이머/답안 메모이며 녹음, 채점, 답안 저장 기능은 없음. 답안 메모는 화면 이동 시 사라짐.
- 이 버전은 의존성 없이 사용할 수 있는 JS 모듈 기반 MVP. 규모가 커지면 React/TypeScript 및 Supabase로 확장 가능.
- API 키와 비밀 정보는 소스 코드에 넣지 말 것.

## GitHub Pages 배포
- GitHub에서 빈 공개 저장소 `tsw-studio`를 만들고 이 폴더의 내용을 main 브랜치에 push한다.
- Settings → Pages → Deploy from a branch → main → /(root) → Save.
- `index.html`의 CSS/JS 경로는 프로젝트 하위 경로에서도 작동하도록 상대 경로로 설정했다. `.nojekyll`은 Jekyll 처리를 건너뛴다.
- 현재 DB/Auth는 연결되지 않았고 기존 오답 기능은 임시 프로토타입에 남아 있다. 다음 단계에서 Supabase 연결과 함께 제거한다.
- 공개 저장소에는 개인 자료, 교재 원본, 비밀 키, 개인 백업 파일을 넣지 않는다.
