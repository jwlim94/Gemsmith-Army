# Gemsmith Army — 작업 규칙

## 이 프로젝트
- Steam용 게임 **Gemsmith Army** (한국어 부제 "보석 세공", 예전 작업명 pixbypix).
- 보석을 얻고, 합치고, 장비 칸에 끼워 병사 군대를 무장시키고, 자동 전투로 싸우는 게임.
- 기획의 기준(SOT)은 `docs/SOT.md` 하나다 (2026-12-01부터. 예전 HTML SOT 1.48은 archive/sot/에 얼려 둠). 결정이 바뀌면 이 문서를 먼저 고친다.
- SOT의 그림은 `docs/sot-images/`에 파일로 두고 `![설명](sot-images/파일이름.jpg)`로 건다. 그림을 문서 안에 base64로 박지 않는다.
- SOT.md는 길다(약 70만 자). 통째로 읽지 말고 필요한 장을 찾아서 읽는다 (0장: 지금 상태, 11장: 기술, 16장: 결정 로그).
- 지금 가장 중요한 방향(2026-11-30 확정): **자동 전투의 손맛**(시원한 소리, 동작, 데미지가 박히는 느낌)을 스토리와 밸런스보다 먼저 다듬는다.

## 사람과 일하는 방식
- 개발자는 종우(Jongwoo). 웹 개발 경력은 많지만 **Unity와 게임 개발은 처음**이다.
- 목표는 게임을 만드는 것만이 아니라 **Unity와 게임이 돌아가는 원리를 직접 해 보며 배우는 것**이다. 그래야 나중에 출시용 게임의 그래픽과 디테일을 직접 잡을 수 있다.
  - 한 번에 크게 만들지 말고, 작은 단계로 나눈다. 각 단계에서 무엇을 왜 하는지 짧게 설명한다.
  - 에디터 작업(오브젝트 만들기, 컴포넌트 붙이기, Play)은 종우가 직접 하도록 단계별로 안내한다. 어디를 누르는지 구체적으로 적는다.
  - 코드는 Claude가 쓰되, 처음 나오는 Unity 개념(GameObject, Component, Sprite, Prefab, Scene 등)은 웹 개발에 빗대어 한두 줄로 설명한다.
- 답변은 **한국어**, 짧고 직접적으로. 트레이드오프는 솔직하게.
- 그래픽은 처음엔 최대한 단순하게 시작하고, 필요할 때 점점 올린다.
- 그림을 주면 크기, 위치, 윤곽 같은 세부 맞춤은 Claude가 알아서 한다. 확정 전 단계에서 작은 디테일마다 확인받지 않는다.

## 저장소 구조
```
archive/   Claude 웹 세션 전체 원본 보관본 (2026-11-30, 파일 5,569개). 읽기 전용. 절대 수정하거나 지우지 않는다.
  sot/                 SOT 원본(약 356MB HTML), 가벼운 판, 업데이트 스크립트, Leonardo 프롬프트
  my-uploads/          종우가 올린 그림 원본 (Leonardo 결과, 참고 그림, 스크린샷)
  workspace/           작업 폴더들: armor, helm, rig(병사), forge/forge2/forge3(세공 화면), swords8, gems, gemtest, chest, mapnew, screens, proto, trailer*, unity(Unity 1단계 시안) 등
  delivered-zips/      그동안 받은 묶음 zip
  backups/             2026-11-27 시점 통째 백업
  tmp/                 중간 시도본, 미리보기
  gemsmith-army-archive-MANIFEST.csv   모든 파일의 경로, 크기, sha256, 원래 위치
docs/      SOT.md(기획 원본), sot-images/(SOT 그림)
game/      Unity 프로젝트 (2026-12-02 생성). Unity Hub로 연다. Library/ 등은 game/.gitignore로 제외
```
- archive의 그림이 필요하면 **복사해서** game/ 등 작업 폴더로 가져와 쓴다. 원본은 그대로 둔다.
- 무엇이 확정본인지는 SOT의 "확정" 표시가 기준이다. archive 안에는 확정본, 시도본, 레거시가 섞여 있다.
- 큰 파일은 Git LFS로 관리한다 (.gitattributes 참고). 새 확장자(예: .psd, .wav, .fbx)를 쓰기 전에 `git lfs track`에 추가한다. 100MB 넘는 파일은 LFS 없이는 GitHub이 거부한다.

## 기술
- 엔진: **Unity 6.3 LTS (6000.3.29f1)** (C#), Universal 2D(URP) 템플릿. 개인 무료 라이선스. 에디터 버전을 바꿀 때는 먼저 상의한다.
- Git은 저장소 루트(Gemsmith-Army)에서 관리한다. Unity의 GitHub 연결이나 Unity Version Control은 쓰지 않는다.
- Assets 안의 파일을 옮기거나 이름을 바꿀 때는 Unity의 Project 창에서 한다(.meta의 ID로 연결됨). Claude가 그림을 넣을 때는 .meta 없이 넣고 Unity가 만들게 둔다.
- 그림 가져오기 기준: Texture Type = Sprite, Sprite Mode = Single, 100 픽셀 = 1칸, 압축 None, 밉맵 없음.
- 참고 시안: `archive/workspace/unity/GemsmithArmy/Assets/Gemsmith/` — 웹 세션에서 만든 세공 화면 1단계(보병 검 1자루, 보석 끼우기, 손맛 효과). 아직 Unity에서 실행 검증 안 됨. 처음부터 그대로 쓰지 말고, 원리를 배운 뒤 참고용으로 쓴다.
- 웹 시안(HTML 세공 화면)의 그리기 방식: 빈 틀 + 영역 지도 + 부드러운 가장자리 + 등급 질감 4장을 픽셀 단위로 합침 ("이어진 결정"). SOT 4~5장, 11장 참고.

## 진행 순서 (SOT 11장)
1. Unity 설치와 빈 프로젝트 (game/), 그림 한 장 띄우기 — 끝남 2026-12-02
2. 세공 화면 하나 (검 1자루, 보석 끼우기, 능력치)
3. 병사 한 명 (리그 + 장비)
4. 자동 전투 (손맛 몰빵: 이펙트, 소리, 화면 흔들림, 타격 멈춤)
5. 데모로 묶기 (메뉴, 저장, Steam 빌드)

## 기록
- 큰 결정이나 단계가 끝나면 `docs/SOT.md`의 결정 로그(16장, 표 맨 위에 새 줄)와 0장에 짧게 적고, 맨 위 버전 숫자를 올린다. 날짜를 붙인다. 옛 내용은 지우지 않고 ~~취소선~~과 "대체됨"으로 표시한다.
