# 투구 볼판(빈 보석 자리) 회색을 표준 빈 회색으로 (2026-11-29). 갑옷 빈 띠와 같은 값: 정면 V176·S12·H115, 옆모습 V170.
# 볼판 = 이마 띠 아래(y > Y0)에서 채도가 낮은 푸른 회색(남색·금·검정·흰색 제외), 가장 큰 덩어리들.
# 사용: python3 grey_std.py in.jpg out.jpg <Y0> <V> [덩어리 수] → out 과 out_mask.png
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, out, Y0, V = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]); NB = int(sys.argv[5]) if len(sys.argv) > 5 else 1
a = cv2.imread(src); hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(np.float32); h, s_, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
m = (s_ < float(__import__("os").environ.get("SMAX", 125))) & (v > float(__import__("os").environ.get("VMIN", 85))) & (v < 215) & (h > 95) & (h < 135); m[:Y0] = False
m = ndi.binary_opening(m, iterations=2); lab, n = ndi.label(m); ar = ndi.sum(m, lab, range(1, n + 1)); keep = np.argsort(ar)[::-1][:NB] + 1
m = np.isin(lab, keep); m = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=3))
vv = v[m]; k = V / np.median(vv)
o = hsv.copy(); o[..., 2][m] = np.clip(vv * k, 0, 235); o[..., 1][m] = 12; o[..., 0][m] = 115
r = cv2.cvtColor(o.astype(np.uint8), cv2.COLOR_HSV2BGR)
w = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)[..., None]; r = (r * w + a * (1 - w)).astype(np.uint8)
cv2.imwrite(out, r, [cv2.IMWRITE_JPEG_QUALITY, 95]); cv2.imwrite(out.replace('.jpg', '_mask.png'), (m * 255).astype(np.uint8)); print('mask px', int(m.sum()), 'median V', round(float(np.median(vv))), '→', V)
