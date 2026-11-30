# 허리띠만 보석인 전설 갑옷의 임시 옆모습 조각 (2026-11-28). Leonardo 에서 옆모습을 받기 전에 병사에게 입혀 보기 위한 것이자, 옆모습을 요청할 때 붙일 참고 그림.
# 금 테두리 임시 조각(make_legend_side_temp.py 의 결과)에서 ① 가슴판 자리에 정면 그림의 가슴판(어두운 푸른 강철 + 금 덩굴)을 옮겨 칠하고(정면 왼쪽 반 → 앞, 오른쪽 반 → 등. 보석 색을 옮기던 것과 같은 자리 계산)
# ② 허리띠의 금 띠를 연회색 빈 띠(보석 자리)로 바꾼다.
# 사용: WID=n_short SILFIT=0 python3 make_legend_belt_side_temp.py <금 테두리 옆모습 조각 2048> <가슴판이 영역인 옛 전설 틀.json> <그 틀의 판 영역 그림 2048> <옛 전설 정면 2048> <새 정면 2048> <out.png>
import sys, cv2, io, base64, json, os
SRC_, FJ_, REG_, OLDF_, NEWF_, OUT_ = sys.argv[1:7]; sys.argv = [sys.argv[0], SRC_, '/tmp/x.gif', '/tmp/x.jpg']
exec(open('armor_side_assemble.py', encoding='utf8').read().split('tail=tail.replace')[0])
from armor_side_map import side_map
pm, sx, sy, rel, M = side_map(P, hx, hy, hr, FJ_, seam=.23)
dec = lambda u, m: np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(m))
FM = dec(M['ids'], 'L') == 1; fy, fx = np.where(FM); c0, c1, r0, r1 = fx.min(), fx.max(), fy.min(), fy.max()                       # 틀(캔버스) 안의 판
RG = cv2.imread(REG_, cv2.IMREAD_UNCHANGED); RG = (RG if RG.ndim == 2 else RG[..., :3].max(2)) > 0; iy, ix = np.where(RG); i0, i1, j0, j1 = ix.min(), ix.max(), iy.min(), iy.max()   # 옛 정면 그림 안의 판
def bbox(p):
    a = cv2.imread(p); b = a[8:40, 8:40].reshape(-1, 3).mean(0); f = np.abs(a.astype(int) - b).sum(2) > 52; l, n = ndi.label(f); f = l == (np.bincount(l.ravel())[1:].argmax() + 1); y, x = np.where(f); return a, x.min(), x.max(), y.min(), y.max()
