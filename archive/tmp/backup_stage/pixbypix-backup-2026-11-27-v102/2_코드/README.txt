pixbypix 작업 코드 묶음 (2026-11-26)

이 묶음은 기획서(pixbypix-sot.html)에 적힌 그림과 시안을 다시 만들 때 쓰는 코드다. 경로는 작업 폴더(/home/claude) 기준.
그림 원본(Leonardo에서 받은 것, 오려 낸 부품)은 용량 때문에 여기 없고 pixbypix-assets.zip 에 따로 있다.

forge3/import_weapon.py   AI 그림 두 장(빈 틀 + 네 등급)을 게임용 장비 부품으로 바꾸는 도구. 가장 중요. 파일 맨 위 설명 참고
forge3/gems_legend_v4.py  네모 보석의 전설 등급 13장을 만드는 코드 (영웅 그림 + Leonardo 전설 타일의 가운데 무늬와 빛). 2026-11-26 확정
                          입력: 기존 보석 폴더, forge3/tile_ruby_3_raw.png. 완성 그림 52장과 함께 pixbypix-gems-tiers-v2.zip 에도 들어 있음
forge3/gems_legend_v3.py  (버림) 영웅 위에 흰 빛만 얹은 전설. gems_v2.py (버림) 네 등급을 전부 타일로 다시 만든 것
forge3/build_crystal.py   ★ 지금 쓰는 방식. 장비의 보석 자리(기사 검의 날)를 '하나로 이어진 결정' 네 등급으로 채움. 2026-11-27 확정
                          python3 build_crystal.py --frame art_knight_hd.json --src src/knight_crystal_4tiers_2048.jpg --out art_knight_crystal.json
                          결과 art_knight_crystal.json 이 이 묶음에 들어 있음 (forge2/build.py 가 읽어 세공 화면을 만듦)
                          전설의 빛은 그림에서 지우고 forge2/tpl.html 의 renderArt 끝부분이 '붙어 있는 전설 칸 덩어리'마다 하나씩 얹음
