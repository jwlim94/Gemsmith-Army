# 갑옷을 다시 시작하며 쓴 프롬프트 (2026-11-27 ~ 28). 붙인 그림은 각 프롬프트 첫 줄에 적음
THREE='''[붙인 그림 2장] ① 빈 비늘 갑옷(armor/pixbypix-armor-blank-scale-1024.jpg) ② 영웅 루비 기사 검(armor/pixbypix-gem-look-reference-epic-ruby-sword.png)

Three versions of the same piece of body armour, side by side in one row, evenly spaced, each shown alone from the front, on a plain dark charcoal background. Front view, each one perfectly symmetrical. No body inside, no arms, no head, no mannequin.

THE ARMOUR is the one in the first reference image: the same short, chunky, sleeveless, bell-shaped cuirass with the same steel collar with a gold edge, the same steel rims with rivets around the armholes, the same steel belt with gold caps, the same row of steel plates at the bottom, the same drawing style and bold dark outline. In the first reference image the gem areas are still blank grey. Here, rubies have been set into the armour.

THE RUBY looks like the ruby in the second reference image: deep, rich red, cut into long sharp facets with crisp bright edges and white reflections, glossy and precious. Take only the look of the ruby from the second reference image; do not draw swords.

Each of the three versions sets the ruby into the armour in a different way:

1. Gem scales: the whole chest is covered in overlapping scales, and every scale is its own cut ruby with its own facets and its own small highlight. The scales stay clearly readable as scales.

2. Crystal breastplate: the whole chest is one large, single, continuous ruby plate, cut like one huge gemstone with big facets spreading across it, held in the steel frame of the armour. No scales.

3. Jewelled steel: the chest is polished steel scales, and set into it are several large rubies in gold settings: one very large ruby in the centre of the chest and four smaller ones around it.

In all three, the round cabochon in the collar and the slot in the belt are also ruby. The steel is clearly darker and greyer than the rubies. The gold stays gold.

No glow around the armour, no sparkles, no light rays, no characters, no hands, no text, no letters, no numbers, no labels, no scenery.'''
TIERS1='''[붙인 그림 1장] 2번(큰 결정판)에 굴곡을 코드로 얹은 갑옷을 2x2 로 놓은 것(armor/pixbypix-armor-crystal-plate-relief-4tiers-reference-1024.png)

Edit this image. Do not redraw it differently. KEEP all four armors exactly as they are: same shape, size, position, silver steel frame, gold trim, belt, and dark background. KEEP the faint scale pattern that shows through the crystal, like scales seen under red glass. CHANGE only the quality of the red crystal chest plate and the red skirt plates, so the four armors show four quality tiers of the same ruby.

Top left - COMMON: dull, cloudy, opaque dark red stone. Rough surface, only 3 or 4 big flat facets. No shine, no sparkle.
Top right - RARE: clearer, brighter red. More facets, soft highlights on the edges.
Bottom left - EPIC: deep clear ruby. Many sharp crisp facets, strong white highlights, a faint glow inside.
Bottom right - LEGENDARY: flawless brilliant ruby. Intricate star-shaped facet cut, bright light radiating from the centre, small white sparkles, soft red glow spilling onto the gold rims.

Each tier must look clearly better than the one before at a glance, even at small size. Same painted game-icon style. No text, no labels, no extra objects.'''
CHIBI='''[붙인 그림 1장] 위 결과의 영웅 갑옷을 세로 0.66 으로 눌러 짧고 통통하게 만든 것(armor/pixbypix-armor-chibi-proportion-reference-1024.png)

Edit this image. KEEP the short, wide, round proportions exactly: do not make it taller or slimmer. KEEP the big red crystal chest plate with the faint scale pattern showing through it.

CHANGE the style to a cute chibi game icon that fits a small round cartoon soldier: soft rounded corners, fewer and bigger shapes, a thinner steel frame with only a few big rivets, bigger and fewer scales, a simpler belt. Brighter, friendlier ruby red, less dark shading. Clean thick outline. Still a polished painted game icon, not flat.

One armor only, centred, same dark background. No text, no labels.'''
NOFEET='''[붙인 그림 1장] 위 결과에서 발과 바지를 코드로 지운 것(armor/pixbypix-armor-chibi-no-feet-1024.png)

Edit this image. Do not redraw it differently. KEEP everything exactly as it is: shape, size, proportions, the red crystal with the scale pattern, the steel frame, the belt, the colours.

CHANGE only the bottom edge under the belt: make it a clean, smooth, finished edge with the same thick dark outline as the rest. Nothing below the belt: no legs, no feet, no trousers, no skirt, no ground shadow. The armor floats alone on the same dark background. No text, no labels.'''
TIERS2='''[붙인 그림 1장] 귀여운 비율 갑옷을 2x2 로 놓은 것(armor/pixbypix-armor-chibi-4tiers-reference-1024.png)

Edit this image. Do not redraw it differently. KEEP all four armors exactly as they are: same shape, size, position, steel frame, gold trim, belt, and dark background. KEEP the faint scale pattern showing through the crystal in all four. CHANGE only the quality of the red crystal, so the four armors show four quality tiers of the same ruby.

Top left - COMMON: rough, opaque, dull dark red stone. Uneven chipped surface. No shine at all.
Top right - RARE: half-polished, milky, cloudy ruby. Only 5 or 6 large flat facets. Soft satin sheen, no bright white highlights, no glow.
Bottom left - EPIC: clear deep ruby. Many sharp crisp facets, bright white highlights, a faint glow inside.
Bottom right - LEGENDARY: flawless brilliant ruby. Star-shaped facet cut, bright light radiating from the centre, small white sparkles, soft red glow around the armor.

Each tier must look clearly better than the one before at a glance. Do not write any words or letters anywhere: no labels, no text on the belts. Same cute painted game-icon style.'''
RAREFIX='''[붙인 그림 1장] 위 결과 그림 그대로(armor/armor_chibi_4tiers_1024_v1.jpg). 아직 안 돌림

Edit this image. Do not redraw it differently. KEEP the top-left, bottom-left and bottom-right armors exactly as they are. CHANGE only the crystal of the top-right armor.

Top-right crystal: the SAME ruby red colour as the bottom-left armor, but lower quality: frosted, cloudy, translucent red, like frosted red glass. Only 5 or 6 large flat facets. Soft dull sheen, no bright white highlights, no sparkles, no glow. It must be clearly red: not pink, not white, not pale.

It should look better than the rough stone on the top-left and worse than the clear gem on the bottom-left. Remove all words and letters from the image.'''
PARTS='''[붙인 그림 1장] 살짝(24도) 돌린 몸통 + 회색 어깨 덮개(armor/pixbypix-armor-soldier-parts-reference-1024.png). 돌리지 않음: 사용자의 지적("팔이 나오는 곳이 갑옷의 팔 구멍이어야 한다")으로 옆모습 방식으로 바꿈

Edit this image. Do not redraw it differently. KEEP the shape, size, position and viewing angle of both pieces exactly. CHANGE only the rendering: redraw them as clean, polished, cute game-icon art with a smooth thick dark outline.

Left piece - body armor for a small cartoon soldier, seen slightly from the side, facing right: a big red crystal chest plate with a faint scale pattern showing through it, a steel collar with gold trim at the top, a steel belt with a gold buckle at the bottom, and a plain steel back plate with a few rivets along the left edge. No shoulder straps, no sleeves.

Right piece - one round steel shoulder cap in the same style as the armor: polished steel dome, gold rim along the bottom edge, two rivets.

Two separate pieces that do not touch. Armor pieces only: no body, no head, no arms, no legs, no feet. Same dark background. No text, no labels.'''
SIDE='''[붙인 그림 1장] 병사 몸통 조각의 윤곽에 정면 갑옷을 옆으로 돌려 채우고 팔 회전축 자리에 팔 구멍을 그린 것(armor/pixbypix-armor-soldier-side-reference-1024.png)

Edit this image. Do not redraw it differently. KEEP the outline shape, size, position and viewing angle exactly. KEEP the round arm hole with its steel ring exactly where it is and at the same size. CHANGE only the rendering: redraw it as clean, polished, cute game-icon art with a smooth thick dark outline.

It is body armor for a small cartoon soldier, seen from the side, facing right. Front plate and back plate joined together: red crystal all around the body with a faint scale pattern showing through it. A round arm hole in the middle with a riveted steel ring, dark and empty inside. A thin steel seam strip from the arm hole down to the belt. A steel collar with gold trim at the top, its jewel toward the right. A steel belt at the bottom with its gold buckle toward the right.

One armor piece only: no body, no head, no arms, no legs. Same dark background. No text, no labels.'''
SMALLHOLE='''[붙인 그림 1장] 팔 구멍을 코드로 2/3 로 줄인 것(armor/pixbypix-armor-side-small-hole-reference-1024.png). 돌리지 않음: 사용자가 "구멍은 그대로 두고 살색 어깨로 채우기"를 고름

Edit this image. Do not redraw it differently. KEEP everything exactly as it is: the outline shape, size and position, the small round arm hole with its steel ring at the same size and place, the steel seam strip, the collar, the belt, the colours.

CHANGE only the blurry, smeared red area around the steel ring: redraw it as clean red crystal with the same faint scale pattern as the rest of the armor, so the whole body looks sharp and consistent. Do not make the arm hole bigger.

One armor piece only. Same dark background. No text, no labels.'''
BLANK='''[붙인 그림 1장] 정면 갑옷의 붉은 결정을 회색으로, 허리띠 보석을 금으로 바꾼 것(armor/pixbypix-armor-chibi-blank-reference-1024.png). 다음에 돌릴 것

Edit this image. Do not redraw it differently. KEEP everything exactly as it is: the outline shape, size and position, the steel collar with gold trim, the steel straps with rivets, the steel belt with its plain gold centre bar, the dark background.

CHANGE only the grey chest area between the collar, the straps and the belt: redraw it as an EMPTY, BLANK plate of plain steel scale armor with no gem in it. Rows of large rounded overlapping scales in a flat light grey. The lines between the scales are thin mid-grey lines and soft mid-grey shadows, never black. No crystal, no facets, no red, no colour, no sparkles, no shine: a matte, pale, unfinished-looking plate that is clearly lighter and flatter than the polished steel frame around it.

The gold bar in the belt stays plain gold, with no gem. One armor only. No text, no labels.'''
SIDE2='''[붙인 그림 1장] 받아 온 옆모습 조각 그대로(armor/armor_chibi_side_1024_v1.jpg). 다음에 돌릴 것

Edit this image. Do not redraw it differently. KEEP everything exactly as it is: the outline, the size, the red crystal with the scale pattern, the round arm hole with its steel ring, the seam strip, the collar.

CHANGE only the belt: the red gem bar in the belt becomes a plain gold bar with no gem. Nothing else changes. No text, no labels.'''
