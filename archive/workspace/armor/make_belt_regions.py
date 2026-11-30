# 허리띠만 보석인 갑옷(2026-11-28 결정)의 보석 자리를 만든다. 받아 온 그림은 허리띠에 붉은 보석 띠가 그려져 있음 → 그 붉은 자리를 찾아 영역으로 삼고, 빈 틀에서는 연회색 빈 띠로 바꾼다.
# 사용: python3 make_belt_regions.py <허리띠에 붉은 띠가 있는 정면 그림> <out_prep.png>     → out_prep.png(빈 틀), out_prep_regions.png(1 = 보석 자리), out_prep_check.jpg
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, out = sys.argv[1:3]; im = cv2.imread(src); H, W = im.shape[:2]; S = W / 2048
bgc = im[8:40, 8:40].reshape(-1, 3).mean(0); fg = np.abs(im.astype(int) - bgc).sum(2) > 52; lab, n = ndi.label(fg); fg = ndi.binary_fill_holes(lab == (np.bincount(lab.ravel())[1:].argmax() + 1))
ys, xs = np.where(fg); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
red = ((h < 9) | (h > 164)) & (s > 95) & (v > 45) & fg; red[:int(y0 + (y1 - y0) * .72)] = False                 # 허리띠 높이의 붉은 것만
m = ndi.binary_fill_holes(ndi.binary_closing(red, iterations=int(5 * S))); m = ndi.binary_opening(m, iterations=int(3 * S)); lab, n = ndi.label(m)
sz = ndi.sum(m, lab, range(1, n + 1)); m = np.isin(lab, [i + 1 for i in range(n) if sz[i] > sz.max() * .12])
gold = ndi.binary_opening((h > 11) & (h < 36) & (s > 70) & (v > 115), iterations=int(2 * S)); lab, n = ndi.label(m); m2 = np.zeros_like(m)     # 토막마다 볼록한 모양으로 다듬고(끝의 어두운 구석까지), 금 테는 뺌
for i in range(1, n + 1):
    hull = cv2.convexHull(np.argwhere(lab == i)[:, ::-1].astype(np.int32)); t = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(t, hull, 1); m2 |= ndi.binary_dilation(t > 0, iterations=int(4 * S)) & ~gold & fg
m = ndi.binary_opening(ndi.binary_fill_holes(m2), iterations=int(3 * S)); m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.5 * S) > .5
# 틈 메우기(2026-11-28 밤): 토막마다 금 테 안쪽에 남은 검붉은 틈(육각 판의 뾰족한 양 끝 등)까지 자라게 함. 금도 아니고 남색 판도 아닌 어두운 픽셀로만 자람
gold_ = (h > 11) & (h < 36) & (s > 60) & (v > 90); cand = ~gold_ & (v < 170) & ~((h > 95) & (h < 135) & (s > 60)) & fg
lab, n = ndi.label(m); m3 = m.copy(); cxs = [abs(np.where(lab == i)[1].mean() - (x0 + x1) / 2) for i in range(1, n + 1)]
for i in [1 + int(np.argmin(cxs))]:                                                     # 가운데 토막(육각 틀 안)만: 양옆 토막은 이미 차 있고, 자라게 하면 띠 밖 그늘로 번짐
    seg = lab == i; near = ndi.binary_dilation(seg, iterations=int(60 * S)); grow = seg.copy()
    for _ in range(int(80 * S)):
        nxt = ndi.binary_dilation(grow) & ((cand & near) | grow)
        if (nxt == grow).all(): break
        grow = nxt
    hull = cv2.convexHull(np.argwhere(grow)[:, ::-1].astype(np.int32)); hm = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(hm, hull, 1)   # 육각 틀 안쪽은 볼록하므로 자란 영역의 볼록 껍질 = 틀 안쪽 전부(뾰족한 양 끝까지)
    m3 |= ndi.binary_erosion(hm > 0, iterations=int(2 * S)) & ~(gold_ & ~ndi.binary_dilation(grow, iterations=int(3 * S)))
print('틈 메움', int((m3 & ~m).sum()), 'px'); m = m3
lab, n = ndi.label(m); sz = ndi.sum(m, lab, range(1, n + 1)); m = np.isin(lab, [i + 1 for i in range(n) if sz[i] > sz.max() * .05])   # 부스러기 제거
lab, n = ndi.label(m); print('보석 띠 토막', n, [tuple(int(t) for t in (np.where(lab == i)[1].min(), np.where(lab == i)[1].max(), np.where(lab == i)[0].min(), np.where(lab == i)[0].max())) for i in range(1, n + 1)], '넓이', int(m.sum()), '갑옷의', round(100 * m.sum() / fg.sum(), 1), '%')
d = ndi.distance_transform_edt(m); o = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32)
import os
if os.environ.get('FLAT'):                                                                                     # 옛 방식: 민무늬 연회색 빈 띠
    o[..., 0][m] = 118; o[..., 1][m] = 12; o[..., 2][m] = (150 + 55 * np.clip(d / (9 * S), 0, 1))[m]
else:                                                                                                         # 빈 띠 = 그림의 루비에서 색만 뺀 것(깎인 면이 그대로 보이는 빈 유리). 검의 빈 날과 같은 느낌 (2026-11-28 밤, 민무늬가 못생겨서)
    vv = o[..., 2].copy(); lo, hi = np.percentile(vv[m], 3), np.percentile(vv[m], 99.5)
    o[..., 0][m] = 118; o[..., 1][m] = 10; o[..., 2][m] = (112 + 110 * np.clip((vv[m] - lo) / max(1, hi - lo), 0, 1)) * (.82 + .18 * np.clip(d[m] / (9 * S), 0, 1))
b = cv2.cvtColor(o.astype(np.uint8), cv2.COLOR_HSV2BGR); b[~ndi.binary_dilation(fg, iterations=int(14 * S))] = bgc.round().astype(np.uint8)   # 배경의 얼룩을 한 색으로(틀을 만들 때 갑옷만 오려지도록)
cv2.imwrite(out, b); cv2.imwrite(out.replace('.png', '_regions.png'), m.astype(np.uint8))
c = im.copy(); c[m] = (c[m] * .4 + np.array([255, 255, 40]) * .6).astype(np.uint8); cv2.imwrite(out.replace('.png', '_check.jpg'), cv2.resize(c[y0 - 20:y1 + 20, x0 - 20:x1 + 20], None, fx=.6, fy=.6))