forge3/compare_sources.py   같은 틀에 서로 다른 등급 그림을 입힌 결과를 네 등급으로 나란히 봄 (재질 재사용 시험에 씀)
forge3/art_knight_hd.json 기사 검 틀. 2048px 로 업스케일한 빈 검(src/knight_blank_2048.jpg)을 import_weapon.py 에 넣어 만든 것
forge3/src/               Leonardo 그림 원본: 빈 기사 검과 네 등급 검의 2048px 업스케일본, 1024px 네 등급 원본
forge3/star_mock.py       (실험, 지금 가장 유력) 바탕은 일반·희귀 날 두 장을 등급 지도로 섞고, 영웅·전설은 붙은 칸끼리 묶어 덩어리마다 큰 별을 얹음
forge3/blend_mock.py      (실험) 뼈대가 같은 네 등급 날을 등급 지도로 섞음. 날을 틀에 줄 단위로 맞추는 방법이 여기서 처음 나옴
forge3/melt_mock.py       (실험, 진행 중) 검의 칸마다 그 보석 그림의 무늬를 찍고 칸 경계에서 이웃과 겹쳐 녹임. art_knight.json 과 gemtest/final4 를 씀
forge3/motif_mock*.py     (실험) 검에 등급별 무늬를 넣는 방법 다섯 가지. tile_ruby_0..3.png 를 씀
forge2/tpl.html, build.py 세공 화면 시안(pixbypix-forge.html). renderArt = 새 그림 방식, renderSword = 예전 방식
forge2/shoot_final.py     세공 화면에서 기획서용 그림을 찍음 (등급 네 가지, 섞은 것, 색, 전체 화면, 논리 설명 그림)
forge2/export.py          예전 검 그림 코드에서 칸별 가중치 지도를 뽑는 도구 (양손검, 왕의 대검에 사용)
chest/align.py            닫힌 상자와 열린 상자를 오려 내고 몸통 기준으로 크기·위치 맞춤
chest/polish.py           상자 색 보정 + 흰 테두리를 그림 파일에 구워 넣음
uxopts/tpl.html, build.py 화면 스타일 시안 A, B, C, A2, A3, 상자 열기(a2-chest, a2-legend). build.py 의 THEMES 가 스타일 정의
rig/rig11.py              기본 병사 조립(부품 시트 → 대기·이동·공격·사망). rig12 검, rig_staff 지팡이, rig_bow 활, griparm 뒤쪽 무기 팔
gems/frames2.py 등        무기 틀 24종의 칸 정의와 예전 무기 그림. weapons_new.py 가 병사에게 들린 24종 그림
gemtest/build_final.py    보석 파이널 그림(8종 × 4등급 + 희귀 5종) 생성
mapnew/overlay.py, vein.py 보석탑 단면도와 다이아 광맥 지도 위에 길·표시·안개를 얹음
trailer5/*.py             45초 스토리 영상 (prerender → scenes → render → audio)

필요한 것: Python 3, Pillow, numpy, scipy, opencv-python, fonttools, playwright(화면 캡처용), ffmpeg(영상).
글꼴: Noto Sans CJK, Noto Serif CJK, Inter, East Sea Dokdo. 화면 시안의 Bagel Fat One, Black Han Sans 는 구글 폰트에서 받아 옴.

swords8/compose_8.py      검 8종을 한 줄에 합성(완성된 빈 틀 + Leonardo 시안에서 오린 것). 검토용 그림과 Leonardo 에 붙일 그림을 만듦
swords8/draw_lineup*.py   (참고) 코드로 그린 실루엣 시안 v2, v3. 쓰지 않기로 함
swords8/final_lineup.py   검 8종 최종 실루엣 한 줄(기획서의 기준 그림). 검이 확정될 때마다 목록을 고치고 다시 실행
forge3/graft_hilt.py      한 그림의 날 + 다른 그림의 손잡이 쪽을 이어 붙여 빈 틀을 만듦 (등급별 손잡이 한 벌 규칙용)
forge3/fix_slot.py        빈 틀의 가드 홈이 어두운 구멍으로 그려졌을 때 밝은 회색 보석 자리로 고쳐 그림
forge3/art_short_*.json   보병 검(일반, 8칸). 빈 틀 원본은 forge3/src/short_blank_2048.jpg
swords8/blade_only.py     디자인 시안에서 오린 검 → 날만 있는 모양 기준 그림(손잡이 쪽을 지우고 날을 평평한 회색으로). 새 등급의 손잡이 한 벌을 받을 때 씀
forge3/art_sabre_*.json   곡도(희귀, 11칸). 빈 틀 원본은 forge3/src/sabre_blank_2048.jpg
forge2/shoot_sword.py     세공 화면에서 검 하나를 여덟 장면으로 찍음: python3 shoot_sword.py <검 id> <칸 수> <출력.jpg>
forge3/art_flame_*.json   불꽃 검(희귀, 12칸). 빈 틀 원본은 forge3/src/flame_blank_2048.jpg
forge3/art_barbed_*.json  톱니 대검(영웅, 17칸. 처음에는 13칸). 빈 틀 원본은 forge3/src/barbed_blank_2048.jpg
swords8/v6/               2026-11-27 영웅·전설 네 자루를 다시 고를 때의 그림: 세 자루 시안, 날 후보 여덟 자루, 오린 후보(candidate-*), Leonardo 에 붙인 기준 그림(blade-reference-*, grade-reference-legend-hilt, blank-5-barbed-1024)
swords8/draw_splittip_ref.py  쌍날검(끝만 갈라진 검) 날 모양 기준 그림을 코드로 그림
forge3/art_crown_*.json   왕관 검(영웅, 17칸). 빈 틀 원본은 forge3/src/crown_blank_2048.jpg. 고르는 과정의 그림은 swords8/v6/ (sheet-three-crown-variations, candidate-6-epic-crown*, crown-first-result, 버린 갈라진 끝 후보들)
forge3/art_king_*.json    왕의 대검(전설, 22칸. 처음에는 20칸). 빈 틀 원본은 forge3/src/king_blank_2048.jpg
swords8/widen_blade.py    빈 틀에서 날만 가로로 넓힘 (Leonardo 에 붙일 비율 기준 그림용)
swords8/enlarge_hilt.py   빈 틀에서 손잡이 쪽만 키움
swords8/stretch_blade.py  빈 틀에서 날만 길게 + 가늘게/넓게
swords8/fill_notches.py   날 안의 갇힌 어두운 홈·틈과 금색 선을 날 색으로 메움
swords8/open_notches.py   (시험) 갇힌 홈을 바깥으로 터 줌. 쓰지 않음
forge3/art_arrow_*.json   화살촉 검(전설, 22칸). 빈 틀 원본은 forge3/src/arrow_blank_2048.jpg
forge2/shoot_relief.py    보석 위에 틀의 굴곡을 되살리는 정도(RELIEF)를 0 과 지금 값으로 나란히 찍음
rig/make_sword_sprites.py 새 검 8종을 병사가 들 그림(w_sword_n_*.png)으로 만들고 w_swords.json 에 손 위치·날 길이·궤적 색을 적음
rig/rig13.py              병사 + 검 애니메이션 4종(대기, 걷기, 공격, 피격). rig12 + 넓은 화면, 칸마다 알맞게 자름. WID=n_king python3 rig13.py
rig/sheet8.py             여덟 자루의 결과를 한 장(정지 그림, 움직이는 그림)으로
armor/                    (보류) 영웅 비늘 갑옷 시험: prep_field.py(조각 밭 묶기), cover_fit.py(재질을 늘리지 않고 덮기), render_armor.py(굴곡 방식 A~D 비교), draw_panel_ref.py·make_wide_panel_ref.py(재질 그림용 기준 그림), 빈 틀·재질 그림·중간 결과
make_light_sot.py         기획서의 가벼운 판(그림을 줄이고 코드 묶음을 뺀 것)을 만듦
make_backup.py            전체 백업 zip 을 만듦
