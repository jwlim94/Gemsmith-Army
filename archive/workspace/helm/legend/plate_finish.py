# 볼판 마무리 (2026-11-29): 원본에서 볼판 영역(plate_mask.py) 안쪽은 표준 빈 회색, 바깥 테두리 RW px은 투구의 금색.
# 사용: python3 plate_finish.py <원본> <mask.png> <out.jpg> <V(정면176·옆170)> <테두리 폭>
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, mk, out, V, RW = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5])
a = cv2.imread(src); m = cv2.imread(mk, 0) > 128; hv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(np.float32)
inner = cv2.erode(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * RW + 1, 2 * RW + 1))) > 0; rim = m & ~inner
gold = (hv[..., 0] > 12) & (hv[..., 0] < 30) & (hv[..., 1] > 90) & (hv[..., 2] > 150); gh, gs, gv = np.median(hv[..., 0][gold]), np.median(hv[..., 1][gold]), np.percentile(hv[..., 2][gold], 60)
o = hv.copy(); v = hv[..., 2]
vi = v[inner]; o[..., 2][inner] = np.clip(vi * V / np.median(vi), 0, 235); o[..., 1][inner] = 12; o[..., 0][inner] = 115
# 테두리: 바깥쪽은 밝게, 안쪽(회색과 닿는 쪽)은 살짝 어둡게 → 볼록한 금테
d = ndi.distance_transform_edt(m); t = np.clip(d / RW, 0, 1)
shade = (1.15 - .35 * t)[rim]
o[..., 0][rim] = gh; o[..., 1][rim] = gs; o[..., 2][rim] = np.clip(gv * shade * (0.85 + .3 * (v[rim] / max(1, v[rim].max()))), 60, 255)
r = cv2.cvtColor(o.astype(np.uint8), cv2.COLOR_HSV2BGR)
w = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .9)[..., None]; r = (r * w + a * (1 - w)).astype(np.uint8)
line = m & ~cv2.erode(m.astype(np.uint8), np.ones((3, 3))).astype(bool); r[line] = (r[line] * .55).astype(np.uint8)   # 바깥에 얇은 어두운 선
cv2.imwrite(out, r, [cv2.IMWRITE_JPEG_QUALITY, 95]); cv2.imwrite(out.replace('.jpg', '_inner.png'), (inner * 255).astype(np.uint8)); print('rim', int(rim.sum()), 'inner', int(inner.sum()))
