# 투구 아랫부분(띠 아래)을 위로 눌러 짧게 (2026-11-29). 사용: python3 squash_helm.py in.jpg out.jpg [시작y] [비율]
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, out = sys.argv[1:3]; y0 = int(sys.argv[3]) if len(sys.argv) > 3 else 545; s = float(sys.argv[4]) if len(sys.argv) > 4 else .8
a = cv2.imread(src); H, W = a.shape[:2]; bgc = np.median(a[:40, :40].reshape(-1, 3), 0)
fg = np.abs(a.astype(int) - bgc).max(2) > 45; fg = ndi.binary_fill_holes(ndi.binary_opening(fg, iterations=1)); lab, n = ndi.label(fg); ar = ndi.sum(fg, lab, range(1, n + 1)); fg = lab == np.argmax(ar) + 1
fg = ndi.binary_dilation(fg, iterations=9)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
mapy = np.where(yy < y0, yy, y0 + (yy - y0) / s).astype(np.float32)
wa = cv2.remap(a, xx, mapy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); wm = cv2.remap(fg.astype(np.float32), xx, mapy, cv2.INTER_LINEAR)
tile = a[:200, :200]; plate = np.tile(tile, (H // 200 + 1, W // 200 + 1, 1))[:H, :W]; base = np.where(fg[..., None], plate, a)
w = cv2.GaussianBlur(wm, (0, 0), .8)[..., None]; o = (wa * w + base * (1 - w)).astype(np.uint8); cv2.imwrite(out, o, [cv2.IMWRITE_JPEG_QUALITY, 96]); print('ok')
