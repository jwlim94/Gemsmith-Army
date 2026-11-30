# 보석을 낱알로 박지 않고, 허리띠와 팔 구멍 둘레(정면에서는 어깨 띠)를 "보석 재질의 띠"로 채우는 방식의 시안 (2026-11-28).
# Leonardo 가 준 그림(낱알 루비가 줄지어 박힌 전설 갑옷)의 루비 줄을 찾아, 그 자리를 이어진 띠로 바꾸고 가슴판에 쓰던 등급 재질(영웅 루비)로 채운다.
# 사용: python3 mock_gem_bands.py <낱알이 박힌 그림 1024> <등급 재질 2x2 그림> <out.png> [색상 돌림(도)=0]
import sys, cv2, numpy as np
from scipy import ndimage as ndi
src, tierp, out = sys.argv[1:4]; HUE = float(sys.argv[4]) if len(sys.argv) > 4 else 0
im = cv2.imread(src); H, W = im.shape[:2]; hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
red = ((hsv[..., 0] < 8) | (hsv[..., 0] > 168)) & (hsv[..., 1] > 120) & (hsv[..., 2] > 90); red = ndi.binary_opening(red, iterations=1)
lab, n = ndi.label(ndi.binary_dilation(red, iterations=14))
T = cv2.imread(tierp); th, tw = T.shape[:2]; mat = T[int(th * .672):int(th * .857), int(tw * .08):int(tw * .43)]      # 영웅(왼쪽 아래) 칸의 가슴판 안쪽
if HUE: mh = cv2.cvtColor(mat, cv2.COLOR_BGR2HSV); mh[..., 0] = (mh[..., 0].astype(int) + int(HUE / 2)) % 180; mat = cv2.cvtColor(mh, cv2.COLOR_HSV2BGR)
o = im.astype(np.float32)
for i in range(1, n + 1):
    pts = np.argwhere((lab == i) & red)[:, ::-1].astype(np.int32); hull = cv2.convexHull(pts); m = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(m, hull, 255)
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); m = cv2.GaussianBlur(m, (0, 0), 2.2) > 110                                   # 모서리를 둥글게
    ys, xs = np.where(m); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; w, h = x1 - x0, y1 - y0
    k = max(w / mat.shape[1], h / mat.shape[0]) * 1.0; cw, ch = int(w / k), int(h / k); ox, oy = (mat.shape[1] - cw) // 2, (mat.shape[0] - ch) // 2      # 재질에서 같은 비율의 창을 떼어 옴
    tex = cv2.resize(mat[oy:oy + ch, ox:ox + cw], (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    mm = m[y0:y1, x0:x1]; d = ndi.distance_transform_edt(mm)
    tex *= (.55 + .45 * np.clip(d / 5, 0, 1))[..., None]                                                    # 가장자리는 어둡게(테두리에 물린 느낌)
    yy = (np.arange(h)[:, None] / max(1, h - 1)) * np.ones((1, w)); tex += (38 * np.exp(-((yy - .22) / .10) ** 2) * (d > 3))[..., None]   # 위쪽의 긴 빛줄
    sub = o[y0:y1, x0:x1]; sub[mm] = np.clip(tex, 0, 255)[mm]
    edge = ndi.binary_dilation(m, iterations=2) & ~m; o[edge] = o[edge] * .35                                # 어두운 윤곽선
cv2.imwrite(out, np.clip(o, 0, 255).astype(np.uint8)); print('bands', n, '->', out)
