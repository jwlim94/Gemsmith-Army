# 2026-11-28 전설 갑옷 정면 빈 틀 (받기 전). 붙인 그림: armor/pixbypix-legend-armor-front-reference-1024.png
#  = 영웅 비늘 빈 틀을 make_legend_ref.py 로 바꾼 것 (비늘 지움, 테두리 금, 전설 대검 가드를 허리띠에, 왕관을 목 고리에, 판 둘레 금 선. 가드 배율 1.5)
#  명령: python3 make_legend_ref.py scale_chibi_blank_2048.jpg scale_chibi_prep_regions.png /home/claude/forge3/art_king_hd.json pixbypix-legend-armor-front-reference-1024.png
#  보조 그림(안 붙임, 장식이 뭉개질 때만): armor/pixbypix-legend-guard-detail-reference-1024.png (전설 대검 가드만 크게)
LEGEND_FRONT='''[붙인 그림 1장] 금색 테두리 갑옷 참고 그림 (코드로 만든 것)

Edit this image. KEEP the outline shape, size, position, proportions and front view exactly: the same short, wide, round sleeveless body armor with a neck opening, two shoulder straps, a chest panel and a belt. KEEP every part where it is: the gold collar with a small crown, the two gold shoulder straps, the thin gold line around the chest panel, the gold belt, and the winged gold buckle with a small crown in the middle of the belt. KEEP the same cute painted game-icon style, thick dark outline and dark background.

CHANGE only the finish. This picture is a rough paste-up; redraw it as one clean, sharp, polished painting of the most precious royal armor in the game: a gold-trimmed plate cuirass.
- All frame metal: rich polished GOLD with crisp bright highlights and warm dark-gold shadows. No steel, no silver, no purple anywhere on the frame.
- Belt buckle: a gold winged crest. Two layered feather wings spread left and right from a long hexagonal gold plate, a small crown sits above its centre, fine chevron engraving. Same design and size as now, redrawn sharp and symmetrical. The hexagonal plate is plain engraved gold: not a gem, not silver, no letters. The buckle does not hang below the bottom edge of the belt.
- Collar: a wide gold ring with a small gold crown crest in the front centre. No jewel.
- Shoulder straps: gold, engraved with layered feathers like the wings, with small gold rivets.
- Chest panel: KEEP it an empty blank. One smooth plate in flat LIGHT GREY, matte and pale, clearly lighter and flatter than the gold around it. Only a few thin shallow engraved lines in soft mid-grey: one vertical centre ridge and two curved lines on each side that follow the chest. Never black lines. No scales, no gems, no colour and no gold inside the panel. A thin gold line borders the panel.

One armor only. Nothing below the belt. No gems, no glow, no sparkles. No text, no letters, no labels.'''

# 받아온 첫 결과: armor/legend_blank_1024_v1.jpg (upload a09c7542). 영웅보다 가로 7%, 세로 23% 큼 (영웅 564x479, 받은 것 603x587) -> 코드로 눌러 다시 요청
# 붙인 그림: armor/pixbypix-legend-armor-front-squash-reference-1024.png (받은 것을 영웅의 가로·세로에 맞춰 누른 것)
LEGEND_FRONT_REFIT='''[붙인 그림 1장] 납작하게 누른 금색 갑옷

Edit this image. KEEP everything exactly as it is: the outline shape, size, position and the short, wide proportions, every part and its place, the colours, the front view, the painted game-icon style, the thick dark outline and the dark background. Do NOT make the armor taller or bigger.

CHANGE only the small details, which look slightly squashed: redraw them crisp with natural proportions. Rivets perfectly round. The two small crowns, the feather engravings on the shoulder straps and the winged buckle sharp, clean and symmetrical. The chest panel stays an empty smooth plate in flat light grey with the same few thin soft-grey lines and the thin gold border.

One armor only. Nothing below the belt. No gems, no glow, no sparkles. No text, no letters, no labels.'''

# 가슴판에 무늬 넣기, Leonardo 로 시도 (실패): 붙인 그림 armor/legend_blank_1024_v2.jpg. 결과: 흰 입체 날개가 갑옷 밖으로 튀어나오고 어깨 띠를 덮음(armor/legend_wings_leonardo_fail_screenshot.png) → 코드로 그림(make_legend_wings.py)
LEGEND_WINGS_FAIL='''[붙인 그림 1장] 업스케일 전의 전설 갑옷 빈 틀 (허리띠가 두 줄인 것)

Edit this image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the gold collar with its small crown, the gold shoulder straps with feather engraving, the thin gold line around the chest panel, the double gold belt and the winged buckle with its crown, the colours, the painted game-icon style, the thick dark outline and the dark background.

CHANGE only the inside of the light-grey chest panel. Remove the thin lines and emboss a large pair of wings into the plate:
- The two wings start at the vertical centre line and spread outwards and upwards to the left and to the right, filling the whole panel. Perfectly symmetrical.
- Each wing is made of three rows of big, layered, overlapping feather plates, about five feathers per row, like sculpted armor plates. Big simple shapes, not small scales.
- Each feather is a raised shape: slightly lighter at its top, with a soft mid-grey shadow under its lower edge.

The panel stays an empty blank surface: LIGHT GREY only, matte and pale, clearly lighter and flatter than the gold around it. Shadows are soft mid-grey, never black. No gold, no colour, no gems and no shine inside the panel.

One armor only. Nothing below the belt. No glow, no sparkles. No text, no letters, no labels.'''

# 날개 돋을새김을 Leonardo 로 다시 그리기 (2026-11-28, 받기 전). 붙인 그림: armor/pixbypix-legend-wings-reference-1024.png (= 코드로 날개를 새긴 판 legend_wings_blank_2048.png 을 1024 로 줄인 것)
# 받아온 뒤: 가슴판 안쪽만 떼어 지금 틀(legend_blank_2048.jpg)의 판 자리에 끼움 → 크기가 달라져도 상관없음
LEGEND_WINGS_REPAINT='''[붙인 그림 1장] 가슴판 안에 회색 날개가 새겨진 금색 갑옷 (코드로 그린 것)

Edit this image. KEEP everything exactly as it is: the outline, size, position and proportions, all the gold parts (the collar with its crown, the shoulder straps, the thin gold line around the panel, the double belt, the winged buckle with its crown), the painted game-icon style, the thick dark outline and the dark background. KEEP the wing design where it is: a pair of wings inside the chest panel, rising from the bottom centre and spreading up and out, completely inside the gold border.

CHANGE only how the wings are painted. They look flat and mechanical now. Repaint them as a beautiful sculpted bas-relief, like wings carved into a silver coin:
- real feather shapes: long elegant flight feathers at the top and the outside, shorter rounded feathers near the centre, each with a fine centre shaft
- clear depth: every feather overlaps the next one, with a soft shadow under its edge and a gentle highlight along its top
- bold, simple shapes that still read when the picture is small. Graceful, majestic, hand-painted, perfectly symmetrical

The relief is carved INTO the flat panel. It never sticks out of the panel, never overlaps the gold border, the straps, the collar or the belt, and nothing goes outside the armor outline. The gold frame stays in front of it.
Colour: the whole panel stays LIGHT GREY only, matte and pale: light grey feathers on a light grey plate. Shadows are soft mid-grey, never black. No white glow, no gold, no colour and no gems inside the panel.

One armor only. No glow, no sparkles. No text, no letters, no labels.'''

# 가슴판의 반복 무늬(깃털 모양 판)를 Leonardo 로 고급스럽게 다시 그리기 (2026-11-28, 받기 전). 사용자: 날개 한 쌍보다 "단순 반복인데 고급스러운" 무늬를 원함
# 붙인 그림: armor/pixbypix-legend-tiles-reference-1024.png (= python3 make_legend_tiles.py legend_blank_2048.jpg legend_prep_regions.png legend_tiles_blank_2048.png 1.6 6 을 1024 로 줄인 것)
# 받아온 뒤: 가슴판 안쪽만 떼어 지금 틀의 판 자리에 끼움
LEGEND_TILES_REPAINT='''[붙인 그림 1장] 가슴판 안에 뾰족한 깃털 모양 판이 기와처럼 반복되는 금색 갑옷 (코드로 그린 것)

Edit this image. KEEP everything exactly as it is: the outline, size, position and proportions, all the gold parts (the collar with its crown, the shoulder straps, the thin gold line around the panel, the double belt, the winged buckle with its crown), the painted game-icon style, the thick dark outline and the dark background. KEEP the pattern inside the chest panel as it is: the same simple repeating rows of pointed feather-shaped plates, the same size, the same number and the same staggered layout, completely inside the gold border.

CHANGE only how each plate is painted, so the simple pattern looks precious and finely crafted, like the work of a royal jeweller:
- every plate is a perfect, identical, polished piece: a thin raised bevelled rim, a fine raised centre line, a smooth gently curved face
- crisp and clean: a soft shadow where each plate tucks under the row above, a gentle highlight along its upper edge
- elegant, regular and calm. Do not add new ornaments, do not vary the plates, do not make them smaller

The pattern is part of the flat panel. It never sticks out of the panel and never overlaps the gold border, the straps, the collar or the belt. The gold frame stays in front of it.
Colour: the whole panel stays LIGHT GREY only, matte and pale. Shadows are soft mid-grey, never black. No white glow, no gold, no colour and no gems inside the panel.

One armor only. No glow, no sparkles. No text, no letters, no labels.'''

# 가슴판의 덩굴 돋을새김을 Leonardo 로 그리기 (2026-11-28, 받기 전). 사용자가 본보기로 보여 준 것: 판금 흉갑에 가운데 줄기에서 좌우 대칭으로 말려 나가는 덩굴 새김(구글에서 찾은 사진. 워터마크가 있는 남의 사진이라 붙이지 않고 말로 옮김)
# 붙인 그림: armor/pixbypix-legend-scroll-reference-1024.png (= python3 make_legend_scroll.py legend_blank_2048.jpg legend_prep_regions.png legend_scroll_blank_2048.png 2.1 1.25 를 1024 로 줄인 것. 자리와 굵기만 알려 주는 거친 밑그림)
# 받아온 뒤: 가슴판 안쪽만 떼어 지금 틀의 판 자리에 끼움
LEGEND_SCROLL_REPAINT='''[붙인 그림 1장] 가슴판 안에 덩굴 소용돌이가 도드라진 금색 갑옷 (코드로 그린 거친 밑그림)

Edit this image. KEEP everything exactly as it is: the outline, size, position and proportions, all the gold parts (the collar with its crown, the shoulder straps, the thin gold line around the panel, the double belt, the winged buckle with its crown), the painted game-icon style, the thick dark outline and the dark background.

CHANGE only the ornament inside the light-grey chest panel. The raised curls there are only a rough sketch. Redraw them as beautiful embossed scrollwork, the kind hammered into a royal parade breastplate:
- a slender stem rises up the vertical centre line and ends in a pointed bud near the top
- from the stem, flowing vines curl outwards to the left and to the right and roll into graceful spirals, with a few long acanthus leaves and flourishes. Perfectly symmetrical, left and right mirrored
- the scrollwork fills the whole panel evenly, from the centre out to the gold border
- raised relief with real depth: rounded raised lines with a gentle highlight on top and a soft shadow beside them
- BOLD and SIMPLE: thick lines, about ten to fourteen big curls in total, generous empty plate between them. No tiny details, no thin scratchy lines. It must still read when the picture is small

The ornament is part of the flat panel. It never sticks out of the panel and never overlaps the gold border, the straps, the collar or the belt. The gold frame stays in front of it.
Colour: the whole panel stays LIGHT GREY only, matte and pale: light grey scrollwork on a light grey plate. Shadows are soft mid-grey, never black. No white glow, no gold, no brown, no colour and no gems inside the panel.

One armor only. No glow, no sparkles. No text, no letters, no labels.'''

