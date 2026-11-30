# 볼판 영역을 깔끔하게 다시 잡음 (2026-11-29): 느슨하게 잡고 → 구멍·틈 메우고(닫기) → 튀어나온 조각 깎고(열기) → 가장자리 매끈하게.
# 사용: python3 plate_mask.py <원본> <out_mask.png> <이마 띠 아래 y> <덩어리 수>
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, out, Y0, NB = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
a = cv2.imread(src); hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(np.float32); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
m = (s < 160) & (v > 55) & (v < 240) & (h > 95) & (h < 135); m[:Y0] = False
m = ndi.binary_opening(m, iterations=2); lab, n = ndi.label(m); ar = ndi.sum(m, lab, range(1, n + 1)); m = np.isin(lab, np.argsort(ar)[::-1][:NB] + 1)
disk = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
m8 = m.astype(np.uint8); m8 = cv2.morphologyEx(m8, cv2.MORPH_CLOSE, disk(10)); m8 = cv2.morphologyEx(m8, cv2.MORPH_OPEN, disk(14))
m = ndi.binary_fill_holes(m8 > 0); m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3) > .5
near = ndi.binary_dilation(m, iterations=14); m |= near & (s < 95) & (v > 165)          # 판 가장자리의 밝은 빛줄기도 판에 포함
YB = int(sys.argv[5]) if len(sys.argv) > 5 else 0                                      # 이마 띠 아래선: 판 윗변을 여기까지 곧게 올림
if YB:
    for x in range(m.shape[1]):
        ys = np.where(m[:, x])[0]
        if len(ys) and ys.min() - YB < 60: m[YB:ys.min(), x] = True
m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, disk(24)) > 0; m = ndi.binary_fill_holes(m); m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, disk(8)) > 0; m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3) > .5   # 안쪽 패인 곳 메우고 매끈하게
m &= ~((v < 50))                                                    # 바깥 검은 윤곽선은 빼기
m = ndi.binary_opening(m, iterations=1)
cv2.imwrite(out, (m * 255).astype(np.uint8)); print('px', int(m.sum()))
