# TSW Studio v0.4
개인용 TOEIC Speaking & Writing 학습 사이트. HTML/CSS/JS + GitHub Pages + GitHub Actions. 외부 DB 및 AI API 없음. 개념·홈·타이머·카드 관리 UI는 v0.3 유지.

## 적용 방법 (기존 v0.3 저장소)
1. 배포 사이트의 Settings에서 JSON 백업을 먼저 내려받습니다. 로컬호스트와 배포 주소는 서로 다른 저장 영역입니다. 기존 `.git` 디렉터리를 유지하세요.
2. ZIP 속 `tsw-studio/` 안의 파일/폴더를 기존 프로젝트에 복사하고 같은 이름의 파일을 덮어씁니다. **`.github/workflows/pages.yml`** 숨김 폴더까지 복사하세요. 기존 저장소에 다른 Pages 배포 워크플로가 있으면 중복되지 않도록 확인하세요.
3. 로컬에서 `npm.cmd test` 또는 `npm test`, `npm.cmd start` (또는 `npm start`) → http://localhost:5173. Python 수집 스크립트 테스트는 `py -m unittest discover -s scripts -p "test_*.py"` (Python 설치 시). 자동 수집은 Actions 실행 환경에 맡기므로 로컬 Python은 필수 아님.
4. GitHub 저장소 Settings → Pages → Build and deployment → Source를 **GitHub Actions**로 변경합니다. 기존 Deploy from a branch 방식으로 두지 않습니다. GitHub Actions 탭에서 워크플로 실행이 허용되어 있는지 확인하세요. 기존 브랜치가 main이 아니라면 workflow의 branch와 ref를 변경해야 합니다.
5. `git status`로 `.github/workflows/pages.yml` 포함 여부 확인 → `git add .` → `git commit -m "Expand study bank and automate Pages refresh"` → `git push`.
6. GitHub Actions → Refresh study bank and deploy Pages. 첫 push가 초기 수집·배포를 시작합니다. 필요시 **Run workflow** (main)로 수동 실행. build와 deploy가 모두 성공했는지 확인합니다. GitHub Pages 설정에서 실제 주소 확인.
7. 매일 한국시간 07:17경 예약 실행(UTC 22:17, 실제 시작은 지연될 수 있음). 초기 사진 수집이 불완전하면 후속 실행마다 부족한 수량을 시도합니다. 공개 저장소에 활동이 없으면 GitHub가 예약 실행을 중단할 수 있습니다.
8. 수집 결과는 main의 `data/news.json`, `data/photos.json`으로 자동 commit/push되므로 이후 로컬에서 코드를 수정하기 **전에** `git pull --ff-only`로 최신 상태를 가져옵니다. 로컬에 미커밋 변경이 있으면 먼저 커밋하거나 별도 백업 후 충돌을 해결하세요. 워크플로는 force push하지 않습니다. 브랜치 보호/조직 정책이 Actions의 push를 금지하면 오류 로그를 확인하고 설정을 조정하거나 직접 갱신합니다.

## 문제은행
| 자료 | v0.4 기본/목표 | 하루 기본량 |
| --- | --- | --- |
| Speaking Part 1 시험형 낭독 | 100개 (기존 24 + 유형별 자체 제작 변형 76) | 2개 |
| Speaking Part 1 뉴스 낭독 | 기존 2개 + NASA RSS 후보를 최대 100개까지 별도 유지 | 필요 시 다음 |
| Speaking Part 2 / Writing Part 1 공유 사진 | 기존 15개 + Commons API 수집 후보 85개 목표 (첫 실행 전 실제 15개) | 2개 / 5개 |
| Speaking Part 4 | 60세트, 유형별 10세트, 총 180문항 | 1세트 |
| Writing Part 2 | 60개 | 2개 |
| Writing Part 3 | 60개 | 1개 |

- 날짜별 배정, 다음/이전 문제, 타이머 및 답안 저장 유지. 정적 문제은행은 전부 순환할 때까지 일일 기본량이 겹치지 않도록 배정되며, 반복 학습/추가 문제는 겹칠 수 있습니다. 사진 후보의 추가/교체나 개인 낭독 추가 시 전체 수량·순서가 바뀌므로 날짜 사이의 중복이 발생할 수 있습니다. Speaking Part 2는 당일 Writing Part 1의 처음 두 사진을 공유합니다.
- 일정표는 여섯 유형의 기존 12세트에 같은 표 데이터에서 질문·정답을 생성한 48세트를 추가했습니다. 이메일/에세이는 자체 제작 연습 문제이며 실제 기출 복제 아님. S3/S5는 외부 문제와 시험 타이머. 개념 페이지와 기존 카드 61개는 변경하지 않았습니다. 추가 카드와 직접 수정한 데이터도 기존 브라우저 저장 키를 유지합니다.
- 100개 시험형 낭독, 60세트 일정표, 60개 이메일, 60개 에세이는 고정 기본 문제은행입니다. 매일 새로운 문제를 선택하지만 Actions가 AI로 새 문제를 생성하지 않습니다. 텍스트 문제를 추가하려면 `src/practice-data.js`/`src/bank-expansion.js`를 수정하세요. 기존 ID 변경 시 저장 답안 연결이 깨질 수 있습니다.

