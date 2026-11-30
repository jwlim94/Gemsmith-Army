# 투구 윗부분(이마 띠 위: 돔 + 볏)을 아래로 눌러 낮게 (2026-11-29). 앞모습과 돔 높이를 맞추려고.
# 사용: python3 squash_top.py in.jpg out.jpg <이마 띠 y> <비율>
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, out, y0, s = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
a = cv2.imread(src).astype(np.float32); H, W = a.shape[:2]; bgc = np.median(a[:60, :60].reshape(-1, 3), 0)
fg = np.abs(a - bgc).max(2) > 40; fg = ndi.binary_fill_holes(ndi.binary_opening(fg, iterations=2)); lab, n = ndi.label(fg); ar = ndi.sum(fg, lab, range(1, n + 1)); fg = lab == np.argmax(ar) + 1
fg = ndi.binary_dilation(fg, iterations=8)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
mapy = np.where(yy < y0, y0 - (y0 - yy) / s, yy).astype(np.float32)
wa = cv2.remap(a, xx, mapy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); wm = cv2.remap(fg.astype(np.float32), xx, mapy, cv2.INTER_LINEAR)
rng = np.random.default_rng(5); bg = bgc[None, None, :] + (cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.2) * 3)[..., None]
w = cv2.GaussianBlur(wm, (0, 0), 1.5)[..., None]; o = np.clip(wa * w + bg * (1 - w), 0, 255).astype(np.uint8)
cv2.imwrite(out, o, [cv2.IMWRITE_JPEG_QUALITY, 96]); print('ok')
