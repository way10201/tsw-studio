# TSW Studio v0.3
기존 Pages Ready 프로젝트의 업데이트. HTML/CSS/JS + GitHub Pages, 별도 의존성 없음. Supabase는 추후 연동.

## 기존 프로젝트에 적용
1. 기존 사이트의 Settings에서 JSON 백업 (카드, 수동 지문, 출제 이력). 기존 프로젝트 폴더를 삭제하거나 `.git`을 덮어쓰지 마세요.
2. ZIP 안 `tsw-studio` 폴더 **안의 파일/폴더**를 기존 프로젝트 폴더에 복사하여 같은 이름의 파일 덮어쓰기. `data/`와 `scripts/`도 복사. 로컬에서 `npm.cmd start` (또는 `npm start`) → http://localhost:5173.
3. `npm.cmd test` → `git status` → `git add .` → `git commit -m "Add daily checklist and shared question banks"` → `git push`.
4. 같은 사이트 주소/브라우저에서는 기존 `tsw-studio-v1` 저장 키를 유지합니다. 오답 학습 UI 제거, 기존 어휘와 읽기 데이터 보존. 답안은 로컬에 저장됩니다. 로컬호스트와 배포 주소 사이의 데이터는 공유되지 않습니다.

## v0.3 기능
- Home: Speaking / Writing 두 개의 간단한 일일 체크리스트. 한국 날짜마다 새 목록을 표시. 완료 여부는 직접 체크하며 현재 브라우저에 저장. 통계 기능 없음.
- Speaking: 각 파트는 개념 / 실전 연습 두 탭. S1에 Daily Reading 통합 (시험형 지문 24개, 별도 뉴스 자료 2개, 45/45 타이머). S2는 공유 사진 문제은행, 45/30 타이머. S3·S5는 외부 문제와 타이머 이용. S4는 6유형 12세트(36문항), 질문 확인·3초 준비·답변 15/15/30초, 브라우저 음성 듣기(선택), 예시 답변 토글. Q10은 두 번 듣고 시작 버튼을 누름. 실제 시험 UI·음성 안내와 동일한 것은 아님.
- Writing: S2와 W1 공유 사진 15개. 오늘의 사진 5개 중 첫 2개를 S2에서 사용. W1 5문항 전체 8분, 사진 전환 중 타이머 유지, 다음 5문항 세트에서 초기화. W2 자체 제작 이메일 24개·각 10분. W3 자체 제작 에세이 20개·각 30분. 답안 자동 로컬 저장, 단어 수, 복사/지우기.
- 일일 권장량: S1 2지문, S2 사진 2개, S3 외부 1세트, S4 1세트, S5 외부 1문항, Flashcards 20개, W1 사진 5개, W2 이메일 2개, W3 에세이 1개. 추가 연습 가능. 문제은행은 유한하며 날짜에 따라 순환. 기본량은 `src/practice-data.js`의 `dailyGoals`와 화면 라벨을 함께 수정.
- Flashcards: 기존 카드 61개와 저장 키 유지. 어휘/만능문장, 파트 필터, 전체/랜덤, 카드 추가/수정/삭제. 오답 UI 없음. 1,000개 구축 및 Supabase 연동은 이후 단계.
- 개념: 첨부한 토익 SW.docx의 8개 파트를 교재형으로 재구성(`src/concepts.js`). 문법 수정 및 설명·예문 보충. 원본 문서 자체는 ZIP에 포함하지 않음. 기존 데이터 파일은 보존.
- 별도 Daily Reading 메뉴 삭제; 이전 #reading 주소는 #s1/practice로 이동.

## 뉴스 갱신 (선택)
`python scripts/update_news.py` 또는 Windows `py scripts/update_news.py` → `data/news.json`에 NASA 보도자료 RSS의 짧은 완결 문장 후보 수집. 외부 RSS 접근이 실패하면 기존 파일을 유지. 공식 보도자료가 아닌 제3자 자료는 게시하지 않도록 수집 결과 검토 후 commit/push. 초기에는 실제 공식 정보에 기반한 자체 작성 지문 2개 포함. 실시간 수집 또는 매일 자동 배포는 현재 활성화되어 있지 않으며, 추후 GitHub Actions로 별도 설정 가능. VOA Learning English 등은 사이트에 링크로 제공. VOA 자체 제작 콘텐츠는 공공영역이나 제3자 콘텐츠 제외. 뉴스 요약은 시험형 광고/안내문과 별도 분류.

## 출처 / 라이선스
- 시험 형식: https://www.ets.org/toeic/about/speaking-writing.html ; https://www.iibc-global.org/english/toeic/test/sw/about/format.html
- 기출은 https://www.toeicswt.co.kr/content/common/realQuestion.php ; 공식 샘플 https://www.ets.org/toeic/test-takers/prepare.html 링크만 제공. ETS의 시험 자료는 저작권 보호 대상 (https://www.ets.org/legal/permissions.html).
- 공유 사진: Wikimedia Commons의 CC0 / Public domain 및 CC BY-SA 4.0 사진을 외부 URL로 표시하고 파일명·저자·원본·라이선스 링크 표기. 사진 자체는 ZIP에 포함하지 않음. 문제의 단어와 나머지 라이팅 문항은 자체 작성, 실제 기출 아님.
- Reading: Smithsonian 방문 안내 및 NASA 공식 정보 기반 각색과 가상 시험형 지문을 구분. 출처는 화면 내 표시.

## 검증
`npm test`: 7개 통과. Chromium에서 파일 내용을 인라인으로 합친 테스트 환경(저장소와 뉴스 fetch 모의)으로 화면·체크리스트·8개 개념·지문 전환·공유 사진 URL·W1 타이머·S4 단계·답안 복원·카드 뒤집기 확인. 실제 사이트 주소 접속, localStorage 영구 저장, 외부 사진/RSS 및 TTS 오디오 재생은 미검증.
