# Gemsmith Army — Unity 첫 시험: 세공 화면 (보병 검 1자루)

## 들어 있는 것
- Scripts/GemData.cs — 보석 8종의 능력치와 색 바꾸기 값 (SOT 4장과 같은 숫자)
- Scripts/SwordArt.cs — 검 그림 그리기. HTML 세공 화면의 "이어진 결정" 그리기를 그대로 옮김
- Scripts/ForgeScreen.cs — 화면 전체를 코드로 만들고, 클릭, 능력치, 손맛(튀어오름, 흔들림, 번쩍임, 소리)을 담당
- Editor/GemsmithArtImport.cs — 그림 가져오기 설정을 자동으로 맞춤
- Resources/Gemsmith/Swords/short — 보병 검의 빈 틀, 영역 지도, 등급 질감 4장, 칸 정의
- Resources/Gemsmith/Gems — 보석 아이콘 8종 x 4등급

## 실행
1. Unity 프로젝트의 Assets 폴더 안에 이 Gemsmith 폴더를 통째로 넣는다
2. Hierarchy 빈 곳 우클릭 → Create Empty → 이름 ForgeScreen
3. Inspector → Add Component → ForgeScreen
4. Play

그림이 안 나오고 "not readable" 오류가 뜨면: 위쪽 메뉴 Gemsmith → Fix art import settings
