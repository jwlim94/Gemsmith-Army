# 전설 갑옷의 임시 옆모습 조각 (2026-11-28): 레오나르도에서 전설 옆모습을 받기 전에 병사에게 입혀 보기 위한 것이자, 그 옆모습을 요청할 때 붙일 참고 그림.
# 영웅 비늘 갑옷의 옆모습 빈 조각에서 ① 판의 비늘 선을 지워 매끈한 판으로 ② 강철(목 고리, 팔 구멍 고리와 이음 띠, 허리띠, 보석)을 금으로 바꾼다. 윤곽과 팔 구멍 자리는 그대로(47.6%).
# 판 자리는 병사용 자료를 만들 때와 같은 코드(armor_side_map.side_map)로 찾는다.
# 사용: WID=n_short SILFIT=0 python3 make_legend_side_temp.py <영웅 옆모습 빈 조각 2048> <영웅 정면 틀.json> <out.png>
import sys, cv2
SRC_, FJ_, OUT_ = sys.argv[1:4]; sys.argv = [sys.argv[0], SRC_, '/tmp/x.gif', '/tmp/x.jpg']
exec(open('armor_side_assemble.py', encoding='utf8').read().split('tail=tail.replace')[0])
from armor_side_map import side_map
pm, sx, sy, rel, M = side_map(P, hx, hy, hr, FJ_, seam=.23)
full = cv2.imread(SRC_); bgc = full[8:40, 8:40].reshape(-1, 3).mean(0)
m0 = np.abs(full[..., ::-1].astype(int) - full[8:40, 8:40, ::-1].reshape(-1, 3).mean(0)).sum(2) > 60; m0 = ndi.binary_opening(m0, iterations=2); lab, n = ndi.label(m0)   # armor_side_assemble.cut 과 같은 방법
m0 = ndi.binary_erosion(ndi.binary_fill_holes(lab == (1 + np.argmax(ndi.sum(m0, lab, range(1, n + 1))))), iterations=1); ys, xs = np.where(m0); Y0, X0 = ys.min() - 2, xs.min() - 2
a = np.asarray(P.convert('RGB'))[..., ::-1].copy(); al = np.asarray(P.split()[3]) > 128; assert a.shape[:2] == (ys.max() + 3 - Y0, xs.max() + 3 - X0), 'piece was resampled: run with SILFIT=0'
H, W = a.shape[:2]; hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(np.float32); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
pl = pm > .5
D_ = np.hypot(np.arange(W)[None, :] - hx, np.arange(H)[:, None] - hy); XX_ = np.abs(np.arange(W)[None, :] - hx) * np.ones((H, 1)); YY_ = np.arange(H)[:, None] * np.ones((1, W))
pl = pl | (ndi.binary_dilation(pl, iterations=16) & al & (s < 50) & (v > 48) & (D_ > hr * 1.42) & ~((XX_ < hr * .32) & (YY_ > hy)) & (YY_ < H * .84))   # 판 가장자리에 남은 비늘 선도 판으로
m = ndi.binary_erosion(pl, iterations=3).astype(np.float32); sg = W * .05
for c in (1, 2):
    b = cv2.GaussianBlur(hsv[..., c] * m, (0, 0), sg) / np.maximum(cv2.GaussianBlur(m, (0, 0), sg), 1e-3); hsv[..., c][pl] = b[pl]
h[pl] = 118; s[pl] = 12
yy = np.arange(H)[:, None] * np.ones((1, W)); by = H * .84
steel = al & ~pl & (h > 92) & (h < 170) & (((v > 82) & (yy < by)) | ((v > 66) & (yy >= by)))
t = np.clip((v - 70) / 150, 0, 1); h[steel] = 23; s[steel] = (205 - 120 * t)[steel]; v[steel] = (135 + 118 * t)[steel]
o = cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR)
full[Y0:Y0 + H, X0:X0 + W][al] = o[al]; cv2.imwrite(OUT_, full); print('plate px', int(pl.sum()), 'gold px', int(steel.sum()), '->', OUT_)