# 2026-11-28 방향 전환 검토: 보석을 가슴판 전체가 아니라 장식 자리에만 박기 (사용자: 방어구 면 전체에 보석은 투머치). 코드 시안(armor/mock_gem_spots.py)은 싸 보여서 Leonardo 로 목표 그림을 받음
# 붙인 그림: armor/pixbypix-gem-spots-legend-center-reference-1024.png (전설 갑옷 빈 틀에 보관함의 전설 루비 그림을 자리에 얹은 것: 목 1, 허리띠 장식 3, 어깨 띠 모서리 4, 가슴 가운데 큰 것 1)
GEM_SPOTS_LEGEND_TARGET='''[붙인 그림 1장] 금색 갑옷에 빨간 보석이 군데군데 얹힌 그림 (코드 시안)

Edit this image. KEEP the armor exactly as it is: the outline shape, size, position and proportions, the gold collar with its crown, the gold shoulder straps with feather engraving, the double gold belt and the winged buckle with its crown, the front view, the painted game-icon style, the thick dark outline and the dark background. KEEP the number and the places of the red gems: one on the collar under the crown, three in a row on the belt buckle, one at each of the four corners of the shoulder straps, and one large gem in the centre of the chest.

CHANGE two things, so that it looks like the masterpiece of a royal jeweller and not like gems pasted on top:

1. The gems. Redraw every red gem as a real cut ruby that is SET INTO the armor. Each gem sits in its own gold bezel: a raised gold rim that holds it, the gem slightly sunk into the metal, a soft shadow inside the rim. Keep the cushion cut (a square with rounded corners) and the deep red colour, with crisp facets and one bright highlight. The three belt gems share one long gold frame. The large centre gem sits in an ornate round gold medallion with a ring of small gold leaves around it. It is the hero of the piece.

2. The chest plate. Replace the flat grey blank with a polished silver-white steel plate decorated with elegant embossed scrollwork: symmetrical vines that curl from a centre stem into graceful spirals, flowing around the centre medallion. Bold thick raised lines, few big curls, no tiny details. The plate is calm and light so the rubies stand out.

Everything stays inside the armor outline. One armor only. Nothing below the belt. No glow, no sparkle effects, no light rays. No text, no letters, no labels.'''

# 같은 목표 그림을, 보석 자리를 정해 주지 않고 받기 (사용자: 코드가 정한 자리가 이상함 → Leonardo 가 자리를 고르게). 붙인 그림: armor/legend_blank_1024_v2.jpg (보석 없는 전설 갑옷 빈 틀)
GEM_SPOTS_LEGEND_FREE='''[붙인 그림 1장] 보석이 없는 금색 갑옷 빈 틀 (가슴판이 회색인 것)

Edit this image. KEEP the armor exactly as it is: the outline shape, size, position and proportions, the gold collar with its crown, the gold shoulder straps with feather engraving, the double gold belt and the winged buckle with its crown, the front view, the painted game-icon style, the thick dark outline and the dark background.

CHANGE it into the finished masterpiece of a royal jeweller:

1. The chest plate. Replace the flat grey blank with a polished silver-white steel plate decorated with elegant embossed scrollwork: symmetrical vines that curl from a centre stem into graceful spirals. Bold thick raised lines, few big curls, no tiny details. Calm and light.

2. The gems. Set about seven to nine red rubies into the armor. YOU choose the places: put them where a master jeweller would, so the whole piece looks balanced, precious and symmetrical. One of them may be larger, as the centrepiece. The gems are accents: most of the armor stays metal, and the chest plate is NOT covered with gems.
Every ruby is SET INTO the armor: it sits in its own gold bezel, a raised gold rim that holds it, slightly sunk into the metal, with a soft shadow inside the rim. Cushion cut (a square with rounded corners), deep red, crisp facets, one bright highlight.

Everything stays inside the armor outline. One armor only. Nothing below the belt. No glow, no sparkle effects, no light rays. No text, no letters, no labels.'''

# 자리를 맡긴 결과(armor/gem_spots_legend_free_result_screenshot.png): 보석 물림과 덩굴 판은 고급스럽게 나왔으나, 보석이 가슴판에 흩어져 갑옷마다 공통인 자리가 아니고 병사 옆모습에서 거의 안 보임
# → 사용자 방향: 모든 갑옷에 공통으로 있는 부위 + 입었을 때 보이는 부위 = 허리띠(한 줄로 차례대로)와 팔 구멍 둘레(정면에서는 어깨 띠)
# 붙인 그림: armor/legend_blank_1024_v2.jpg (보석 없는 전설 갑옷 빈 틀)
GEM_BELT_RING_LEGEND_TARGET='''[붙인 그림 1장] 보석이 없는 금색 갑옷 빈 틀 (가슴판이 회색인 것)

Edit this image. KEEP the armor exactly as it is: the outline shape, size, position and proportions, the gold collar with its crown, the gold shoulder straps, the double gold belt and the winged buckle with its crown, the front view, the painted game-icon style, the thick dark outline and the dark background.

CHANGE it into the finished masterpiece of a royal jeweller:

1. The chest plate. Replace the flat grey blank with a polished silver-white steel plate decorated with elegant embossed scrollwork: symmetrical vines that curl from a centre stem into graceful spirals. Bold thick raised lines, few big curls, no tiny details. Calm and light. NO gems on the chest plate.

2. The gems. Red rubies in exactly two places and nowhere else:
- THE BELT: one straight horizontal row of seven rubies running across the whole width of the belt, from its left end to its right end, evenly spaced, all the same size. The middle three sit inside the long hexagonal plate of the buckle, the other four on the belt band left and right of it.
- THE SHOULDER STRAPS: three smaller rubies in a line down each strap, replacing the feather engraving. The strap is the rim of the arm opening.
No gems on the collar, none on the chest.
Every ruby is SET INTO the metal: it sits in its own gold bezel, a raised gold rim that holds it, slightly sunk in, with a soft shadow inside the rim. Cushion cut (a square with rounded corners), deep red, crisp facets, one bright highlight.

Everything stays inside the armor outline. One armor only. Nothing below the belt. No glow, no sparkle effects, no light rays. No text, no letters, no labels.'''

# 낱알 결과(armor/gem_belt_studs_result_1024.jpg = upload 72cbe2ec): 허리띠에 루비 한 줄, 어깨 띠에 3개씩. 사용자: 보석이 "알박히는" 게 아니라 검의 날처럼 자연스럽게 묻어나야 함. 팔 둘레는 옆모습의 팔 구멍 고리를 말한 것
# → 허리띠와 팔 구멍 고리(정면에서는 어깨 띠)를 이어진 보석 재질의 띠로. 코드 시안: armor/mock_gem_bands.py(정면), mock_gem_bands_side.py(옆모습 조각) → armor/pixbypix-armor-gem-bands-mock.jpg
# 목표 그림을 Leonardo 로 다듬기. 붙인 그림: armor/gem_bands_front_mock_1024.png (정면 시안: 허리띠 세 토막과 어깨 띠 두 줄이 이어진 붉은 보석 띠)
GEM_BANDS_LEGEND_TARGET='''[붙인 그림 1장] 금색 갑옷의 허리띠와 양쪽 어깨 띠에 붉은 보석 띠가 들어간 그림 (코드 시안)

Edit this image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the gold collar with its crown, the gold shoulder straps, the silver chest plate with its scrollwork, the double gold belt and the winged buckle with its crown, the front view, the painted game-icon style, the thick dark outline and the dark background. KEEP the red parts where they are and the size they are: one long red band along the belt (in three sections: left of the buckle, inside the buckle's hexagonal plate, right of the buckle) and one long red bar down each shoulder strap.

CHANGE only how the red parts are painted. They are rough now. Repaint each one as a single continuous piece of cut ruby crystal, inlaid flush into the gold like a precious inlay, not separate stones:
- one smooth long gem per section, with a few large crisp facets running along its length, deep red with brighter planes and one clean highlight line
- a thin gold rim holds each piece, the crystal sits slightly sunk in, with a soft shadow at its edges
- the three belt sections read as one band that passes behind the buckle

No separate small gems, no studs, no gems on the chest plate or the collar. Everything stays inside the armor outline. One armor only. Nothing below the belt. No glow, no sparkle effects, no light rays. No text, no letters, no labels.'''

# 보석 띠 목표 그림, Leonardo 첫 결과(armor/gem_bands_leonardo_v1_1024.png = upload 086ee8de): 허리띠는 좋음. 어깨 띠는 짧은 막대라 "둘러지지" 않음
# → 어깨 띠 전체를 따라 길게 두르도록 코드로 자리를 잡음: python3 mock_gem_strap_wrap.py gem_bands_leonardo_v1_1024.png armor_chibi_4tiers_clean_2048.jpg gem_bands_strap_wrap_reference_1024.png
# 붙인 그림: armor/gem_bands_strap_wrap_reference_1024.png
GEM_BANDS_STRAP_WRAP='''[붙인 그림 1장] 금색 갑옷, 허리띠는 붉은 보석 띠이고 양쪽 어깨 띠를 따라 길고 붉은 띠가 위에서 아래까지 들어간 그림

Edit this image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the gold collar with its crown, the silver chest plate with its scrollwork, the double gold belt, the winged buckle with its crown and the ruby band along the belt, the front view, the painted game-icon style, the thick dark outline and the dark background. KEEP the long red band on each shoulder strap where it is and as long as it is: it runs the whole length of the strap, from just under the top rivet down to the lower rivet, following the curve of the strap.

CHANGE only how the two long red strap bands are painted. They are rough and flat now. Repaint each as one continuous piece of cut ruby crystal inlaid flush into the gold strap, in exactly the same style as the ruby band on the belt:
- a few large crisp facets running along its length, deep red with brighter planes and one clean highlight line
- a thin gold rim holds it all the way round, the crystal sits slightly sunk in, with a soft shadow at its edges
- the gold of the strap stays visible on both sides of the band, with the rivets at the top and bottom

No separate small gems, no studs, no gems on the chest plate or the collar. Everything stays inside the armor outline. One armor only. Nothing below the belt. No glow, no sparkle effects, no light rays. No text, no letters, no labels.'''

