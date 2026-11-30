# 볼판 바깥 볼록한 테두리만 금색으로, 안쪽은 표준 회색 그대로 (2026-11-29). 보석 색은 안쪽에만 들어감.
# 사용: python3 gold_rim.py <회색 맞춘 그림> <볼판 mask.png> <원본(회색 맞추기 전)> <out.jpg> <테두리 폭 px>
import sys, numpy as np, cv2
from scipy import ndimage as ndi
g, mk, orig, out, RW = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
a = cv2.imread(g); o0 = cv2.imread(orig); m = cv2.imread(mk, 0) > 128
inner = ndi.binary_erosion(m, iterations=RW); rim = m & ~inner
h0 = cv2.cvtColor(o0, cv2.COLOR_BGR2HSV).astype(np.float32)
gold = (h0[..., 0] > 12) & (h0[..., 0] < 30) & (h0[..., 1] > 90) & (h0[..., 2] > 150)
gh, gs, gv = np.median(h0[..., 0][gold]), np.median(h0[..., 1][gold]), np.percentile(h0[..., 2][gold], 60)
hv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(np.float32); v = hv[..., 2]
vr = v[rim]; k = gv / max(1, np.median(vr))        # 원래 테두리 명암(볼록한 빛)을 살려 금 밝기로
hv[..., 0][rim] = gh; hv[..., 1][rim] = gs; hv[..., 2][rim] = np.clip(vr * k, 40, 255)
r = cv2.cvtColor(hv.astype(np.uint8), cv2.COLOR_HSV2BGR)
w = cv2.GaussianBlur(rim.astype(np.float32), (0, 0), .9)[..., None]; r = (r * w + a * (1 - w)).astype(np.uint8)
cv2.imwrite(out, r, [cv2.IMWRITE_JPEG_QUALITY, 95]); cv2.imwrite(out.replace('.jpg', '_inner.png'), (inner * 255).astype(np.uint8)); print('gold HSV', gh, gs, gv, 'rim px', int(rim.sum()), 'inner px', int(inner.sum()))
