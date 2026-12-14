# TSW Studio v0.5
개인용 TOEIC Speaking & Writing 학습 사이트. HTML/CSS/JS + GitHub Pages + GitHub Actions. Supabase, AI API, 학습 통계, 오답 관리 없음. 모든 문제는 자체 제작 실전형 문제 또는 공개 라이선스 사진/출처가 표시된 뉴스 연습 자료입니다. 공식 기출문제 링크에 의존하지 않습니다.

## 기존 v0.4 업데이트 (패치 ZIP)
1. 배포 사이트 Settings에서 JSON 백업을 내려받으세요. 백업 파일에는 개인 답안 등이 있으므로 공개 저장소에 올리지 마세요.
2. 기존 `tsw-studio` 폴더에서 `git status`로 미커밋 변경 여부를 확인하고, 깨끗한 상태에서 `git pull --ff-only`를 실행하세요. 충돌이 있으면 강제 초기화하지 말고 먼저 로컬 작업을 보존하세요.
3. ZIP 안 `tsw-studio/`의 파일·폴더를 기존 프로젝트에 덮어쓰기 복사하세요. `.github/workflows/pages.yml`도 반드시 포함합니다. `.git` 및 기존 `data/photos.json`, `data/news.json`, `data/photo-blocklist.json`, `data/photo-seeds.json`은 그대로 두세요. 이 패치에는 기존 수집 데이터를 덮어쓰는 파일이 없습니다.
4. `npm test`와 `npm start` (PowerShell 실행 정책 오류 시 `npm.cmd test`, `npm.cmd start`)로 확인하고 http://localhost:5173 에서 화면을 확인하세요.
5. `git status` → `git add .` → `git commit -m "Finalize TSW Studio v0.5"` → `git push`. GitHub Pages의 Source는 기존처럼 GitHub Actions를 유지하세요.
6. Push 시 사이트만 배포합니다. 사진/뉴스 수집은 매일 한국시간 07:17경 자동 실행되거나 Actions → Refresh study bank and deploy Pages → Run workflow로 직접 실행할 때만 수행합니다. 429가 나면 반복 실행하지 마세요. 예약 시작 시간은 지연될 수 있습니다.
7. 배포 사이트 Settings → 문제은행 관리에서 실제 사진 및 뉴스 수량, 최근 수집 시각(UTC), 신규 수량, 오류 원인을 확인하세요. 화면에서 제외한 사진이나 수정한 제시어는 개인 브라우저에만 반영됩니다.
8. 이후 코드 수정 전 `git pull --ff-only`로 자동 커밋된 자료를 받아오세요.

## 문제은행 / 일일 기본량
| 파트 | 기본 자료 | 일일 기본량 |
| --- | --- | --- |
| S1 | 시험형 낭독 100개 (12개 지문을 새 개별 작성 지문으로 교체), 뉴스 별도 최대 100개 | 2개 |
| S2 | W1과 공유 사진 최대 100장 목표 (15장 기본 + 자동 수집 후보 최대 85장) | 2장 |
| S3 | 자체 제작 30세트, 세트당 3문항 | 1세트 |
| S4 | 60세트, 세트당 3문항 | 1세트 |
| S5 | 자체 제작 60개 | 1개 |
| W1 | S2와 공유 사진 | 5장 |
| W2 | 자체 제작 이메일 60개 | 2개 |
| W3 | 자체 제작 에세이 60개 | 1개 |

정적 문제은행은 기존 문제 ID와 날짜별 순환 및 추가 문제 기능을 유지합니다. 사진 수량/순서 변경이나 개인 제외에 따라 날짜 간 문제 중복이 생길 수 있습니다. S3의 각 질문은 듣기/읽기 후 버튼을 눌러 준비 3초 → 답변 15/15/30초를 진행합니다. S5는 준비 45초 → 답변 60초입니다. S4의 Q10 질문 듣기는 두 번 재생합니다. 음성은 브라우저의 기본 음성 합성을 사용합니다. 기존 개념 설명, Home, Flashcards, Writing 답안 저장 기능은 유지합니다.