## 자동 갱신
- `scripts/update_news.py`: NASA 보도자료 RSS에 들어 있는 짧은 완결 문장들을 수집, 출처 URL·날짜 표시. 별도의 뉴스 탭에서 읽을 수 있음. 완전한 시험형 각색이 아니며 외부 통신사·저작권 표시 등 일부 패턴을 제외합니다. 정부 자료에도 제3자 저작권 예외가 있을 수 있으므로 출처를 검토하고 문제가 있는 항목은 제거하세요. 기존 자료와 병합하여 최신 최대 100개 유지. 원문: https://www.nasa.gov/rss-feeds/ ; 이용 지침: https://www.nasa.gov/nasa-brand-center/images-and-media/ .
- `scripts/update_photos.py`: Wikimedia Commons의 파일 검색 API를 사용해 일상 활동 사진 후보를 조회합니다. JPEG, 크기, 제목/설명 키워드, 저작자, 라이선스/원본 링크 및 일부 부적절한 주제 필터를 적용합니다. 이미지 자체를 시각 검수하지 않았으므로 사진 내용·제시어 일치와 라이선스를 사용자가 확인해야 합니다. 기존 15개 제외, 최대 85개 채우고 이후 일요일마다 최대 5개 교체. 첫 실행에서 85개를 확보한다는 보장은 없으며 실패 시 기존 파일 유지. 출처/저자/라이선스 표시, 원본 링크 제공. URL 이미지 로딩은 외부 서버 상태에 따라 실패할 수 있습니다. 부적합한 자동 후보는 `data/photo-blocklist.json`에 후보 ID(예: `commons-12345`) 또는 소문자 파일명(언더스코어 대신 공백)을 추가한 뒤 워크플로를 실행하면 제거합니다. 기존 고정 사진은 `src/practice-data.js`와 `data/photo-seeds.json`을 함께 관리. API 참고: https://commons.wikimedia.org/wiki/Commons:Machine-readable_data .
- 자동 수집 파일은 GitHub Actions에서 commit/push 후 **같은 워크플로가 정적 사이트를 직접 배포**합니다. 기본 GITHUB_TOKEN으로 한 push는 별도 Pages 빌드를 자동으로 시작하지 않기 때문에 Pages Source를 GitHub Actions로 바꿔야 합니다. 별도 API 키, PAT 또는 DB 키 필요 없음. GitHub 문서: https://docs.github.com/en/actions/concepts/security/github_token , https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site .
- 네트워크 실패 시 기존 파일을 보존하며, Actions 로그의 경고와 사진 실제 수량을 확인하세요. `data/photos.json`은 초기 빈 배열. 실행 후 수집된 후보만 화면에 추가됩니다. 로컬에서 직접 실행하려면 `python scripts/update_news.py`, `python scripts/update_photos.py` (표준 라이브러리만 사용).

## 개인 데이터: Supabase 없음
- `localStorage` (`tsw-studio-v1`): 개인 어휘/만능문장, 수동 등록 지문, 라이팅 답안, 체크리스트 및 랜덤 출제 이력. GitHub로 자동 업로드하지 않음. 기존 저장된 카드는 새 버전에서도 유지.
- 브라우저 또는 기기를 바꾸면 자동 동기화되지 않음. Settings의 JSON 백업/복원으로 이동. 사이트 저장 영역을 지우거나 시크릿 모드 종료 시 자료가 유실될 수 있으므로 정기 백업 권장. 백업 파일에는 개인 답안이 들어 있으므로 공개 저장소에 올리지 않기.
- 공개 GitHub 저장소에는 사이트 코드와 공용 문제은행만 포함. ETS 실제 기출은 공식 링크만 제공. AI 첨삭, 오답 학습, 통계, Supabase는 포함하지 않음.

## 검증
- `npm test`: 10개 단위 테스트 (기존 타이머 프리셋, 데이터 수량/ID, 순환, 공유 사진, 개념, 필터용 자료 구조).
- `python -m unittest discover -s scripts -p 'test_*.py'`: 4개 모의 자료 기반 단위 테스트. JS 문법 및 Python 컴파일 확인.
- 이 작업 환경에서 Commons 외부 네트워크 DNS 접속이 실패했으므로 실제 API 수집 수량/이미지 콘텐츠, RSS 실시간 연결, Actions 실행, 배포된 브라우저 환경은 미검증. 첫 워크플로에서 확인할 것. 수집 후보의 이미지·제시어 품질과 라이선스 판단은 자동 필터만으로 보장하지 않음.
