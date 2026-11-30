# 병사가 입는 옆모습 조각에서 팔 구멍 고리와 허리띠를 보석 재질의 띠로 바꾼 시안 (2026-11-28). 가슴판은 은빛 금속 그대로.
# 사용: python3 mock_gem_bands_side.py <금 테두리 옆모습 조각 2048> <등급 재질 2x2 그림> <out.png> [색상 돌림(도)=0] [beltonly]
import sys, cv2, numpy as np
from scipy import ndimage as ndi
src, tierp, out = sys.argv[1:4]; HUE = float(sys.argv[4]) if len(sys.argv) > 4 else 0
im = cv2.imread(src); H, W = im.shape[:2]; bgc = im[8:40, 8:40].reshape(-1, 3).mean(0); dif = np.abs(im.astype(int) - bgc).sum(2)
fg = dif > 52; lab, n = ndi.label(fg); body = lab == (np.bincount(lab.ravel())[1:].argmax() + 1); full = ndi.binary_fill_holes(body)
ys, xs = np.where(full); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
holes = full & ~body; hl, hn = ndi.label(ndi.binary_opening(holes, iterations=6)); best = None
for i in range(1, hn + 1):
    cy, cx = ndi.center_of_mass(hl == i); a = (hl == i).sum()
    if .25 < (cy - y0) / (y1 - y0) < .70 and (best is None or a > best[0]): best = (a, cx, cy)
a, hx, hy = best; hr = np.sqrt(a / np.pi); print('hole', round(hx), round(hy), round(hr), 'x%', round(100 * (hx - x0) / (x1 - x0), 1))
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
gold = full & (h > 12) & (h < 34) & (s > 70) & (v > 95)
YY, XX = np.mgrid[0:H, 0:W]; D = np.hypot(XX - hx, YY - hy)
ring = gold & (D < hr * 1.62); belt = gold & (YY > y0 + (y1 - y0) * .855)
ring = ndi.binary_closing(ring, iterations=3); belt = ndi.binary_closing(belt, iterations=3)
T = cv2.imread(tierp); th, tw = T.shape[:2]; mat = T[int(th * .672):int(th * .857), int(tw * .08):int(tw * .43)]
if HUE: mh = cv2.cvtColor(mat, cv2.COLOR_BGR2HSV); mh[..., 0] = (mh[..., 0].astype(int) + int(HUE / 2)) % 180; mat = cv2.cvtColor(mh, cv2.COLOR_HSV2BGR)
o = im.astype(np.float32)
for m in ((belt,) if len(sys.argv) > 5 and sys.argv[5] == 'beltonly' else (ring, belt)):          # 여섯째 인자 beltonly: 팔 구멍 고리는 금 그대로 두고 허리띠만
    yy, xx = np.where(m); a0, a1, b0, b1 = yy.min(), yy.max() + 1, xx.min(), xx.max() + 1; w, hh = b1 - b0, a1 - a0
    k = max(w / mat.shape[1], hh / mat.shape[0]); cw, ch = int(w / k), int(hh / k); ox, oy = (mat.shape[1] - cw) // 2, (mat.shape[0] - ch) // 2
    tex = cv2.resize(mat[oy:oy + ch, ox:ox + cw], (w, hh), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    mm = m[a0:a1, b0:b1]; sh = (v[a0:a1, b0:b1] / 205) ** .8; d = ndi.distance_transform_edt(mm)
    tex = tex * (.45 + .55 * sh)[..., None] * (.6 + .4 * np.clip(d / 6, 0, 1))[..., None]
    sub = o[a0:a1, b0:b1]; sub[mm] = np.clip(tex, 0, 255)[mm]
cv2.imwrite(out, np.clip(o, 0, 255).astype(np.uint8)); print('->', out)