# 결정(사용자, 2026-11-28): 방어구의 보석은 허리띠 쪽만(팔 구멍 고리·어깨 띠는 뺌. 정면에서 곡선 둘레로 잘 말리지 않아서). 전설 갑옷의 가슴판 무늬는 더 화려하게
# 붙인 그림: armor/gem_belt_only_reference_1024.png (= python3 make_belt_only_ref.py gem_bands_leonardo_v1_1024.png gem_belt_only_reference_1024.png. 어깨 띠의 붉은 막대를 금색으로 메워 뭉개져 있음)
GEM_BELT_ONLY_LEGEND_TARGET='''[붙인 그림 1장] 금색 갑옷, 허리띠에만 붉은 보석 띠가 있고 어깨 띠는 금색으로 뭉개진 그림

Edit this image. KEEP exactly as it is: the outline shape, size, position and proportions, the gold collar with its crown, the double gold belt, the winged buckle with its crown and the ruby band along the belt (its three sections, its size and its look), the front view, the painted game-icon style, the thick dark outline and the dark background.

CHANGE two things:

1. The shoulder straps. They are smeared and blurry now. Redraw them clean: polished gold straps in the same shape and place, engraved with layered feathers, with a small gold rivet at the top and at the bottom. No gems on the straps.

2. The chest plate. Make it far richer, worthy of the most precious armor in the game, like a royal parade breastplate:
- a mirror-polished white-silver plate covered from edge to edge with raised GOLD filigree scrollwork
- symmetrical acanthus vines curl out of a centre stem into graceful spirals, and leaves and small flourishes fill the spaces between the big curls, so no large empty area is left
- two layers of depth: bold thick main vines that still read when the picture is small, and finer leaves between them
- a thin engraved gold line runs just inside the frame, all the way round
- left and right perfectly mirrored. No gems on the plate

The only gems on the whole armor are the ruby band on the belt. Everything stays inside the armor outline. One armor only. Nothing below the belt. No glow, no sparkle effects, no light rays. No text, no letters, no labels.'''

# 사용자가 보여 준 본보기 2: 어두운 강철 바탕에 금 덩굴이 빽빽한 판금 흉갑(구글에서 찾은 남의 사진이라 붙이지 않고 말로 옮김). → 가슴판 바탕을 어두운 강철로, 무늬는 금으로
# 붙인 그림: armor/gem_belt_only_reference_1024.png (앞과 같음)
GEM_BELT_ONLY_LEGEND_DARKGOLD='''[붙인 그림 1장] 금색 갑옷, 허리띠에만 붉은 보석 띠가 있고 어깨 띠는 금색으로 뭉개진 그림

Edit this image. KEEP exactly as it is: the outline shape, size, position and proportions, the gold collar with its crown, the double gold belt, the winged buckle with its crown and the ruby band along the belt (its three sections, its size and its look), the front view, the painted game-icon style, the thick dark outline and the dark background.

CHANGE two things:

1. The shoulder straps. They are smeared and blurry now. Redraw them clean: polished gold straps in the same shape and place, engraved with layered feathers, with a small gold rivet at the top and at the bottom. No gems on the straps.

2. The chest plate. Make it far richer, worthy of the most precious armor in the game, like a royal parade breastplate:
- the plate itself is dark blackened steel: deep gunmetal with a slight blue tint, smooth and polished
- it is covered from edge to edge with raised GOLD filigree scrollwork, dense and baroque: symmetrical acanthus vines curl out of a centre spine into graceful spirals, and leaves and flourishes fill the spaces between the big curls
- the ornament is largest and densest in the middle of the chest, like a crest, and thins out towards the edges
- two layers of depth: bold thick main vines that still read when the picture is small, and finer leaves between them. Bright polished gold with crisp highlights against the dark steel
- a thin gold line runs just inside the frame, all the way round
- left and right perfectly mirrored. No gems on the plate

The only gems on the whole armor are the ruby band on the belt. Everything stays inside the armor outline: no shoulder plates, no skirt, nothing added outside. One armor only. Nothing below the belt. No glow, no sparkle effects, no light rays. No text, no letters, no labels.'''

# 결과(armor/legend_beltgem_darkgold_1024_v1.jpg = upload 9b70be15, GEM_BELT_ONLY_LEGEND_DARKGOLD 로 받음): 어두운 푸른 강철 바탕 + 금 덩굴, 어깨 띠 깃털 새김, 허리띠 루비 띠. 크기 566 x 549 (앞의 전설 빈 틀 564 x 544 와 같음)
# 무늬를 조금 덜어내고 싶을 때(선택). 붙인 그림: armor/legend_beltgem_darkgold_1024_v1.jpg
LEGEND_DARKGOLD_LIGHTER='''[붙인 그림 1장] 어두운 푸른 강철 가슴판에 금 덩굴이 가득한 금색 갑옷 (허리띠에 붉은 보석 띠)

Edit this image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the gold collar with its crown, the gold shoulder straps with feather engraving, the dark blue steel chest plate, the double gold belt, the winged buckle with its crown and the ruby band along the belt, the front view, the painted game-icon style, the thick dark outline and the dark background. KEEP the main design of the gold scrollwork: the centre stem and the big symmetrical curls.

CHANGE only the density of the gold scrollwork on the chest plate. Make it a little calmer and bolder:
- keep the centre stem and the large spirals, and make these main vines slightly thicker
- remove most of the tiny serrated leaves along the outer vines, keep only a few larger leaves
- let more of the dark blue steel show between the curls, especially near the left and right edges
The result is the same ornament with about one third less detail, still rich and symmetrical.

One armor only. Nothing below the belt. No glow, no sparkle effects, no light rays. No text, no letters, no labels.'''

# 전설 갑옷(허리띠 보석)의 옆모습 조각 요청 (2026-11-28, 받기 전). 붙인 그림: armor/pixbypix-legend-side-reference-1024.png
#  = BELT_UP=.3 WID=n_short SILFIT=0 python3 make_legend_belt_side_temp.py … legend_belt_side_ref_2048.png 을 1024 로 줄인 것 (임시 옆모습 조각에서 허리띠만 30% 굵게. 팔 구멍 가로 자리 47.6%)
LEGEND_BELT_SIDE='''[붙인 그림 1장] 옆에서 본 갑옷 조각: 가운데에 둥근 팔 구멍, 남색 바탕에 금 덩굴, 맨 아래에 회색 빈 띠 (코드로 만든 거친 그림)

Edit this image. KEEP exactly as it is: the outline shape of the piece, its size and position, the round arm hole (its place, its size, dark and empty inside), the gold ring around the arm hole with its rivets, the gold strip that runs down from the ring, the gold collar on top, and the flat light-grey band along the bottom (its place and its height). KEEP the side view, the painted game-icon style, the thick dark outline and the dark background.

CHANGE only the finish. The picture is a rough paste-up: the ornament on the body is broken and jagged. Redraw it as one clean, sharp, polished painting:
- The body, in front of and behind the arm hole: dark blackened steel in a deep NAVY BLUE (clearly blue, not purple, not violet), smooth and polished, covered with raised GOLD filigree scrollwork: acanthus vines curling into graceful spirals with a few leaves, bold thick lines, continuous and unbroken, flowing around the arm hole ring. The same ornament style on both sides of the gold strip.
- All gold parts (collar, arm hole ring, strip): rich polished gold with crisp highlights, clean edges.
- The bottom band: KEEP it an empty blank. One continuous smooth band in flat LIGHT GREY, matte and pale, running the whole width of the piece without any break, buckle or ornament on it, held by a thin gold rim along its top edge and its bottom edge. No gems, no colour on the band.

Only this one armor piece. No body, no arm, no legs, nothing below the band. Nothing inside the arm hole. No glow, no sparkle effects. No text, no letters, no labels.'''

# 사용자 지적: 앞의 옆모습 참고 그림(영웅 옆모습 조각에서 만든 것)은 이 정면 갑옷과 허리띠·목 부분이 다름 → 이 정면 그림 자체를 옆으로 돌려 만든 참고 그림으로 바꿈
# 붙인 그림: armor/pixbypix-legend-belt-side-reference-1024.png = RING=gold WID=n_short python3 make_armor_side_ref.py ../armor/legend_belt_prep.png ../armor/pixbypix-legend-belt-side-reference-1024.png chk.jpg
#  (빈 틀(허리띠가 회색 빈 띠)을 병사 몸통 윤곽에 45도 돌려 감고, 팔 회전축 자리에 금 고리의 팔 구멍을 그린 것. 등 쪽은 앞판을 거울처럼 이어 붙여 지저분함 → Leonardo 가 정리)
LEGEND_BELT_SIDE2='''[붙인 그림 1장] 정면 갑옷을 옆으로 돌려 병사 몸통 윤곽에 감은 그림: 가운데에 금 고리의 팔 구멍, 오른쪽 위에 왕관 달린 목 고리, 오른쪽에 금 덩굴, 아래에 회색 띠 (코드로 만든 거친 그림)

Edit this image. Do not redraw it differently. KEEP the outline shape, size, position and viewing angle exactly. KEEP the round arm hole with its gold ring exactly where it is and at the same size. CHANGE only the rendering: redraw it as clean, polished, cute game-icon art with a smooth thick dark outline. The left (back) part of the picture is smeared and mirrored: clean it up so the back looks like the front.

It is royal body armor for a small cartoon soldier, seen from the side, facing right. Front plate and back plate joined together:
- Body: dark blackened steel in a deep NAVY BLUE (clearly blue, not purple) all around, in front of and behind the arm hole, covered with raised GOLD filigree scrollwork: acanthus vines curling into spirals, bold thick lines, the same on the front and on the back.
- Arm hole: a round hole in the middle, dark and empty inside, with a riveted gold ring. A thin gold seam strip runs from the ring down to the belt.
- Collar: a wide gold collar at the top, tilted, its opening and its small gold crown toward the right.
- Belt, in two bands around the bottom: an upper band of polished gold, and below it one flat LIGHT-GREY band. The grey band is an empty blank: smooth, matte and pale, no gems, no colour, no ornament on it, and it runs all the way from the front to the back. The gold winged buckle with its small crown sits at the front, toward the right.

One armor piece only: no body, no head, no arms, no legs. Same dark background. No glow, no sparkles. No text, no labels.'''

# 사용자 제안(2026-11-28): 옆모습은 코드로 돌린 거친 그림 대신, 이미 잘 나온 옆모습 조각(영웅 비늘)과 전설 정면 그림 두 장을 붙여 "이 모양으로 저 디자인을" 그리게 함. 허리띠에는 보석(루비 띠)이 보이게 → 받은 뒤 붉은 띠를 코드로 찾아 보석 자리로(정면과 같은 방법)
# 붙인 그림 2장: armor/pixbypix-side-shape-reference-scale-1024.png (영웅 비늘 갑옷의 옆모습 빈 조각 = 모양), armor/pixbypix-legend-front-design-reference-1024.png (전설 정면 = 디자인)
LEGEND_BELT_SIDE_2REF='''[붙인 그림 2장] ① 회색 비늘 갑옷의 옆모습 조각(가운데에 둥근 팔 구멍) ② 전설 갑옷 정면(금 테두리, 남색 강철에 금 덩굴, 루비 허리띠)

Two reference images are attached.
- SHAPE reference: the side-view armor piece with a round arm hole in the middle (grey scales, steel ring). Use it ONLY for the shape.
- DESIGN reference: the front view of a royal armor (gold frame, dark navy-blue steel chest with gold scrollwork, a ruby band on the belt). Use it for every material, colour and ornament.

Draw the DESIGN armor seen from the side, in exactly the SHAPE of the side-view piece.

KEEP from the SHAPE reference, exactly: the outline of the piece, its size and position in the picture, the side view facing right, the round arm hole at the same place and the same size (dark and empty inside), the strip that runs from the hole down to the belt, the tilted collar opening on top, and the belt along the bottom at the same height. Do not copy its grey scales or its steel.

TAKE from the DESIGN reference, turned to the side:
- Body, in front of and behind the arm hole: the same dark NAVY-BLUE steel (clearly blue, not purple) with raised GOLD filigree scrollwork. Let the scrollwork continue naturally round the side, and give the back plate its own complete scrollwork, as rich as the front. Bold thick vines, clean and unbroken.
- Arm hole ring: polished gold with small rivets and feather engraving. It is the gold shoulder strap of the design, seen from the side.
- Strip under the arm hole: polished gold.
- Collar: the wide gold collar, with its small gold crown at the front, toward the right.
- Belt: as in the design, in two bands. The upper band is polished gold. The lower band is one continuous band of cut RUBY crystal: deep red with large crisp facets and a clean highlight, inlaid in a thin gold rim, running all the way round from the front to the back and clearly visible. At the very front, toward the right, the gold winged buckle with its small crown, seen from the side.

Same painted game-icon style, thick dark outline and dark background as the references. One armor piece only: no body, no head, no arms, no legs, nothing inside the arm hole. No glow, no sparkle effects. No text, no letters, no labels.'''

