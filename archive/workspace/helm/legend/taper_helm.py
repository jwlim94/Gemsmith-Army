# 투구 아랫부분(볼판·목 가리개)을 아래로 갈수록 안으로 오므림 (2026-11-29). 머리에 꼭 맞게.
# 사용: python3 taper_helm.py in.jpg out.jpg [시작y] [끝y] [가운데x] [맨아래 줄이는 비율]
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, out = sys.argv[1:3]; y0, y1, cx, k = (int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (545, 706, 530, .14)
a = cv2.imread(src); H, W = a.shape[:2]; bgc = np.median(a[:40, :40].reshape(-1, 3), 0)
fg = np.abs(a.astype(int) - bgc).max(2) > 45; fg = ndi.binary_fill_holes(ndi.binary_opening(fg, iterations=1)); lab, n = ndi.label(fg); ar = ndi.sum(fg, lab, range(1, n + 1)); fg = lab == np.argmax(ar) + 1
fg = ndi.binary_dilation(fg, iterations=9)                      # 바깥 검은 윤곽선과 그림자까지
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
t = np.clip((yy - y0) / (y1 - y0), 0, 1); t = t * t * (3 - 2 * t); f = 1 - k * t
mapx = (cx + (xx - cx) / f).astype(np.float32); mapy = yy
wa = cv2.remap(a, mapx, mapy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); wm = cv2.remap(fg.astype(np.float32), mapx, mapy, cv2.INTER_LINEAR)
tile = a[:200, :200]; plate = np.tile(tile, (H // 200 + 1, W // 200 + 1, 1))[:H, :W]   # 배경 천 결
base = np.where(fg[..., None], plate, a)
w = cv2.GaussianBlur(wm, (0, 0), .8)[..., None]
o = (wa * w + base * (1 - w)).astype(np.uint8); cv2.imwrite(out, o, [cv2.IMWRITE_JPEG_QUALITY, 96]); print('ok')