_, ox0, ox1, oy0, oy1 = bbox(OLDF_); NF, nx0, nx1, ny0, ny1 = bbox(NEWF_)
syc = r0 + (sy - r0) * .80                                                                    # 판 아래쪽(왕관·날개가 덮는 곳)은 쓰지 않음
xo = i0 + (sx - c0) / (c1 - c0) * (i1 - i0); yo = j0 + (syc - r0) / (r1 - r0) * (j1 - j0)      # 캔버스 → 옛 정면 그림
xn = nx0 + (xo - ox0) / (ox1 - ox0) * (nx1 - nx0); yn = ny0 + (yo - oy0) / (oy1 - oy0) * (ny1 - ny0)   # 옛 정면 → 새 정면(갑옷의 상자를 맞춤)
tex = cv2.remap(NF, xn.astype(np.float32), yn.astype(np.float32), cv2.INTER_LINEAR)
full = cv2.imread(SRC_)
m0 = np.abs(full[..., ::-1].astype(int) - full[8:40, 8:40, ::-1].reshape(-1, 3).mean(0)).sum(2) > 60; m0 = ndi.binary_opening(m0, iterations=2); lab, n = ndi.label(m0)
m0 = ndi.binary_erosion(ndi.binary_fill_holes(lab == (1 + np.argmax(ndi.sum(m0, lab, range(1, n + 1))))), iterations=1); ys, xs = np.where(m0); Y0, X0 = ys.min() - 2, xs.min() - 2
a = np.asarray(P.convert('RGB'))[..., ::-1].copy().astype(np.float32); al = np.asarray(P.split()[3]) > 128; H, W = a.shape[:2]; assert (H, W) == (ys.max() + 3 - Y0, xs.max() + 3 - X0), 'run with SILFIT=0'
pl = pm > .5; sh = np.clip(rel, .78, 1.08)[..., None]
# 바탕색 보정(BLUE, DARK): 정면의 강철 바탕은 색상 236도(남보라 쪽)라, 작고 밝아지는 병사 위에서는 보라색으로 보임 → 금이 아닌 바탕만 색상을 파랑 쪽으로 돌리고 조금 어둡게
import os
BLUE = float(os.environ.get('BLUE', 16)); DARK = float(os.environ.get('DARK', .86))
th_ = cv2.cvtColor(tex, cv2.COLOR_BGR2HSV).astype(np.float32); steel = (th_[..., 0] > 95) & (th_[..., 0] < 150)
th_[..., 0][steel] = np.clip(th_[..., 0][steel] - BLUE / 2, 100, 118); th_[..., 1][steel] = np.clip(th_[..., 1][steel] * 1.15 + 10, 0, 255); th_[..., 2][steel] = th_[..., 2][steel] * DARK
tex = cv2.cvtColor(np.clip(th_, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR)
a[pl] = np.clip(tex.astype(np.float32) * sh, 0, 255)[pl]
hsv = cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
YY = np.arange(H)[:, None] * np.ones((1, W)); belt = al & ~pl & (h > 12) & (h < 34) & (s > 70) & (v > 95) & (YY > H * .855)
bx = np.where(belt.any(0))[0]; top = np.array([np.where(belt[:, x])[0].min() for x in bx], float); bot = np.array([np.where(belt[:, x])[0].max() for x in bx], float)     # 띠 안의 장식 선(옛 허리띠 장식의 윤곽)까지 메워 한 줄로 이어진 띠로: 열마다 띠의 위 끝과 아래 끝 사이를 채움
XA = np.arange(W)
def fit(v, lo):                                                                                   # 가운데 장식 자리는 위·아래 끝이 튀므로, 넓은 중앙값으로 거른 뒤 2차 곡선으로 맞춤
    v = ndi.median_filter(v, 301, mode='nearest'); c = np.polyfit(bx, v, 2); r = v - np.polyval(c, bx); ok = (r > -6) & (r < 6) if lo is None else np.ones(len(v), bool); return np.polyval(np.polyfit(bx[ok], v[ok], 2), XA)[None, :]
T_ = fit(top, None); B_ = fit(bot, None); T_ = T_ - (B_ - T_) * float(os.environ.get('BELT_UP', 0))      # BELT_UP: 띠의 위 끝을 띠 두께의 몇 배만큼 올림(병사에게서 보석 색이 더 보이게 굵게. 옆모습을 요청하는 참고 그림에서 .3)
ALF = ndi.binary_fill_holes(ndi.binary_closing(np.pad(al, 20), iterations=14)[20:-20, 20:-20] | al)
belt = (YY >= T_) & (YY <= B_) & ndi.binary_erosion(ALF, iterations=6)        # 조각을 오릴 때 배경색과 비슷한 어두운 선이 구멍으로 빠져 있으므로 메운 윤곽을 씀
belt = ndi.binary_erosion(belt, iterations=3); d = ndi.distance_transform_edt(belt); h[belt] = 118; s[belt] = 12; v[belt] = (150 + 55 * np.clip(d / 9, 0, 1))[belt]
edge = ndi.binary_dilation(belt, iterations=4) & ~belt & ALF; v[edge] = np.minimum(v[edge], 60); s[edge] = 80; h[edge] = 125                    # 띠 둘레의 어두운 윤곽선
o = cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR); wm = al | belt | edge; full[Y0:Y0 + H, X0:X0 + W][wm] = o[wm]; cv2.imwrite(OUT_, full); print('plate px', int(pl.sum()), 'belt px', int(belt.sum()), '->', OUT_)