# 옆모습 첫 결과(armor/legend_side_leonardo_v1_screenshot.png, 두 장 붙이기로 받음): 모양·무늬·금 고리·날개 장식은 좋음. 허리띠의 루비가 네모난 낱알의 줄로 나옴 → 이어진 띠로 고쳐야 함
# 정면도 같이 고침(사용자): 허리띠 보석이 세 토막이고 육각 판 양 끝에 빈 구석이 있음 → 검의 날처럼 끝에서 끝까지 한 줄로
# 정면에 붙인 그림: armor/pixbypix-legend-front-continuous-belt-reference-1024.png (= python3 make_belt_continuous_ref.py legend_belt_2048.jpg legend_belt_prep_regions.png armor_chibi_4tiers_clean_2048.jpg …)
LEGEND_FRONT_CONTINUOUS_BELT='''[붙인 그림 1장] 전설 갑옷 정면, 허리띠 아래 줄이 왼쪽 끝에서 오른쪽 끝까지 한 줄로 이어진 붉은 띠 (코드로 고친 것)

Edit this image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the gold collar with its crown, the gold shoulder straps with feather engraving, the dark navy-blue chest plate with its gold scrollwork, the upper gold band of the belt, the front view, the painted game-icon style, the thick dark outline and the dark background. KEEP the long red band where it is and the size it is: one band running from the left end of the belt to the right end.

CHANGE only the belt area around the red band. It is a rough paste-up:
- Repaint the red band as ONE continuous, unbroken piece of cut ruby crystal across the whole width of the belt: large crisp facets flowing along its length, deep red with brighter planes and one clean highlight line. It is inlaid flush into the belt, held by a thin gold rim along its top edge and its bottom edge. No gaps, no dividers, no frames crossing it, no dark empty corners, no separate stones.
- Redraw the buckle so that it does not cut the band: the small gold crown and the two gold wings sit on the upper gold band, above the ruby band. Remove the hexagonal frame and the leftover gold pieces under the band. Below the band there is only its thin gold rim.

No other gems anywhere. Everything stays inside the armor outline. One armor only. Nothing below the belt. No glow, no sparkle effects, no light rays. No text, no letters, no labels.'''
# 옆모습에 붙이는 그림: Leonardo 에서 받은 옆모습 결과 그 자체(낱알 루비 줄이 있는 것)
LEGEND_SIDE_CONTINUOUS_BELT='''[붙인 그림 1장] Leonardo 에서 받은 전설 갑옷 옆모습 (허리띠에 네모난 루비가 줄지어 있는 것)

Edit this image. KEEP everything exactly as it is: the outline shape, size and position of the piece, the round arm hole (its place and its size, dark and empty inside), the gold ring with its feather engraving and rivets, the gold strip under it, the gold collar with its crown, the dark navy-blue body with its gold scrollwork, the upper gold band of the belt, the gold winged buckle at the front, the side view, the painted game-icon style, the thick dark outline and the dark background.

CHANGE only the red band along the bottom. It is a row of separate square rubies now. Repaint it, in the same place and at the same height, as ONE continuous, unbroken band of cut ruby crystal running from the back end all the way to the front: large crisp facets flowing along its length, deep red with brighter planes and one clean highlight line, inlaid flush and held by a thin gold rim along its top edge and its bottom edge. No separate stones, no dividers, no gold settings between, no gaps.

One armor piece only. Nothing inside the arm hole. No glow, no sparkle effects. No text, no letters, no labels.'''

# 정면 2판(armor/legend_belt_2048_v2.jpg = upload fd9cb14e): 육각 판의 루비가 뾰족한 양 끝까지 참 (사용자 설명: 띠를 한 줄로 잇는 게 아니라, 토막은 그대로 두고 빈 곳만 채우기. 토막끼리 색이 이어지는 건 코드)
LEGEND_FRONT_FILL_HEX='''[붙인 그림 1장] 업스케일한 전설 갑옷 정면 (남색 강철에 금 덩굴, 허리띠에 루비 세 토막)

Edit this image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the gold collar with its crown, the gold shoulder straps with feather engraving, the dark navy-blue chest plate with its gold scrollwork, the whole belt with its three ruby sections, the winged buckle with its crown and its long hexagonal gold frame, the front view, the painted game-icon style, the thick dark outline and the dark background.

CHANGE only the ruby inside the hexagonal gold frame in the middle of the belt. Its pointed left and right ends are dark and empty now. Make the ruby fill the WHOLE hexagonal opening, right into both pointed corners, so that no dark or empty space is left anywhere inside the frame. Keep the same deep red cut ruby with crisp facets and one clean highlight, just bigger, touching the gold frame all the way round.

The left and right ruby sections of the belt stay as they are, each filling its own space completely with no dark gaps at its ends. No other changes. No other gems. No glow, no sparkle effects. No text, no letters, no labels.'''
# 옆모습 2: 붙인 그림 2장 = Leonardo 옆모습 1판(낱알 루비 줄) + 정면 2판
LEGEND_SIDE_MATCH_FRONT='''[붙인 그림 2장] ① Leonardo 에서 받은 전설 갑옷 옆모습(허리띠에 네모난 루비가 줄지어 있는 것) ② 전설 갑옷 정면(허리띠에 긴 루비 세 토막)

Two images are attached: a SIDE view of an armor piece with a round arm hole, and the FRONT view of the same armor.

Edit the SIDE view. KEEP everything in it exactly as it is: the outline shape, size and position, the round arm hole (its place and its size, dark and empty inside), the gold ring with its feather engraving and rivets, the gold strip under it, the gold collar with its crown, the dark navy-blue body with its gold scrollwork, the upper gold band of the belt, the gold winged buckle at the front, the side view, the painted game-icon style, the thick dark outline and the dark background.

CHANGE only the ruby belt along the bottom so that it matches the FRONT view. Now it is a row of small square rubies with gold dividers between them. Replace that row, in the same place and at the same height, with the same long ruby section as on the front belt: one long cut ruby, deep red, with large crisp facets flowing along its length and one clean highlight, inlaid flush in a thin gold rim, filling its whole space from the back end up to the winged buckle with no dark gaps and no empty corners. No small square stones, no dividers.

One armor piece only. Nothing inside the arm hole. No glow, no sparkle effects. No text, no letters, no labels.'''

# 빈 틀(보석 없는 상태) 받기. 1차(루비 정면을 붙이고 말로 "무광 회색 빈 자리"): 흰 보석처럼 반짝이고 육각 판 양 끝이 다시 검게 빔 → 실패
# 2차: 코드로 만든 무광 회색 빈 허리띠를 붙임 = armor/pixbypix-legend-belt-blank-reference-1024.png (python3 make_belt_matte_blank.py legend_belt_2048.jpg legend_belt_prep_regions.png … 1024)
LEGEND_BLANK_FROM_MATTE='''[붙인 그림 1장] 전설 갑옷 정면, 허리띠의 보석 자리 세 곳이 무광 회색으로 칠해진 것 (코드로 만든 것)

Edit this image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the gold collar with its crown, the gold shoulder straps, the dark navy-blue chest plate with its gold scrollwork, the gold belt, the winged buckle with its crown and its hexagonal gold frame, the front view, the painted game-icon style, the thick dark outline and the dark background. KEEP the three grey sections on the belt exactly the same shape and size: the middle one fills the WHOLE hexagonal frame right into both pointed corners, with no dark gap anywhere.

CHANGE only the finish of the three grey sections. They are a little rough now. Repaint them as clean EMPTY gem settings waiting for a gem: flat, matte, pale LIGHT GREY like unpolished stone, with a few faint facet lines in soft mid-grey and a soft shadow along the gold rim. Keep them dull: no white, no shine, no sparkle, no highlights, no glass, no transparency, nothing that looks like a diamond or a white gem.

No gems anywhere on the armor. No glow, no sparkle effects. No text, no letters, no labels.'''

