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
armor/ (2026-11-28 추가)  갑옷 다시 시작: Leonardo 결과(armor_3ways, armor_4tiers_target, armor_chibi_*: 정면 목표 그림은 armor_chibi_clean_1024_v2.jpg, 옆모습 조각은 armor_chibi_side_1024_v1.jpg)와 붙인 참고 그림(pixbypix-armor-*-reference-1024.png)
armor/mock_relief_m2.py   큰 결정판 위에 비늘 무늬를 검의 굴곡 식으로 얹는 미리보기
armor/make_blank_ref.py   정면 빈 갑옷을 받기 위한 참고 그림(붉은 결정 → 회색, 허리띠 보석 → 금)
rig/make_armor_side_ref.py  병사용 옆모습 조각의 참고 그림: 몸통 조각 윤곽 + 정면 갑옷을 45도 돌려 채움 + 팔 회전축 자리에 팔 구멍. WID=n_crown python3 make_armor_side_ref.py <정면 갑옷> <out.png> <확인.jpg>
rig/armor_side_assemble.py  옆모습 조각을 몸통 자리에 끼우고(팔 구멍을 팔 회전축에 맞춤, 살색 어깨, 맨살) 네 동작으로 돌림. WID=n_crown python3 armor_side_assemble.py <옆모습 조각> <out.gif> <out.jpg>
rig/armor_halves_demo.py  색 규칙 미리보기(정면 왼쪽 반 → 병사 앞, 오른쪽 반 → 병사 뒤)
rig/armor_hole_mock.py · armor_sleeve_mock.py · armor_sleeve_bare.py · armor_on_soldier.py · armor_cap_mock.py · make_armor_parts_ref.py   비교용과 버린 시도(팔 구멍 네 가지, 코드 소매, 맨살 비교, 정면·24도 돌려 끼우기, 어깨 덮개)
armor/make_plate_regions.py  정면 빈 갑옷에서 보석 자리(가슴판)를 찾아 영역 번호 그림을 만들고 목깃 구슬의 색을 뺌
armor/plate_material.py   넓은 판에 보석 네 등급 재질을 입힘(네 등급 2 x 2 그림의 판을 틀의 판에 상자째 맞춤). --rare fix = 흰 수정으로 나온 희귀를 붉은 젖빛으로(임시)
armor/art_scale_chibi_*.json  영웅 비늘 갑옷(11칸)의 틀(_hd)과 재질을 입힌 것(_plate). 빈 틀 원본은 armor/scale_chibi_blank_2048.jpg
forge2/shoot_armor.py     세공 화면에서 갑옷 하나를 여덟 장면으로 찍음: python3 shoot_armor.py scale 11 <출력.jpg>
forge2/tpl.html (2026-11-28)  줄마다 칸 수가 다른 영역(rowcols), 그림마다 굴곡 세기(art.relief), 기울기(m.rot)를 더함
rig/armor_blend_demo.py   병사 위의 색 규칙 미리보기 2: 섞인 색을 판 위의 위치대로 옮김
armor/make_tier_ref_from_sword.py  넓은 판용 네 등급 그림을 받기 위한 참고 그림: 판에 검의 네 등급 재질을 입혀 2 x 2 로(먼저 forge3/build_crystal.py --frame art_scale_chibi_hd.json --out art_scale_chibi_swordmat.json)
armor/armor_chibi_4tiers_clean_2048.jpg  지금 쓰는 넓은 판용 재질(루비 네 등급, 무늬 없음, 업스케일본). _swordlook_ = 비늘이 그려진 판, _clean_1024_v1 = 비늘을 뺀 판, _v2 = 전설을 고친 판
forge2/tpl.html (2026-11-28 둘째)  판의 전설 빛(별빛, 반짝이, 보석 색 후광), 등급별 무늬 세기(art.reliefTier)
armor/scale_chibi_blank_2048.jpg + armor/scale_chibi_side_blank_2048.jpg  영웅 비늘 갑옷의 원본 두 장(정면 빈 틀, 옆모습 빈 조각)
rig/armor_dress_from_forge.py  세공 화면에서 끼운 보석을 병사의 옆모습 갑옷 조각에 그대로 옮기는 미리보기
armor/cloth_blank_2048.jpg  일반 누비 천 갑옷의 정면 빈 틀(원본). art_cloth_hd.json = 틀, art_cloth_plate.json = 재질을 입힌 것(4칸). 옆모습 참고 그림 = pixbypix-cloth-armor-side-reference-1024.png
rig/make_armor_side_ref.py (2026-11-28)  환경 변수 RING=cloth(천 단과 바느질 땀), SXCROP(정면에서 감을 폭)를 더함
rig/armor_thickness_check.py  갑옷을 입었을 때의 몸 두께 비교(기본 병사, 줄이지 않음, 기본 몸통 폭에 맞춤, 더 날씬하게). 확정 = ARMOR_WFIT 1.0(rig/armor_side_assemble.py 의 기본값)
armor/cloth_side_blank_2048.jpg  일반 누비 천 갑옷의 옆모습 빈 조각(원본)
rig/armor_side_map.py     옆모습 조각에서 판을 찾고 정면 틀의 자리로 옮기는 계산(같이 쓰는 모듈)
rig/export_armor_wear.py  세공 화면의 "병사가 입은 모습"용 자료(armor/wear_<id>.json)를 만듦
rig/check_side_plate.py   옆모습 조각에서 찾은 판을 붉게 칠해 확인
forge2/shoot_wear.py      세공 화면의 병사 미리보기를 여섯 장면으로 찍음
forge2/tpl.html (2026-11-28 셋째)  renderWear(병사 미리보기), F.gb(판의 보석 색과 덮인 정도), 갑옷일 때 칸을 위쪽 절반에 놓음
rig/export_rig.py          세공 화면의 움직이는 병사용 자료(armor/rig_soldier.json): 병사의 부품 그림과 기준점, 팔 길이, 기본 검
forge2/shoot_troop.py     세공 화면의 움직이는 병사를 아홉 장면과 gif 로 찍음
forge2/tpl.html (2026-11-28 넷째)  drawTroop(병사의 조립과 동작을 rig13.py 에서 옮김), 그림을 오른쪽으로 40 옮김
rig/armor_silhouette_check.py  갑옷 조각의 윤곽을 기본 몸통에 맞추기 전과 뒤를 비교(SILFIT, rig/armor_side_assemble.py)
armor/cloth_side_blank_2048_v2.jpg  일반 누비 천 갑옷의 옆모습 빈 조각, 둘째 판(지금의 원본. 처음 것은 cloth_side_blank_2048.jpg)
rig/armor_piece_measure.py  받아 온 옆모습 조각이 기본 몸통에서 얼마나 어긋났는지 잼(다시 받을지 정하는 기준)
rig/make_side_refit_ref.py  옆모습 조각을 다시 받기 위한 참고 그림(받아 온 조각을 코드로 바로잡은 것)
armor/legend_blank_2048.jpg  전설 금장 판금 갑옷의 정면 빈 틀(원본. 1024 판 두 장은 legend_blank_1024_v1/v2.jpg)
armor/make_legend_ref.py  전설 갑옷 정면을 받기 위한 참고 그림(영웅 빈 틀을 금 테두리 + 전설 대검 가드로 바꿈)
armor/front_measure.py, squash_to_epic.py  받아 온 정면 갑옷의 크기를 영웅과 비교 / 영웅의 가로·세로에 맞춰 눌러 다시 요청할 그림을 만듦
rig/make_legend_side_temp.py  전설 갑옷의 임시 옆모습 조각(영웅 옆모습 조각을 금색·매끈한 판으로). 결과 armor/legend_side_temp_2048.png, 병사용 자료 armor/wear_legend.json
forge2/tpl.html (2026-11-28 다섯째)  휴대폰: 세로 화면에서 무대를 90도 돌림(fit, ROT, toStage, stRect), 터치 처리. 병사 크게 보기(#tzb, TZOOM)
forge2/shoot_legend.py    전설 갑옷 여섯 장면(1920)과 휴대폰 가로·세로에서 터치로 끼우기를 확인
armor/make_legend_wings.py  전설 갑옷의 가슴판 안에 날개 돋을새김을 코드로 그림. 결과 armor/legend_wings_blank_2048.png, 틀 art_legend_wings_hd.json / _plate.json (세공 화면의 기본)
forge2/build.py (2026-11-28 여섯째)  전설 갑옷: LEGEND_ART, LEGEND_RELIEF. 올리는 판 forge_pub/index.html + frames.js 를 같이 만듦
forge2/shoot_legend_quick.py  전설 갑옷 여섯 장면만 찍어 한 장으로
armor/make_belt_regions.py  허리띠만 보석인 갑옷: 그림의 붉은 허리띠를 찾아 보석 자리로, 빈 틀에서는 연회색 띠로 (2026-11-28 저녁의 새 방식)
armor/plate_material.py (--strip 추가)  좁고 긴 자리(허리띠)에 등급 재질을 입힐 때 재질의 가운데 띠만 떼어 씀
armor/legend_belt_2048.jpg  전설 갑옷 새 디자인(어두운 강철 + 금 덩굴, 허리띠 보석 띠) 원본. 틀 art_legend_belt_hd.json / _plate.json
rig/make_legend_belt_side_temp.py, export_armor_wear_belt.py  임시 옆모습 조각(정면 가슴판을 옮겨 칠함) / 허리띠의 보석 색을 병사에게 옮기는 자료
armor/mock_gem_spots.py, mock_gem_bands.py, mock_gem_bands_side.py, mock_gem_strap_wrap.py, make_belt_only_ref.py  보석 자리를 정하던 시안과 참고 그림들
armor/make_legend_tiles.py, make_legend_scroll.py  가슴판 무늬 시도(깃털 판 반복, 덩굴 밑그림)
armor/prompts_2026-11-28_legend.py  이날 전설 갑옷에 쓴 프롬프트 전부(쓴 순서대로, 붙인 그림과 결과를 주석으로)
forge2/shoot_belt.py      허리띠 보석 갑옷 여섯 장면과 병사 크게 보기 여섯 장면
forge2/tpl.html (2026-11-28 여섯째)  renderWear: 허리띠용 넓은 표본(Wd.spread)과 다 덮기(Wd.full)
forge2/shoot_belt_detail.py  허리띠를 가까이에서: 등급 넷, 두 색, 일곱 색, 등급 섞기를 세공 화면과 병사로 나란히