## 자동 수집 개선
- Wikimedia Commons: 사무실(15), 쇼핑(15), 식당(15), 교통(10), 작업 현장(10), 야외(15), 교육(10), 정원·가정(10)의 비율을 목표로 검색 그룹을 설정합니다. 기존 사진은 가능한 한 보존하며 새 후보의 카테고리 부족분을 우선합니다. 실제 비율은 API 결과에 따라 달라집니다. 제목/설명에 동작·장소/사물 단서가 있고, JPEG·크기·비율·출처·라이선스 조건을 충족하는 사진만 수집합니다. 인물 없는 풍경, 초상, 일러스트 등은 메타데이터로 제외를 시도하지만 시각적 검수는 하지 않으므로 사용자가 사진/제시어를 확인해야 합니다.
- 1회 실행당 신규 최대 12장, 그룹별 최대 3장, 그룹당 1회 검색(최대 8회 검색 + 제한된 재시도). 검색 사이 8초 대기. 명시적 User-Agent 및 연락 가능한 저장소 URL, maxlag, Retry-After 처리. 429/503으로 긴 대기 시간이 안내되면 실행을 중단하고 다음 실행에서도 안내 시각 전까지 요청하지 않습니다. 기존 사진을 유지하며, 목표를 채운 후 일요일에 최대 5장씩 교체합니다. 100장을 채우는 시점은 보장되지 않습니다.
- 뉴스: VOA Learning English의 All About America, Arts & Culture, Education Tips 공식 RSS 링크 및 NASA 보도자료 RSS를 시도합니다. VOA는 제공 피드에서 VOA 제작자 표기가 명시되고 제3자 자료 표지가 없는 경우만 선별합니다. 40–90단어의 완결 문장 위주로 선별하고 출처를 표시합니다. 이는 뉴스 요약 발췌이지 AI로 각색한 시험형 지문이 아닙니다. 뉴스 후보가 없거나 연결 오류가 발생하면 기존 데이터 파일을 유지합니다. 개별 피드의 현재 응답 및 실제 수집량은 첫 Actions 실행에서 확인하세요.
- `data/refresh-status.json`: 수집 시점 및 결과 자동 기록. Push 시 수집하지 않고 배포만 하며, 예약/수동 실행에서 수집 → 테스트 → 변경 사항 commit/push → 동일 워크플로로 배포합니다. Node 24 기반 GitHub Actions 버전을 사용하도록 checkout v5, setup-node v5, setup-python v6, upload-pages-artifact v4, deploy-pages v5로 변경했습니다. 새 Actions 버전의 실제 동작은 배포 후 확인하세요.
- 자료는 공개 GitHub Pages에서 제공되므로 공개 라이선스/출처를 유지합니다. 기존 문제은행과 새 질문은 자체 제작이며 실제 ETS 문항을 복제하지 않았습니다.

## 저장과 비용
- 기존 localStorage 키 `tsw-studio-v1` 그대로 유지. 사용자 카드, 출제 이력, 답안, 체크리스트, 개인 낭독 및 사진 관리 설정을 브라우저에 저장. Settings JSON 백업/복원으로 기기 간 이동 가능. 자동 동기화는 없음. GitHub Pages 무료 공개 저장소 및 Actions 이용 한도 내 무료.
- 기존 프로젝트의 `data/photos.json`은 자동 수집 후보만 담습니다. 화면의 전체 수량은 기본 사진 15장과 중복을 제외한 수집 사진을 합친 값입니다. Settings에서는 개인 제외 사진을 뺀 사용 가능 수량도 표시합니다.
- 사이트 개념 콘텐츠와 어휘 데이터는 기존 그대로 유지합니다. 별도의 문제 파일 불러오기 기능은 추가하지 않았습니다. 공식 시험 문제 링크는 화면에서 제거했습니다.

## 테스트와 제한
- `npm test`: 12개 단위 테스트 통과.
- `python -m unittest discover -s scripts -p 'test_*.py'`: 9개 모의 자료/HTTP 테스트 통과.
- Chromium 모의 환경에서 홈, S3/5 타이머 및 전환, Settings 사진 제시어 수정·제외·복원, 공유 사진, 뉴스 탭, 라이팅 답안 및 카드 뒤집기 확인. 브라우저 테스트는 파일 내용을 합친 모의 환경(저장소 및 HTTP 응답 모의)이며, 실제 사이트 접속 및 영구 저장은 미검증.
- 실제 GitHub Actions 및 외부 RSS/Commons 응답, 사진 내용과 실제 음성 재생은 이 환경에서 검증하지 못했습니다. 배포 후 Actions 로그와 Settings에서 확인하세요.

참고: https://www.mediawiki.org/wiki/API:Etiquette , https://www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits , https://learningenglish.voanews.com/rssfeeds , https://learningenglish.voanews.com/p/5374.html , https://www.nasa.gov/rss-feeds/ .