# 빈 틀(보석 없는 정면) 확정까지 (2026-11-28 밤). 붙인 그림: 검 8종 빈 틀 줄 세운 그림(사용자 스크린샷) + 코드로 칠한 무광 회색 빈 틀(pixbypix-legend-belt-blank-reference-1024.png)
# ① 은빛 빈 날처럼(광택·능선) → 흰 다이아몬드처럼 나옴  ② 보석 아님, 평평한 강철 판, 가운데 능선 → 네모난 은 막대(어거지로 끼운 느낌)
# ③ 볼록한 은판 + 덩굴 새김 → 어울리지만 무늬가 보석 밑으로 비칠 것  ④ 안으로 들어간 빈 받침 + 금 구슬 테 → 번쩍이는 유리처럼, 양옆이 작은 타원
# ⑤ 무광 + 원래 모양 → 이상함  ⑥ ②의 결과에서 가운데 능선만 지우기 → 채택(네모지만 질감이 가장 좋음)  ⑦ 둥근 모양으로 바꾸기 시도 → 안 바뀜, ⑥으로 확정
BLANK_PROMPTS = {
'① 검 빈 날 질감 (흰 보석처럼 나옴)': """CHANGE only the three grey sections on the belt. Repaint them as empty gem settings in exactly the same finish as the blank sword blades in the SWORD reference: polished silver-white steel with soft cool blue-grey shading, a fine raised centre ridge, crisp bevelled edges, one clean bright highlight line ... No facets like a cut gem, no sparkle, no transparency, nothing that looks like a diamond or a white gem.""",
'② 강철 판 (네모 막대로 나옴, 다음 단계의 바탕)': """CHANGE only the three grey sections. They are NOT gems. Paint each one as a plain flat STEEL PLATE inlaid in the belt, made of exactly the same steel as the sword blades: medium silver-grey, cool and neutral ... ONE straight raised ridge running horizontally along the middle of each plate ... NO facets, NO triangles, NO lines radiating from the centre ... a soft highlight on the upper half and a soft shadow on the lower half, like polished metal. It must read as bare unfinished metal, clearly not a diamond or any gem.""",
'③ 볼록 은판 + 덩굴 새김 (안 씀: 무늬가 보석 밑으로 비침)': """each is a gently DOMED, softly rounded inlay of polished silver with a cool navy-blue tint ... lightly engraved on its surface with the same flowing vine scrollwork as the chest plate, small and subtle ... NO facets, NO cut-gem lines, NO sparkle, NOT white, NOT transparent""",
'④ 빈 받침 + 금 구슬 테 (안 씀: 유리처럼 번쩍임)': """Each one is an EMPTY, finely crafted jewel socket ... floor plain smooth silver, slightly SUNKEN below the gold rim ... narrow bevelled inner wall ... a fine row of tiny gold beads (milgrain) ... MATTE SATIN finish ... NO bright white glare""",
'⑥ 능선만 지우기 (채택)': """Edit this image. KEEP everything exactly as it is: the whole armor, its outline, size, position and proportions, every gold part, the navy-blue chest plate with its gold scrollwork, the three grey-silver plates on the belt with their shape, size, colour and soft shading, the front view, the painted game-icon style, the thick dark outline and the dark background.

CHANGE only one small thing: remove the thin horizontal line (the raised ridge) that runs along the middle of each of the three grey-silver plates on the belt. Fill that place with the same smooth grey as the rest of the plate, so each plate is one clean, plain, even surface with nothing on it.

Do not add anything new. No gems, no facets, no pattern, no extra shine. No text, no letters, no labels.""",
}
LEGEND_SIDE_BLANK='''[붙인 그림 2장] ① Leonardo 옆모습(허리띠에 네모난 루비 여섯 개) ② 확정한 빈 정면(허리띠에 무늬 없는 회색 판 세 개)

Two images are attached, showing the same armor.
- SIDE view: the armor piece seen from the side, with a round arm hole and a row of small square rubies on the belt. This is the image to edit.
- FRONT reference: the same armor from the front, whose belt has plain flat grey plates instead of gems. Use it ONLY for the look of those grey plates.

Edit the SIDE view. KEEP everything exactly as it is: the outline shape, size and position, the round arm hole (its place and its size, dark and empty inside), the gold ring with its feather engraving and rivets, the gold strip under it, the gold collar with its crown, the dark navy-blue body with its gold scrollwork, the upper gold band of the belt, the thin gold rims of the lower band, the gold winged buckle at the front, the side view, the painted game-icon style, the thick dark outline and the dark background.

CHANGE only the lower band of the belt, where the row of small square rubies is now. Replace the rubies and the gold dividers between them with ONE long plain grey plate, in exactly the same finish as the grey belt plates in the FRONT reference:
- the same calm medium grey, the same soft matte shading, plain and even, with nothing on it
- one continuous plate in the same place and at the same height, running from the back end of the belt up to the winged buckle, held by the thin gold rim above and below, with no gaps and no dark corners
- no gems, no dividers, no facets, no lines, no pattern, no shine

One armor piece only. Nothing inside the arm hole. No glow, no sparkle effects. No text, no letters, no labels.'''

# 옆모습 빈판 2판: 팔 구멍을 영웅 비늘처럼 둥글게(붙인 그림: 전설 옆모습 빈판 1판 + 영웅 비늘 옆모습) → 사선 지우기 → 업스케일 = armor/legend_side_blank_2048.jpg (upload 689ebd02). 1판은 legend_side_blank_2048_v1.jpg
SIDE_HOLE_ROUND='''Two images are attached.
- SIDE view: a navy-blue and gold armor piece seen from the side, with a large oval arm hole. This is the image to edit.
- HOLE reference: a grey scale armor piece seen from the side, with a round arm hole. Use it ONLY for the size, shape and position of the arm hole.

Edit the SIDE view. KEEP everything exactly as it is: the outline shape, size and position of the piece, the dark navy-blue body with its gold scrollwork, the gold collar with its crown, the gold belt, the plain grey band along the bottom, the gold winged buckle at the front, the side view, the painted game-icon style, the thick dark outline and the dark background.

CHANGE only the arm hole and its gold ring. The hole is too big and too tall now. Make it exactly like the arm hole in the HOLE reference: a ROUND hole, not an oval, of the same size relative to the piece, at the same place (about the middle of the piece, a little above centre). Keep it dark and empty inside. Keep the same gold ring around it, with its rivets and feather engraving, just smaller and round. The gold strip still runs from the bottom of the ring down to the belt. Fill the space left around the smaller ring with the same navy-blue steel and gold scrollwork as the rest of the body.

One armor piece only. Nothing inside the arm hole. No glow, no sparkle effects. No text, no letters, no labels.'''
SIDE_REMOVE_DIAGONAL='''Edit this image. KEEP everything exactly as it is: the outline shape, size and position of the piece, the round arm hole with its gold ring, rivets and feather engraving, the straight vertical gold strip that runs from the bottom of the ring down to the belt, the dark navy-blue body with its gold scrollwork, the gold collar with its crown, the gold belt, the plain grey band along the bottom, the gold winged buckle at the front, the side view, the painted game-icon style, the thick dark outline and the dark background.

CHANGE only one small thing: right next to the vertical gold strip under the arm hole there is a second, slanted gold line running diagonally down to the belt. Remove that slanted line completely and fill its place with the same smooth navy-blue steel as the body around it. Keep only the one straight vertical strip.

Do not add anything new. No gems, no extra lines. No text, no letters, no labels.'''

# 일반 천 갑옷을 허리띠 방식으로 다시 받기 (2026-11-28 밤, 받기 전). 붙인 그림: armor/pixbypix-cloth-front-now-1024.png (지금 천 갑옷 정면 빈 틀) + armor/pixbypix-legend-front-blank-ref-1024.png (전설 빈판 정면, 허리띠 회색 판 참고)
CLOTH_FRONT_BELT='''Two images are attached.
- CLOTH armor: a simple padded cloth vest seen from the front, with a pale grey quilted chest and a brown rope belt. This is the image to edit.
- BELT reference: a royal gold armor whose belt has plain grey plates. Use it ONLY to see what an empty gem place on a belt looks like: a plain, calm grey plate set into the belt.

Edit the CLOTH armor. KEEP exactly as it is: the outline shape, size, position and proportions, the rolled brown cloth collar, the brown stitched trim around the arm openings, the diamond quilting pattern, the front view, the cute painted game-icon style, the thick dark outline and the dark background. It stays a humble, cheap, common vest: no gold, no metal ornaments.

CHANGE two things:
1. The chest. It is no longer an empty grey area. Paint the quilted cloth as real fabric: soft undyed linen in a warm light beige, with the same diamond stitching, gentle shadows in the padding and a slightly worn, homely look.
2. The belt. Replace the rope with a simple brown leather belt band across the whole width of the bottom. In the middle of the band, set ONE plain grey plate, about half the width of the belt, in exactly the same calm grey finish as the plates in the BELT reference: flat, plain, even, with a thin dark edge. It is the empty place where a gem will go.

No gems anywhere. No glow, no sparkle. No text, no letters, no labels.'''

# 규칙(사용자, 2026-11-28 밤): 모든 방어구의 허리띠 = 위 띠 + 아래 띠 두 줄. 위 띠는 갑옷 재질 그대로, 아래 띠가 몸통을 한 바퀴 두르는 보석 자리
CLOTH_FRONT_TWO_BANDS='''Edit this image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the beige quilted linen chest with its diamond stitching, the rolled brown leather collar, the brown stitched shoulder straps, the front view, the cute painted game-icon style, the thick dark outline and the dark background.

CHANGE only the belt area at the bottom. Make it a belt of TWO bands, one above the other, both running across the whole width of the vest from its left edge to its right edge:
- UPPER band: the plain brown leather belt, as it is now, without the buckle.
- LOWER band, directly under it: one long plain grey band of the same height, in the same calm grey finish as the oval buckle has now: flat, plain, even, matte, with a thin dark edge. It replaces the beige hem. It is the empty place where a gem will go.
Remove the oval grey buckle. No gaps, no dividers, no buckle on either band.

It stays a humble, cheap, common vest: no gold, no metal ornaments. No gems anywhere. No glow, no sparkle. No text, no letters, no labels.'''

# 천 갑옷 옆모습을 새 정면(베이지 리넨, 두 줄 허리띠)에 맞추기. 붙인 그림: armor/pixbypix-cloth-side-now-1024.png (지금 천 옆모습 = cloth_side_blank_2048_v2.jpg) + 새 천 정면
CLOTH_SIDE_MATCH='''Two images are attached, showing the same padded cloth vest.
- SIDE view: the vest seen from the side, with a round arm hole, grey quilting and a rope belt. This is the image to edit.
- FRONT reference: the same vest from the front, with beige quilting and a two-band belt. Use it for the colours and the belt.

Edit the SIDE view. KEEP exactly as it is: the outline shape, size and position of the piece, the round arm hole (its place, its size and its round shape, dark and empty inside) with its brown stitched cloth trim, the stitched seam under the arm hole, the rolled brown collar on top, the diamond quilting pattern, the side view, the cute painted game-icon style, the thick dark outline and the dark background.

CHANGE two things so it matches the FRONT reference:
1. Colour: repaint all the quilted cloth, front and back, as soft undyed linen in a warm light beige, with the same diamond stitching and gentle shadows as the front.
2. Belt: remove the rope and its knot. At the bottom, make the same belt of TWO bands as the front, running all the way round from the back edge to the front edge at the same height: an UPPER band of plain brown leather, and directly under it a LOWER band of plain calm grey, flat, even and matte, with a thin dark edge. The grey band is the empty place where a gem will go. No buckle, no knot, no gaps, no dividers.

It stays a humble, cheap, common vest: no gold, no metal ornaments. One piece only. Nothing inside the arm hole. No gems, no glow, no sparkle. No text, no letters, no labels.'''

# 천 갑옷 정면 빈판 확정 = armor/cloth_belt_blank_2048.jpg (upload ba97b1b0). 거친 순서: ① 베이지 리넨 + 가운데 회색 버클(CLOTH_FRONT_BELT) → 버클만이면 옆에서 안 보임 ② 두 줄 허리띠(CLOTH_FRONT_TWO_BANDS) → 가슴이 다시 회색 ③ 베이지로 되돌리기(아래)
CLOTH_FRONT_BEIGE_BACK='''Two images are attached, showing the same cloth vest.
- EDIT image: the vest with a grey quilted chest and a two-band belt (brown leather above, plain grey below). This is the image to edit.
- COLOUR reference: the same vest with a warm beige quilted chest. Use it ONLY for the colour and texture of the quilted cloth.

Edit the EDIT image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the rolled brown leather collar, the brown stitched shoulder straps, the two-band belt exactly as it is (the brown leather upper band and the plain grey lower band), the front view, the cute painted game-icon style, the thick dark outline and the dark background.

CHANGE only the colour of the quilted chest: repaint it as soft undyed linen in a warm light beige, exactly like the COLOUR reference, with the same diamond stitching and gentle shadows. The grey lower band of the belt stays grey; nothing else is grey.

No buckle, no gems, no gold. No glow, no sparkle. No text, no letters, no labels.'''

