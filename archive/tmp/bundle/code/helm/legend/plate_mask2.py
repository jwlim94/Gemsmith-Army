# 볼판 영역 v2 (2026-11-29): 판 안쪽 씨앗에서 '검은 윤곽선·남색·투구 안 어둠'에 막힐 때까지 채움 → 판 가장자리의 밝은 빛줄기와 점선까지 포함.
# 사용: python3 plate_mask2.py <원본> <out.png> <이마 띠 아래 y> x1,y1 [x2,y2 ...]
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, out, YB = sys.argv[1], sys.argv[2], int(sys.argv[3]); seeds = [tuple(map(int, p.split(','))) for p in sys.argv[4:]]
a = cv2.imread(src); hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(np.float32); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
ok = (v > 48) & ~((s > 150) & (v < 150)) & ((h > 90) & (h < 140) | (s < 45)); ok[:YB] = False
lab, n = ndi.label(ok); m = np.isin(lab, [lab[y, x] for x, y in seeds])
disk = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
m = ndi.binary_fill_holes(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, disk(6)) > 0)
for x in range(m.shape[1]):                                  # 윗변을 이마 띠 아래선까지 곧게
    ys = np.where(m[:, x])[0]
    if len(ys) and ys.min() - YB < 18: m[YB:ys.min(), x] = True
m = ndi.binary_fill_holes(m)
top = np.zeros_like(m); top[YB:YB + 90] = True                 # 윗모서리의 남색 홈 메우기(윗부분만 크게 닫기)
mc = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, disk(30)) > 0; m |= mc & top
for x in range(m.shape[1]):
    ys = np.where(m[:, x])[0]
    if len(ys) and ys.min() - YB < 18: m[YB:ys.min(), x] = True
m = ndi.binary_fill_holes(m)
m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, disk(5)) > 0; m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2) > .5
cv2.imwrite(out, (m * 255).astype(np.uint8)); print('px', int(m.sum()), [lab[y, x] for x, y in seeds])
