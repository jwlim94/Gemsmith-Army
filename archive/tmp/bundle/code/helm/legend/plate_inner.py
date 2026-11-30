# 볼판 안쪽(금테 안 회색)만 영역으로 잡고 표준 빈 회색으로 (2026-11-29, Leonardo가 금테를 다시 그린 뒤)
# 사용: python3 plate_inner.py <in.jpg> <out.jpg> <V> x1,y1 [x2,y2] → out, out_mask.png(판마다 1,2 번호)
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, out, V = sys.argv[1], sys.argv[2], float(sys.argv[3]); seeds = [tuple(map(int, p.split(','))) for p in sys.argv[4:]]
a = cv2.imread(src); hv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(np.float32); h, s, v = hv[..., 0], hv[..., 1], hv[..., 2]
ok = (v > 70) & (s < 110) & ((h > 85) & (h < 145) | (s < 35))           # 회색(약간 푸른). 금·남색·검정 제외
lab, n = ndi.label(ok); lab_ids = [lab[y, x] for x, y in seeds]; assert all(lab_ids), lab_ids
disk = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
M = np.zeros(a.shape[:2], np.uint8); o = hv.copy()
for i, L in enumerate(lab_ids):
    m = lab == L; m = ndi.binary_fill_holes(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, disk(5)) > 0)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, disk(3)) > 0
    M[m] = i + 1; vv = v[m]; o[..., 2][m] = np.clip(vv * V / np.median(vv), 0, 235); o[..., 1][m] = 12; o[..., 0][m] = 115
r = cv2.cvtColor(o.astype(np.uint8), cv2.COLOR_HSV2BGR); w = cv2.GaussianBlur((M > 0).astype(np.float32), (0, 0), .8)[..., None]
r = (r * w + a * (1 - w)).astype(np.uint8); cv2.imwrite(out, r, [cv2.IMWRITE_JPEG_QUALITY, 95]); cv2.imwrite(out.replace('.jpg', '_mask.png'), M)
print('plates', [int((M == i + 1).sum()) for i in range(len(seeds))])