# 비늘 갑옷을 영웅 → 희귀로 내림(사용자, 2026-11-28 밤). 허리띠 방식 정면 받기. 붙인 그림: armor/pixbypix-scale-front-now-1024.png (지금 비늘 정면 빈 틀) + armor/pixbypix-cloth-front-belt-ref-1024.png (확정한 천 정면: 두 줄 허리띠 참고)
SCALE_FRONT_BELT='''Two images are attached.
- SCALE armor: a steel scale vest seen from the front, with a pale grey scale chest, a steel collar with a jewel, steel shoulder straps and a steel belt with a gold bar. This is the image to edit.
- BELT reference: a cloth vest whose belt has TWO bands: a plain upper band and, under it, a plain grey lower band. Use it ONLY for the layout of the belt.

Edit the SCALE armor. KEEP exactly as it is: the outline shape, size, position and proportions, the collar, the shoulder straps with their rivets, the front view, the cute painted game-icon style, the thick dark outline and the dark background.

CHANGE three things:
1. The chest. It is no longer an empty pale area. Paint the scales as real armor: rows of rounded overlapping polished STEEL scales with a cool blue-steel tint, a bright edge on each scale and a soft shadow under it. Clearly metal, clearly different from a flat grey.
2. Trim: this is a RARE armor. Add only a THIN gold line along the edge of the collar, the shoulder straps and the belt. Everything else stays steel. Replace the jewel on the collar with a plain round steel boss. No other gold.
3. The belt: make it a belt of TWO bands running across the whole width, like the BELT reference: an UPPER band of polished steel with its thin gold edge, and directly under it a LOWER band of plain calm grey, flat, even and matte, with a thin dark edge. The grey band is the empty place where a gem will go. Remove the gold bar. No buckle, no gaps, no dividers.

No gems anywhere. No glow, no sparkle. No text, no letters, no labels.'''

# 희귀 비늘 정면 2: 희귀 검 손잡이(곡도·불꽃 검)를 셋째 참고 그림으로 붙임 = armor/pixbypix-rare-hilt-reference-1024.png (검 8종 줄 세운 그림에서 잘라 냄)
SCALE_FRONT_BELT_HILT='''Three images are attached.
- SCALE armor: a steel scale vest seen from the front, with a pale grey scale chest, a steel collar with a jewel, steel shoulder straps and a steel belt with a gold bar. This is the image to edit.
- BELT reference: a cloth vest whose belt has TWO bands: a plain upper band and, under it, a plain grey lower band. Use it ONLY for the layout of the belt.
- HILT reference: two RARE sword hilts. Use it for the style of the metalwork: polished steel, faceted steel end caps, a thin inset gold line along the guard, gold collar rings and a round gold-rimmed boss.

Edit the SCALE armor. KEEP exactly as it is: the outline shape, size, position and proportions, the front view, the cute painted game-icon style, the thick dark outline and the dark background.

CHANGE these things so the armor matches the RARE sword hilts:
1. Chest: rows of rounded overlapping polished STEEL scales with a cool blue-steel tint, a bright edge on each scale and a soft shadow under it. Clearly metal, clearly different from a flat grey.
2. Collar and shoulder straps: polished steel in the style of the sword guard, with a thin inset gold line running along them, like the line on the guard. The ends of the shoulder straps get small faceted steel caps like the guard's end caps. On the collar, replace the jewel with a round steel boss in a thin gold ring, like the sword's pommel. No other gold.
3. Belt: TWO bands running across the whole width, like the BELT reference: an UPPER band of polished steel with a thin inset gold line, and directly under it a LOWER band of plain calm grey, flat, even and matte, with a thin dark edge. The grey band is the empty place where a gem will go. Remove the gold bar. No buckle, no gaps, no dividers.

No gems anywhere. No glow, no sparkle. No text, no letters, no labels.'''

# 희귀 비늘 정면 3: Leonardo 가 판을 늘리지 않아(armor/scale_rare_front_1024_v2.jpg) 코드로 늘림 = armor/pixbypix-scale-rare-stretched-reference-1024.png (stretch_belt_panel.py … 365 665 700 782 318 707)
SCALE_FRONT_CLEAN_STRETCHED='''Edit this image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the blue steel scale chest, the steel collar with its thin gold line and its round boss in a gold ring, the steel shoulder straps with their thin gold line, the plain steel upper belt band, the small faceted steel caps at the left and right ends of the lower belt band, the front view, the cute painted game-icon style, the thick dark outline and the dark background. KEEP the long grey panel on the lower belt band exactly as long as it is now: it runs from just inside the left cap to just inside the right cap, with pointed hexagon ends, a thin gold line around it and a raised steel frame.

CHANGE only the clean-up around that long panel: it was pasted in and has hard square edges and seams at its corners and below it. Blend it cleanly into the lower steel belt band so the band, the frame and the panel look painted as one piece, with the usual thick dark outline along the bottom of the armor. The grey panel stays plain calm grey, flat, even and matte. One long panel, no dividers.

No gems anywhere. No glow, no sparkle. No text, no letters, no labels.'''

# 희귀 비늘 정면 확정 = armor/scale_rare_belt_blank_2048.jpg (upload 9b750e03). 거친 순서: ① 희귀 검 손잡이 참고 + 가드 모양 아래 띠(SCALE_FRONT_BELT_HILT 변형) → 판이 가운데만 ② "판을 길게" → 안 바뀜 ③ 코드로 늘림 → 쓰지 않음 ④ 가드 장식을 위 띠로, 아래 띠는 단순한 보석 띠(아래) → 채택 ⑤ 짙은 청강 색 → 사용자: 이전 것으로
SCALE_FRONT_ORNAMENT_UP='''Edit this image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the blue steel scale chest, the steel collar with its thin gold line and its round boss in a gold ring, the steel shoulder straps with their thin gold line, the front view, the cute painted game-icon style, the thick dark outline and the dark background.

CHANGE only the belt, keeping its two bands at the same height:
- UPPER band: polished steel. Move the crossguard-style ornament up onto this band, in the middle: the raised steel hexagon frame with pointed ends and the thin gold line inside it. Its inside is polished STEEL now, not grey. Put the small faceted steel caps at the left and right ends of this upper band.
- LOWER band: one simple, plain band that wraps the whole width from the left edge to the right edge, like a strap around the body: plain calm grey, flat, even and matte, with a thin gold line along its top and bottom edges. It is the empty place where a gem will go. No frame, no panel, no caps, no dividers on it.

No gems anywhere. No glow, no sparkle. No text, no letters, no labels.'''
# 희귀 비늘 옆모습. 붙인 그림: armor/pixbypix-scale-side-now-1024.png (지금 비늘 옆모습 = scale_chibi_side_blank_2048.jpg) + 확정한 희귀 정면
SCALE_SIDE_MATCH='''Two images are attached, showing the same steel scale armor.
- SIDE view: the armor seen from the side, with a round arm hole, pale grey scales, a steel collar with a jewel and a steel belt with a gold buckle. This is the image to edit.
- FRONT reference: the same armor from the front, finished. Use it for every colour, the trim and the belt.

Edit the SIDE view. KEEP exactly as it is: the outline shape, size and position of the piece, the round arm hole (its place, its size and its round shape, dark and empty inside) with its steel ring and rivets, the steel strip under the arm hole, the shape of the scales, the side view, the cute painted game-icon style, the thick dark outline and the dark background.

CHANGE these things so it matches the FRONT reference:
1. Scales, front and back: polished steel with the same cool blue-steel tint, bright scale edges and soft shadows as the front.
2. Trim: a thin gold line along the collar edge and along the arm-hole ring, like the front. Replace the jewel on the collar with the round steel boss in a thin gold ring, at the front, toward the right.
3. Belt: the same TWO bands as the front, running all the way round from the back edge to the front edge at the same height. UPPER band: polished steel; the crossguard-style ornament (raised steel hexagon frame with a thin gold line) sits at the front, toward the right. LOWER band: one simple plain band of calm grey, flat, even and matte, with a thin gold line along its top and bottom edges: the empty place where a gem will go. Remove the gold buckle. No gaps, no dividers.

One piece only. Nothing inside the arm hole. No gems, no glow, no sparkle. No text, no letters, no labels.'''

# 희귀 비늘 옆모습 확정 = armor/scale_rare_side_belt_blank_2048.jpg (upload 2000b669). 1차(SCALE_SIDE_MATCH): 허리띠가 일자로 그어지고 육각 장식이 정면을 보며 밖으로 튀어나옴 → 아래로 고침
SCALE_SIDE_BELT_WRAP='''Edit this image. KEEP everything exactly as it is: the outline shape, size and position of the piece, the round arm hole with its steel ring, rivets and the strip under it, the blue steel scales, the collar with its gold trim and round boss, the side view, the cute painted game-icon style, the thick dark outline and the dark background. KEEP the belt colours and layout: an upper polished steel band and a lower plain grey band with thin gold lines.

CHANGE only how the belt sits on the body. It is drawn as flat straight bars now, which looks wrong on a round body seen from the side:
- Make both belt bands WRAP AROUND the rounded body: follow the curve of the bottom of the armor, curving gently downward toward the front and the back, with shading that turns away at both edges.
- The hexagon ornament on the upper band sits at the front edge of the body and is seen from the side: narrow and foreshortened, turning away with the curve. It stays inside the outline of the armor and does not stick out past the edge.
- The lower grey band stays plain calm grey, flat, even and matte, one continuous band from the back edge to the front edge.

No gems, no glow, no sparkle. No text, no letters, no labels.'''

# 영웅 갑옷 새 디자인 (2026-11-28 밤, 받기 전). 붙인 그림: armor/pixbypix-rare-front-base-1024.png (확정한 희귀 비늘 정면 = 모양·허리띠 바탕) + armor/pixbypix-epic-hilt-reference-1024.png (영웅 검 톱니 대검·왕관 검 손잡이)
EPIC_FRONT_NEW='''Two images are attached.
- BASE armor: a blue steel scale vest seen from the front, with thin gold lines and a two-band belt. This is the image to edit. Use it for the outline, size, proportions and the belt layout.
- HILT reference: two EPIC sword hilts. Use it for the style of the metalwork: a polished steel crossguard with a gold-lined inset panel and big faceted GOLD end caps, gold collar rings, and a round pommel in a thick gold ring.

Edit the BASE armor into a new, more powerful EPIC armor. KEEP exactly: the outline shape, size, position and proportions, the front view, the cute painted game-icon style, the thick dark outline and the dark background. KEEP the belt as two bands at the same height.

CHANGE:
1. Chest: no more scales. Bright polished SILVER plate armor: a strong breastplate with a raised centre ridge and three or four overlapping horizontal plates (lames) across the lower chest, each edged with a thin gold line. Crisp highlights, clean and heroic.
2. Collar: polished silver with a gold rim; in front, a round silver boss in a thick gold ring, like the sword pommel. No gem.
3. Shoulder straps: polished silver with a gold edge, and a big faceted GOLD cap at the outer end of each strap, exactly like the gold end caps of the sword guard.
4. Belt UPPER band: polished silver with, in the middle, the sword crossguard ornament: a gold-lined hexagon inset panel (polished silver inside, not grey) between two big faceted GOLD caps.
5. Belt LOWER band: one simple plain band that wraps the whole width from the left edge to the right edge: plain calm grey, flat, even and matte, with a thin gold line along its top and bottom edges. It is the empty place where a gem will go. No frame, no panel, no caps, no dividers on it.

More gold than a rare armor, but much less than a fully gold legendary one: gold only on edges, caps and rings. No gems anywhere. No glow, no sparkle. No text, no letters, no labels.'''

