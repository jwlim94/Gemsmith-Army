# 허리띠 보석 자리를 "무광 연회색 빈 자리"로 칠한 빈 틀 (2026-11-28 밤). Leonardo 에 말로 시키면 흰 보석처럼 반짝이고 육각 판 양 끝이 다시 검게 비어서, 코드로 만들어 참고 그림으로 씀.
# 루비 그림의 보석 자리(make_belt_regions 의 영역, 육각 판 양 끝까지 참)에서: 밝기 폭을 좁혀 평평한 연회색(무광) + 깎인 면의 경계만 가는 중간 회색 선 + 가장자리 살짝 그늘.
# 사용: python3 make_belt_matte_blank.py <루비 정면 2048> <영역 그림> <out.png> [out 크기=2048]
import sys, cv2, numpy as np
from scipy import ndimage as ndi
src, regp, out = sys.argv[1:4]; OUT = int(sys.argv[4]) if len(sys.argv) > 4 else 2048
im = cv2.imread(src); H, W = im.shape[:2]; S = W / 2048
m = cv2.imread(regp, cv2.IMREAD_UNCHANGED); m = (m if m.ndim == 2 else m[..., :3].max(2)) > 0
L = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32); Ls = cv2.GaussianBlur(L, (0, 0), 1.2 * S)
gx = cv2.Sobel(Ls, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(Ls, cv2.CV_32F, 0, 1, ksize=3); g = np.hypot(gx, gy)
e = np.clip((g - np.percentile(g[m], 70)) / (np.percentile(g[m], 97) - np.percentile(g[m], 70) + 1e-3), 0, 1)        # 깎인 면의 경계(밝기가 크게 바뀌는 곳)
e = cv2.GaussianBlur(e, (0, 0), .8 * S)
lo, hi = np.percentile(L[m], 5), np.percentile(L[m], 95); t = np.clip((cv2.GaussianBlur(L, (0, 0), 6 * S) - lo) / (hi - lo + 1e-3), 0, 1)
d = ndi.distance_transform_edt(m)
v = 168 + 22 * (t - .5) - 48 * e - 26 * (1 - np.clip(d / (10 * S), 0, 1))                                            # 평평한 연회색 + 약한 면 그늘 + 가는 선 + 테 쪽 그늘
o = im.copy(); hsv = cv2.cvtColor(o, cv2.COLOR_BGR2HSV).astype(np.float32); hsv[..., 0][m] = 115; hsv[..., 1][m] = 10; hsv[..., 2][m] = np.clip(v, 70, 200)[m]
o = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
cv2.imwrite(out, o if OUT == W else cv2.resize(o, (OUT, OUT), interpolation=cv2.INTER_AREA)); print('->', out)