## v0.6 — Flashcards
- Shared decks: S2/W1 (photos), S3/S5/W3 (opinions), S4 (schedules), W2 (email); legacy S1 cards remain available.
- Each group: 단어 (word), 어휘·구문 (phrase), 만능문장 (sentence), or all types. Choose all parts to review everything.
- Sequential, random 10/20/30/50, or full shuffle. Mark known/missed after revealing the answer; combine missed-only with either order.
- Existing localStorage key, IDs and backups are preserved. Legacy single-word vocabulary cards are automatically split on load/restore; use Edit to correct their type. Backup JSON in Settings before upgrading. Existing duplicates are retained; new duplicates within a shared group/type are rejected.
- Apply this patch to the existing repository; keep `.git`, `data`, and all other files. Run `npm test`, then commit and push.

## v0.7 — Flashcards & Pronunciation (2026-12-08)

### 적용 방법
1. 기존 사이트 Settings → JSON 백업을 먼저 진행합니다.
2. 이 ZIP 안 `tsw-studio` 폴더의 내용을 기존 프로젝트 루트에 덮어씁니다. `.git`, `.github`, `data`, `scripts`, `server.mjs`, `index.html` 등 나머지 기존 파일은 유지하세요. ZIP은 전체 사이트가 아닌 v0.6용 패치입니다.
3. VSCode PowerShell에서 `npm.cmd test` → `npm.cmd start`를 실행한 뒤 `http://localhost:5173/#flashcards`에 접속합니다.
4. 실제 음성 재생 및 개인 카드 데이터를 확인한 후 GitHub에 commit/push 합니다. 로컬 사이트와 GitHub Pages의 localStorage는 분리됩니다. 필요하면 기존 사이트의 JSON 백업을 로컬 Settings에서 복원합니다.

### 변경 사항
- 사진 묘사(S2/W1), 답변·의견(S3/S5/W3), 일정표(S4), 이메일(W2)의 4개 그룹 × 단어·어휘 / 만능문장 2개 유형. 그룹 복수 선택 지원.
- 첨부 `토익 SW 어휘.docx`의 개인 노트 및 영상 자막에서 선별·교정한 600개 항목과 기존 이메일 개념에서 보충한 19개 표현을 기본 데이터로 제공합니다. 전 자막을 그대로 옮긴 것이 아니라 암기용 선별 자료입니다. Writing Part 2 전용 자막 구간은 없어 일반 어휘에서 관련 표현을 재분류하고 기존 이메일 개념을 활용했습니다.
- 새 브라우저의 기본 데이터는 기존 기본 카드와 합치고 동일 영어/그룹/유형 중복을 제외한 657개입니다. 기존 브라우저에서는 개인 카드 수에 따라 다릅니다.
- 순차 / 랜덤(10/20/30/50/100/전체), 전체 / 오답 / 미학습, 한→영 / 영→한 / 방향 랜덤.
- 카드 학습 및 관리 목록에서 영어 발음 듣기. 브라우저 Web Speech API, 미국 영어 음성 우선, 보통(1.0) / 느리게(0.75) 속도. 한→영에서는 정답 공개 후 재생 가능. 별도 API 키 없음. 실제 음성 및 가용 여부는 OS·브라우저·설치된 음성에 의존합니다.
- 기존 localStorage 키 및 사용자 카드 ID/암기 기록 유지. v0.7 최초 로드 또는 구형 백업 복원 시 word→vocab 통합 및 기본 데이터 병합. 동일 영어/그룹/유형의 기존 카드를 우선 보존합니다. 기존 S1 카드는 플래시카드에서 제외하되 백업 JSON의 `archivedReadingCards`에 보존합니다. S1 실전 낭독은 유지합니다. 한 번 이전 후 삭제한 새 기본 카드는 다시 추가하지 않습니다.
- 신규 카드 및 기존 카드 모두 검색/추가/수정/삭제 가능. 초기 자료를 다시 가져오는 별도 기능은 없습니다.

### 검증 및 제한
- 기존 전체 프로젝트에 패치를 합쳐 `npm test` 17개 통과.
- Chromium에서 소스 파일을 메모리 내 테스트용 번들로 결합하고 localStorage, fetch, 음성 합성을 모의하여 그룹·유형 필터, 방향·랜덤, 오답/미학습, 발음 호출의 영어 텍스트/언어/속도, 카드 CRUD, 저장 후 재초기화 확인. 이 환경에서 실제 localhost 접속이 차단되어 실서버 경로 및 실제 음성 출력은 검증하지 못했습니다.
- 실제 GitHub Pages 배포, 사용자의 개인 저장 데이터, 설치된 음성은 검증하지 않았습니다. 로컬 테스트 후 배포하세요. 영상 기반 표현이 포함되므로 공개 저장소에 배포할 경우 자료의 이용 권한을 별도로 확인하세요.