# 영웅 갑옷 정면 확정 = armor/epic_plate_belt_blank_2048.jpg (upload be30cf18): 흰 은색 판금 + 금 목깃 + 위 띠 금 마개 장식 + 아래 회색 띠
# 거친 순서: ① 희귀 비늘 정면 + 영웅 검 손잡이(EPIC_FRONT_NEW) → 푸른 판금, 어깨 위 금 덩어리 ② 흰 은색으로(아래 ②) ③ 가슴 금 방패 문장 + 금 목깃(③, 안 씀) ④ 어깨 금 덩어리 빼기(④) ⑤ 방패 없는 판 + 방패 판의 금 목깃(⑤) → 채택
EPIC_WHITE_SILVER='''Edit this image. KEEP everything exactly as it is: ... CHANGE only the colour of the metal: all the steel parts become bright, WARM WHITE SILVER, mirror-polished: almost white highlights, soft warm-grey shadows, NO blue tint at all. The LOWER belt band does NOT change.'''
EPIC_CREST='''... 1. Remove the two big gold blocks floating on top of the shoulders. 2. The collar becomes solid polished GOLD, with the round silver boss in front. 3. Add a bold GOLD crest in the centre of the chest ... an angular, faceted gold shield shape ...'''
EPIC_REMOVE_SHOULDER='''Edit this image. KEEP everything exactly as it is: ... CHANGE only one thing: remove the two big faceted gold blocks sitting on top of the shoulders. Where they were, continue the white-silver shoulder straps and the dark outline cleanly, so nothing sticks out past the outline of the armor. No gems anywhere. No glow, no sparkle. No text, no letters, no labels.'''
EPIC_GOLD_COLLAR='''Two images are attached, showing the same white-silver plate armor.
- EDIT image: the version WITHOUT a crest on the chest. This is the image to edit.
- GOLD reference: the version with a gold crest and a solid gold collar. Use it ONLY for the gold collar.

Edit the EDIT image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the bright warm white-silver breastplate with its centre ridge and overlapping lower plates with their gold lines, the shoulder straps with their gold edge, the two-band belt (the upper band with its gold-capped ornament and small gold end caps, and the plain grey lower band with its thin gold lines), the front view, the cute painted game-icon style, the thick dark outline and the dark background. Do NOT add a crest or shield on the chest.

CHANGE only the collar: make it a wide band of solid polished GOLD, exactly like the collar in the GOLD reference, with the round silver boss in a gold ring at the front.

No gems anywhere. No glow, no sparkle. No text, no letters, no labels.'''
# 영웅 옆모습(다음): 붙인 그림 = armor/pixbypix-side-shape-scale-rare-1024.png (희귀 비늘 옆모습 = 모양) + 영웅 정면
EPIC_SIDE='''Two images are attached.
- SHAPE reference: a blue scale armor piece seen from the side, with a round arm hole and a two-band belt that wraps around the body. Use it ONLY for the shape: the outline, size, position, viewing angle, the round arm hole (its place and size), the collar opening and the height and curve of the two belt bands. Do not copy its scales or its blue colour.
- DESIGN reference: the front view of a bright white-silver plate armor with a gold collar and gold trim. Use it for every material, colour and ornament.

Draw the DESIGN armor seen from the side, in exactly the SHAPE of the side-view piece:
- Body, in front of and behind the arm hole: bright warm white-silver plate, smooth and polished, with a few overlapping horizontal plates on the lower body edged with thin gold lines, continuing round to the back.
- Arm hole: round, dark and empty inside, with a white-silver ring with small rivets and a thin gold edge; a white-silver strip runs from the ring down to the belt.
- Collar: a wide band of solid polished gold; the round silver boss in a gold ring sits at the front, toward the right.
- Belt: UPPER band white silver; its gold-capped hexagon ornament sits at the front edge, toward the right, narrow and turning away with the curve. LOWER band: one simple plain band of calm grey, flat, even and matte, with a thin gold line along its top and bottom, wrapping from the back edge to the front edge with no gaps.

Nothing sticks out past the outline. One armor piece only. Nothing inside the arm hole. No gems, no glow, no sparkle. No text, no letters, no labels.'''

# 영웅 옆모습 확정 = armor/epic_side_belt_blank_2048.jpg (upload 8a46895b). ① EPIC_SIDE → 앞쪽 민짜, 목깃 은색 ② 앞쪽 가슴판 + 금 목깃(아래 ②) ③ 앞뒤로 통통(폭 107%) → 슬림하게(③)
EPIC_SIDE_FRONT='''Two images are attached, showing the same white-silver plate armor. - SIDE view (edit) - FRONT reference (chest details and collar). ... CHANGE two things: 1. The FRONT part of the body (to the right of the arm hole) is plain now. Show the breastplate there, turned to the side: the raised centre ridge running down near the front edge, and the overlapping horizontal plates on the lower chest curving round from the front toward the arm hole, each edged with a thin gold line ... 2. The collar becomes a wide band of solid polished GOLD ...'''
EPIC_SIDE_SLIM='''Two images are attached. - SIDE view (edit) - SHAPE reference: a blue scale armor piece seen from the side. Use it ONLY for the outline and the size. ... CHANGE only the outline: the body is too wide and bulges out at the front and the back. Make it slimmer, so its outline matches the SHAPE reference exactly: the same width, the same gentle curve of the front and the back, the same height. Keep the arm hole round and the same size, in the middle of the body. ...'''

# 희귀 가죽 갑옷(2026-11-29, 받기 전). 붙인 그림: armor/pixbypix-rare-scale-base-1024.png (희귀 비늘 정면 = 모양·장식 바탕) + armor/pixbypix-rare-hilt-reference-1024.png (희귀 검 손잡이)
RARE_LEATHER_FRONT='''Two images are attached.
- BASE armor: a blue steel scale vest seen from the front, with thin gold lines, a round boss on the collar and a two-band belt. This is the image to edit. Use it for the outline, size, proportions and the belt layout.
- HILT reference: two RARE sword hilts. Use it for the style of the small metal fittings: faceted steel end caps, a thin inset gold line, a round boss in a thin gold ring.

Edit the BASE armor into a RARE LEATHER armor. KEEP exactly: the outline shape, size, position and proportions, the front view, the cute painted game-icon style, the thick dark outline and the dark background. KEEP the belt as two bands at the same height.

CHANGE:
1. Chest: no more scales. Hardened, boiled LEATHER armor in a rich deep REDDISH-BROWN (darker and redder than plain tan cloth): a molded breastplate with a gentle centre seam and two or three overlapping leather panels across the lower chest, held by neat stitching and small round steel rivets. Smooth, slightly glossy, well-oiled leather with soft highlights.
2. Collar and shoulder straps: thick dark-brown leather edged with a thin inset gold line, like the line on the sword guard. On the collar, the round steel boss in a thin gold ring stays.
3. Belt UPPER band: dark-brown leather with, in the middle, the crossguard ornament: a raised STEEL hexagon frame with a thin gold line, polished steel inside (not grey), and small faceted steel caps at the ends of the band.
4. Belt LOWER band: one simple plain band that wraps the whole width from the left edge to the right edge: plain calm grey, flat, even and matte, with a thin gold line along its top and bottom edges. It is the empty place where a gem will go. No frame, no panel, no caps, no dividers on it.

Little metal: only rivets, the steel fittings and thin gold lines. No gems anywhere. No glow, no sparkle. No text, no letters, no labels.'''

# 희귀 가죽 정면 확정 = armor/leather_rare_belt_blank_2048.jpg (upload 496a6434). ① RARE_LEATHER_FRONT → 붉은 와인색(루비와 겹침) ② 안장 갈색으로(아래) → 채택
RARE_LEATHER_SADDLE='''Edit this image. KEEP everything exactly as it is: the outline shape, size, position and proportions, the molded leather breastplate with its centre seam, overlapping panels, stitching and rivets, the collar with its gold line and round boss, the shoulder straps with their gold line, the belt (the upper band with its steel hexagon ornament and faceted caps, the plain grey lower band with its thin gold lines), the front view, the cute painted game-icon style, the thick dark outline and the dark background.

CHANGE only the colour of the leather: make it a warm, medium SADDLE BROWN, like a well-oiled leather saddle, a little lighter than now and with NO red or wine tint. The collar, straps and upper belt band are a slightly darker brown of the same leather. Keep the soft gloss and highlights.

The lower belt band stays plain calm grey. No gems anywhere. No glow, no sparkle. No text, no letters, no labels.'''
RARE_LEATHER_SIDE='''Two images are attached.
- SHAPE reference: a blue scale armor piece seen from the side, with a round arm hole and a two-band belt that wraps around the body. Use it ONLY for the shape: the outline, size, position, viewing angle, the round arm hole (its place and size), the collar opening and the height and curve of the two belt bands. Do not copy its scales or its blue colour.
- DESIGN reference: the front view of a warm saddle-brown leather armor with stitching, rivets and thin gold lines. Use it for every material, colour and ornament.

Draw the DESIGN armor seen from the side, in exactly the SHAPE of the side-view piece:
- Body, in front of and behind the arm hole: smooth, slightly glossy hardened leather in warm saddle brown, with overlapping leather panels held by neat stitching and small steel rivets. At the front, the centre seam of the breastplate runs down near the front edge; the panels continue round to the back.
- Arm hole: round, dark and empty inside, edged with a thick dark-brown leather rim with a thin gold line and a few small rivets; a stitched leather seam runs from the rim down to the belt.
- Collar: dark-brown leather with a thin gold line; the round leather boss in a gold ring sits at the front, toward the right.
- Belt: UPPER band dark-brown leather; its steel hexagon ornament with a thin gold line sits at the front edge, toward the right, narrow and turning away with the curve. LOWER band: one simple plain band of calm grey, flat, even and matte, with a thin gold line along its top and bottom, wrapping from the back edge to the front edge with no gaps.

Keep the body slim, exactly as wide as the SHAPE reference; nothing sticks out past the outline. One armor piece only. Nothing inside the arm hole. No gems, no glow, no sparkle. No text, no letters, no labels.'''

# 2026-11-29 희귀 가죽 옆모습 고친 것들 (요약: 실제 보낸 문장은 대화 속에 있었고, 여기엔 뜻만 다시 적음)
RARE_LEATHER_SIDE_FIX = """Edit this image. KEEP everything exactly as it is: the side view, outline, size, the round arm hole and its leather rim with rivets, the leather panels and stitching, the colours and the two-band belt.
CHANGE only:
1. Belt UPPER band: remove the small ornament in the middle of the band; the band is plain dark-brown leather there. The steel hexagon ornament stays only at the front edge, turning away with the curve.
2. Collar: draw the collar seen from the side, like the body: a band that turns away from us, not a flat front-facing ring. Tilt it gently, a little lower at the back than at the front, as on the side view of the other armors; the back of the neck must not rise up.
No gems, no glow, no sparkle. No text, no letters, no labels."""

# 2026-11-29 투구: 일반 누비 천 투구 정면 (붙이는 그림: 지금 병사 회색 투구 = 모양, 누비 천 갑옷 정면 = 재질·색). 이 결과를 그대로 확정(띠 두껍게 고치기는 안 함)
HELM_CLOTH_FRONT = """Two images are attached.
- SHAPE reference: a plain grey round helmet with a brim all around. Use it ONLY for the shape: a round dome with a flat brim that sticks out all around the bottom, the size and proportions.
- DESIGN reference: the front view of a padded cloth armor: beige diamond-quilted linen with thick light-brown leather edging and a plain grey band at the bottom. Use it for every material and colour.

Draw ONE helmet seen straight from the FRONT, centred, in the cute painted game-icon style of the DESIGN reference, with the same thick dark outline and the same dark background.
- Dome: soft beige linen with the same diamond quilting and stitching as the armor, gently padded.
- Brim: thick light-brown leather, the same leather as the armor edging, flat and sticking out evenly to the left and right.
- Headband: just above the brim, ONE simple plain band that wraps around the whole helmet from the left edge to the right edge: plain calm grey, flat, even and matte, the same grey as the empty band on the armor. A thin light-brown leather edge along its top and bottom. It is the empty place where a gem will go.
- Top: plain, no ornament, no spike, no crest.

No face, no head, no person, only the empty helmet. No metal, no gold. No gems anywhere. No glow, no sparkle. No text, no letters, no labels."""

