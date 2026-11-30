# 옆모습: 이마 띠 아래(볼판 + 목 가리개)를 뒤로(왼쪽) dx px 밀기 (2026-11-29). 비는 자리는 얼굴 구멍(투명)이 됨. 차양 앞 막대(얼굴 구멍 오른쪽)는 그대로.
# 사용: python3 shift_lower.py <dx> <out 접미사>  (side_prep.png, side_prep_regions.png, side_opening.png 를 읽어 *_<접미사>.png 로)
import sys, numpy as np, cv2
from scipy import ndimage as ndi
dx, suf = int(sys.argv[1]), sys.argv[2]
a = cv2.imread('side_prep.png'); R = cv2.imread('side_prep_regions.png', 0); O = cv2.imread('side_opening.png', 0) > 128
bgc = a[5, 5].astype(int); fg = ndi.binary_fill_holes(np.abs(a.astype(int) - bgc).max(2) > 20); fg = ndi.binary_opening(fg, iterations=2); lab, n = ndi.label(fg); ar = ndi.sum(fg, lab, range(1, n + 1)); fg = lab == np.argmax(ar) + 1
H, W = fg.shape; xs = np.arange(W); cut = np.interp(xs, [0, 1060, 1080, W], [1068, 1068, 1046, 1046]) + 7; yy, xx = np.mgrid[0:H, 0:W]
oy0, oy1 = np.where(O)[0].min(), np.where(O)[0].max()
xl = np.full(H, W, float)
for y in range(H):
    r = np.where(O[y])[0]
    if len(r): xl[y] = r.min()
xl = ndi.minimum_filter1d(xl, 9)
low = fg & ~O & (yy > cut[None, :]) & ((xx < xl[:, None]) | (yy > oy1))
b = a.copy(); b[low] = bgc; Rn = R.copy(); Rn[low] = 0; On = O.copy()
sh = np.zeros_like(low); sh[:, :W - dx] = low[:, dx:]
b[sh] = a[:, dx:][low[:, dx:]] if False else b[sh]
src_idx = np.where(low); dst = (src_idx[0], src_idx[1] - dx); b[dst] = a[src_idx]; Rn[dst] = R[src_idx]
vac = low & ~sh; On = (O | vac) & ~sh                         # 비는 자리 = 투명(얼굴이 보임)
cv2.imwrite(f'side_prep_{suf}.png', b); cv2.imwrite(f'side_prep_regions_{suf}.png', Rn); cv2.imwrite(f'side_opening_{suf}.png', (On * 255).astype(np.uint8)); print('moved px', int(low.sum()))
