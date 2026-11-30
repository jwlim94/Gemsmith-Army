# 빈판(보석 자리가 무늬 없는 회색 판) 정면 그림에서 회색 판을 찾아 보석 자리로 삼는다 (2026-11-28 밤). 빈판이 곧 세공 화면의 빈 틀.
# 사용: python3 make_blank_belt_regions.py <빈판 정면 2048> <out_prep.png>   → out_prep.png(빈 틀 = 원본 그대로, 배경만 한 색), out_prep_regions.png, out_prep_check.jpg
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, out = sys.argv[1:3]; im = cv2.imread(src); H, W = im.shape[:2]; S = W / 2048
bgc = im[8:40, 8:40].reshape(-1, 3).mean(0); fg = np.abs(im.astype(int) - bgc).sum(2) > 52; lab, n = ndi.label(fg); fg = ndi.binary_fill_holes(lab == (np.bincount(lab.ravel())[1:].argmax() + 1))
ys, xs = np.where(fg); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
import os; SMAX = int(os.environ.get('SMAX', 60)); VMIN = int(os.environ.get('VMIN', 120))
grey = fg & (s < SMAX) & (v > VMIN) & (v < 245) & ~((h < 40) & (s > 22))   # 베이지·갈색(주황 색상)은 뺌.  천 갑옷의 회색 띠는 양 끝이 어둡고 푸른빛이라 SMAX=80 VMIN=85; grey[:int(y0 + (y1 - y0) * .70)] = False                       # 허리띠 높이의 회색(금·남색이 아닌 것)
grey = ndi.binary_opening(grey, iterations=int(3 * S)); grey = ndi.binary_fill_holes(ndi.binary_closing(grey, iterations=int(4 * S)))
lab, n = ndi.label(grey); sz = ndi.sum(grey, lab, range(1, n + 1)); m = np.isin(lab, [i + 1 for i in range(n) if sz[i] > sz.max() * .15])
gold = ndi.binary_opening((h > 11) & (h < 36) & (s > 70) & (v > 100), iterations=int(2 * S)); lab, n = ndi.label(ndi.binary_dilation(m, iterations=int(8 * S))); m2 = np.zeros_like(m)
for i in range(1, n + 1):                                                                           # 토막마다 볼록 껍질 → 음영진 가장자리까지, 금 테는 뺌
    hull = cv2.convexHull(np.argwhere((lab == i) & m)[:, ::-1].astype(np.int32)); t = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(t, hull, 1)
    m2 |= ndi.binary_dilation(t > 0, iterations=int(10 * S)) & ~gold & fg & (s < 90) & (v > 70) & ~((h < 40) & (s > 22))
m = ndi.binary_opening(ndi.binary_fill_holes(m2), iterations=int(2 * S)); m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2 * S) > .5
if os.environ.get('MODE') == 'gold':                                                       # 희귀 비늘(2026-11-28 밤): 띠 회색이 강철과 너무 비슷해 색으로 못 찾음 → 아래 띠 위아래의 가는 금 줄 사이를 열마다 잡음
    GY0, GY1 = int(os.environ.get('GY0', 1400)), int(os.environ.get('GY1', 1580))
    gold_ = (h > 12) & (h < 38) & (s > 50) & (v > 110); m = np.zeros((H, W), bool); tops, bots, cols = [], [], []
    for x in range(x0, x1 + 1):
        g = np.where(gold_[GY0:GY1, x])[0]
        if len(g) < 4: continue
        runs = np.split(g, np.where(np.diff(g) > 3)[0] + 1)
        if len(runs) < 2: continue
        tops.append(runs[0][-1] + GY0); bots.append(runs[-1][0] + GY0); cols.append(x)
    cols = np.array(cols); T_ = ndi.median_filter(np.array(tops, float), 41); B_ = ndi.median_filter(np.array(bots, float), 41)
    ok = (B_ - T_) > 20 * S; cols, T_, B_ = cols[ok], T_[ok], B_[ok]
    XA = np.arange(x0, x1 + 1); TT = np.interp(XA, cols, T_); BB = np.interp(XA, cols, B_)       # 금 줄이 흐린 양 끝은 가까운 값으로 이어 갑옷 가장자리까지
    for x, t, b_ in zip(XA, TT, BB): m[int(t + 3 * S):int(b_ - 2 * S), x] = True
    m = ndi.binary_opening(m, iterations=int(2 * S)) & ndi.binary_erosion(fg, iterations=int(10 * S)) & ~gold_
    lab, n = ndi.label(m); sz = ndi.sum(m, lab, range(1, n + 1)); m = lab == (1 + int(np.argmax(sz)))
lab, n = ndi.label(m); print('회색 판', n, [tuple(int(t) for t in (np.where(lab == i)[1].min(), np.where(lab == i)[1].max(), np.where(lab == i)[0].min(), np.where(lab == i)[0].max())) for i in range(1, n + 1)], '갑옷의', round(100 * m.sum() / fg.sum(), 1), '%')
b = im.copy()
# 빈 띠 색 통일(2026-11-28 밤): 갑옷마다 회색 띠의 밝기가 달라 → 같은 표준 회색(밝기 중앙값 176, 채도 12, 색상 115)으로 바꾸고 명암만 남김. 끄려면 STD_GREY=0
if os.environ.get('STD_GREY', '1') == '1':
    hv = cv2.cvtColor(b, cv2.COLOR_BGR2HSV).astype(np.float32); kk = 176 / max(1, np.median(hv[..., 2][m])); hv[..., 2][m] = np.clip(hv[..., 2][m] * kk, 0, 240); hv[..., 1][m] = 12; hv[..., 0][m] = 115
    b = cv2.cvtColor(hv.astype(np.uint8), cv2.COLOR_HSV2BGR)
b[~ndi.binary_dilation(fg, iterations=int(14 * S))] = bgc.round().astype(np.uint8); cv2.imwrite(out, b); cv2.imwrite(out.replace('.png', '_regions.png'), m.astype(np.uint8))
c = im.copy(); c[m] = (c[m] * .4 + np.array([255, 255, 40]) * .6).astype(np.uint8); cv2.imwrite(out.replace('.png', '_check.jpg'), cv2.resize(c[y0 - 20:y1 + 20, x0 - 20:x1 + 20], None, fx=.6, fy=.6))