# 2026-11-29 투구 방향 전환: 스파르탄식(돔 + 회색 이마 판·볼판 = 보석 자리 + 등급별 볏)
HELM4_SPARTAN_LINEUP = """Two images are attached.
- DESIGN reference: four armors in a row from left to right: beige quilted cloth (common), saddle-brown leather with rivets and steel fittings (rare), white-silver plate with gold trim (epic), navy plate with rich gold filigree (legendary). Use it for every material, colour and level of decoration.
- SOLDIER reference: a cute chibi soldier with a very big round head, seen from the side, facing right, wearing a plain grey helmet. Use this soldier exactly as he is: head, eye, face, body, size, outline and art style.

Draw FOUR copies of this same soldier in one row, each wearing a new helmet that matches the armor above it, in the same order. All seen from the SIDE, facing right, on a dark blue background, in the same cute painted game-icon style with thick dark outlines.

Every helmet has the same basic shape, inspired by a SPARTAN helmet but OPEN-FACED:
- A round dome covering the top of the head down to just above the eye, about as high as the grey helmet.
- A FRAME that follows the outline of a Spartan helmet's T-shaped face opening, but only as narrow bands, with NO solid face plates or cheek plates: a band around the brow just above the eye, a short nose guard that drops down at the very front, and one narrow cheek bar that runs down the side of the head just behind the eye, ending at mid-cheek.
- The frame bands are plain calm grey, flat, smooth and matte on every helmet, with a thin edge in that tier's trim. This grey frame is the same on all four.
- The face, the eye and the cheek stay fully visible between the bars.

Per helmet:
1. Common: beige quilted linen dome, thin stitched light-brown leather edges on the frame. No crest.
2. Rare: hardened saddle-brown leather dome with rivets, thin steel edges on the frame, a short stiff leather crest on top.
3. Epic: white-silver steel dome, thin gold edges on the frame, a white horsehair plume on top.
4. Legendary: navy dome with gold filigree, ornate gold edges on the frame, a tall white-and-gold plume or small gold wings on top.
Each helmet is a little more decorated than the one before it. No red anywhere.

No gems anywhere, no shine or glow on the grey frame. No text, no letters, no labels."""
HELM4_WIDEN_CHEEK = """Edit this image. KEEP everything exactly as it is: the four soldiers, their heads, eyes, faces, bodies, positions and sizes, the domes, the crests and plumes, the colours, the outlines, the background and the art style.
CHANGE only three things:
1. On all four helmets, make the grey cheek bar about TWICE as wide, widening toward the BACK of the head, not toward the face. Its front edge starts just behind the eye and curves down and back toward the jaw, like the side of a Spartan helmet. The skin in front of and below the eye, the front of the cheek and the mouth area stay bare and visible. It stays the same plain calm grey, flat, smooth and matte, with the same thin trim edge, one continuous grey surface with the grey brow plate.
2. Remove the round hinge disc where the brow plate and the cheek bar meet; the grey simply continues there.
3. On the first helmet (beige quilted cloth), add a quilted linen neck guard at the back that covers the back of the head down to the neck, with a thin stitched light-brown leather edge.
No gems, no shine or glow on the grey areas. No text, no letters, no labels."""
HELM_LEGEND_ISOLATE = """Remove the first three soldiers on the left (the cloth helmet, the brown leather helmet and the silver helmet). Keep ONLY the fourth soldier on the right, with the navy and gold helmet, the white plume and the gold wing, exactly as he is, and move him to the centre of the image. Fill everything else with the same dark blue background.
Where his helmet was hidden behind the other soldier, complete it: the back of the navy dome with gold filigree, and a SHORT rounded navy neck guard with a gold edge that only covers the back of the head and ends at the height of his eyes, well above the shoulders.
Do not change anything else.
No text, no letters, no labels."""
HELM_LEGEND_NECK_RIM = """At the bottom of the navy neck guard, around the soldier's neck at shoulder height, the guard flares out into a wide rim with a gold edge that sticks out on both sides of the neck, at the back and under the chin at the front.
Remove ONLY this flared bottom rim. The neck guard now ends at the bottom of the soldier's round head, following the curve of the head, with the same gold edge along its new bottom. The back of the head stays covered by the navy neck guard. Below it, show the soldier's grey body and the dark blue background.
Do not change anything else.
No text, no letters, no labels."""
HELM_LEGEND_NECK_FILIGREE = """On the navy neck guard at the back of the helmet, add elegant gold filigree scrolls, the same style as the gold filigree on the dome, painted flat on its surface and staying inside its outline. No part of the pattern sticks out of the neck guard.
Do not change anything else: the soldier, the face, the eyes, the grey cheek plate (it stays plain grey), the shapes and sizes of all helmet parts, the plume, the wing, the colours, the outline and the background stay exactly the same.
No gems, no glow. No text, no letters, no labels."""
HELM_LEGEND_ONLY_SIDE = """Remove the soldier completely: his face, eyes, skin, head and grey body. Keep ONLY the helmet, exactly as it is, in the same place and size: the navy dome with gold filigree, the white plume, the gold wing, the brow plate, the gold disc, the plain grey cheek plate, the navy neck guard with its gold filigree, and all the gold edges.
Where the face was visible, show the dark empty inside of the helmet. Fill everything around the helmet with the same dark blue background.
No gems, no glow. No text, no letters, no labels."""
HELM_LEGEND_FRONT = """This image shows a helmet from the side. Draw the SAME helmet seen straight from the FRONT, centred, in the same cute painted game-icon style, the same thick dark outline and the same dark blue background.
- Same materials and colours: navy dome with gold filigree, gold edges, the navy brow plate with its gold edge at the front, the gold disc on each side of the brow band, the white plume standing up in the middle of the top with the small gold wing at its base.
- Two plain grey cheek plates, one on the left and one on the right, flat, smooth and matte, each with the same thin gold edge. They are SHORT and curve INWARD toward the chin, fitting close to the face. Between them the face opening is dark and empty.
- The navy neck guard with gold filigree is just visible behind the cheek plates on both sides, short and fitting close.
- Low wide dome like the side view, the same proportions.
No face, no head, no person, only the empty helmet. No gems, no glow. No text, no letters, no labels."""
HELM_LEGEND_FRONT_CREST = """Change ONLY the plume and the gold wing ornament on top of this helmet so they match the side view of the same helmet:
- The white plume is a TALL crest: seen from the front it is a narrow, tall fan of white feathers standing straight up in the middle of the top, about as tall as the dome itself.
- The gold wing ornament is SMALL and sits at the base of the plume, in front of it: a pair of small gold wings close together, rising upward and spreading only slightly apart in a narrow V shape. The wings stay within the width of the plume base and do not spread out to the sides of the helmet.
Do not change anything else: the dome, the gold filigree, the brow plate, the gold discs, the grey cheek plates, the neck guard, the colours, the outline, the size, the position and the background stay exactly the same.
No gems, no glow. No text, no letters, no labels."""
HELM_LEGEND_FRONT_PLUME_LOWER = """Make ONLY the white plume on top of the helmet SHORTER: about half of its current height, so its top is a little above the tips of the small gold wings. Keep it a narrow tall fan of white feathers standing straight up in the middle, with the same feathers and colour.
Do not change anything else: the small gold wings, the dome, the gold filigree, the brow plate, the gold discs, the grey cheek plates, the neck guard, the colours, the outline, the size, the position and the background stay exactly the same.
No gems, no glow. No text, no letters, no labels."""
HELM_LEGEND_SIDE_CLEAN = """Keep this helmet exactly as it is: the same shape, size, position, colours, the navy dome with gold filigree, the gold disc, the brow plate, the plain grey cheek plate, the short navy neck guard with its gold filigree, all the gold edges, the small gold wing, and the dark blue background.
Change ONLY the white plume: make it SHORTER, about three quarters of its current height, so it rises less above the dome. Keep the same white feathers sweeping back.
Also clean up the drawing: every outline and gold edge smooth and continuous, the background one even dark blue.
No gems, no glow. No text, no letters, no labels."""
HELM_LEGEND_FRONT_CLEAN = """Clean up and adjust this helmet:
1. Make the white plume SHORTER: its top ends at the same height as the tips of the two small gold wings, not above them. Keep the same white feathers, standing straight up in the middle.
2. Redraw the gold rims around the two cheek plates cleanly: each rim is one smooth, even, raised gold edge that follows the outline of its plate all the way around, the same width everywhere and the same gold as the other gold trims on the helmet. The inside of each cheek plate stays plain light grey, flat and matte, with no pattern.
Do not change anything else: the dome, the gold filigree, the brow plate, the gold discs, the wings, the neck guard, the colours, the outline, the size, the position and the background stay exactly the same.
No gems, no glow. No text, no letters, no labels."""
HELM_LEGEND_SIDE_RIM = """Clean up this helmet: redraw the gold rim around the grey cheek plate cleanly. The rim is one smooth, even, raised gold edge that follows the outline of the plate all the way around, the same width everywhere and the same gold as the other gold trims on the helmet. The inside of the cheek plate stays plain light grey, flat and matte, with no pattern.
Do not change anything else: the dome, the plume, the wing, the gold filigree, the brow plate, the gold disc, the neck guard, the colours, the outline, the size, the position and the background stay exactly the same.
No gems, no glow. No text, no letters, no labels."""
HELM_LEGEND_FRONT_OPEN_CHIN = """Remove the navy band with the gold edge and gold filigree that runs across the bottom of the helmet, between and below the two grey cheek plates, under the face opening. The helmet is OPEN under the chin: the dark empty face opening continues down to the bottom edge of the helmet between the two cheek plates. The two cheek plates end separately at the bottom, each with its own gold rim.
The navy neck guard with its gold filigree stays only at the sides, behind the cheek plates.
Do not change anything else: the plume, the wings, the dome, the gold filigree, the brow plate, the gold discs, the cheek plates and their gold rims, the colours, the outline and the background stay exactly the same.
No gems, no glow. No text, no letters, no labels."""
HELM_LEGEND_SIDE_NARROW_CLEAN = """Keep this helmet exactly as it is: the same shape and size of every part, including the NARROW grey cheek plate, the large dark face opening, the WIDE neck guard that reaches far back, the dome, the plume, the wing, the gold filigree, the brow plate, the gold disc, the colours, the position and the dark blue background.
Only clean up the drawing: the cheek plate gets one smooth, even gold rim all around, including along its front edge, with a clean dark outline. The dark face opening is one smooth dark area. The back edge of the neck guard is one smooth curve with its gold edge, and its gold filigree looks natural, not stretched. Remove any rough edges, stray lines or leftover bits.
No gems, no glow. No text, no letters, no labels."""
