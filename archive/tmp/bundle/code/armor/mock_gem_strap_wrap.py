# 정면 그림에서 어깨 띠(= 팔 구멍 둘레)의 보석 띠를 짧은 막대가 아니라 띠 전체를 따라 두르게 바꾼다 (2026-11-28). 허리띠는 그대로 둠.
# 색으로 어깨 띠를 찾는 것은 금 테두리가 전부 이어져 있어 잘 안 됨 → 띠의 가운데 선을 손으로 잡은 점들로 줌(전설 갑옷 1024 그림 기준, 왼쪽 띠. 오른쪽은 좌우 대칭).
# 원래의 붉은 막대는 둘레의 금색으로 메운 뒤, 가운데 선을 따라 굵은 띠를 그려 보석 재질로 채움.
# 사용: python3 mock_gem_strap_wrap.py <보석 띠 그림 1024> <등급 재질 2x2 그림> <out.png> [띠 굵기=27]
import sys, cv2, numpy as np
from scipy import ndimage as ndi
src, tierp, out = sys.argv[1:4]; TH = int(sys.argv[4]) if len(sys.argv) > 4 else 27
im = cv2.imread(src)[..., :3].copy(); H, W = im.shape[:2]; hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
bgc = im[8:40, 8:40].reshape(-1, 3).mean(0); fg = np.abs(im.astype(int) - bgc).sum(2) > 52; lab, n = ndi.label(fg); fg = lab == (np.bincount(lab.ravel())[1:].argmax() + 1)
ys, xs = np.where(fg); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); cx = (x0 + x1) / 2
red = ((h < 8) | (h > 166)) & (s > 110) & (v > 80); red[int(y0 + (y1 - y0) * .6):] = False                      # 어깨 띠의 붉은 막대만(허리띠는 둠)
im = cv2.inpaint(im, ndi.binary_dilation(red, iterations=5).astype(np.uint8) * 255, 7, cv2.INPAINT_TELEA)         # 금색으로 메움
LEFT = [(307, 322), (305, 372), (299, 420), (288, 458), (272, 482)]                                              # 왼쪽 어깨 띠의 가운데 선(위 못 아래 → 아래 못 위)
band = np.zeros((H, W), np.uint8)
for sgn in (1, -1):
    P = np.array([[cx + sgn * (x - cx), y] for x, y in LEFT]); t = np.linspace(0, 1, 60); idx = np.linspace(0, 1, len(P))
    C = np.stack([np.interp(t, idx, P[:, 0]), np.interp(t, idx, P[:, 1])], 1)
    for i in range(len(C) - 1): cv2.line(band, tuple(np.round(C[i]).astype(int)), tuple(np.round(C[i + 1]).astype(int)), 255, max(8, int(TH * (1 - .28 * t[i]))), cv2.LINE_AA)
band = cv2.GaussianBlur(band, (0, 0), 1.6) > 120
T = cv2.imread(tierp); th, tw = T.shape[:2]; mat = T[int(th * .672):int(th * .857), int(tw * .08):int(tw * .43)]
o = im.astype(np.float32); lab, n = ndi.label(band)
for i in range(1, n + 1):
    mk = lab == i; yy, xx = np.where(mk); a0, a1, b0, b1 = yy.min(), yy.max() + 1, xx.min(), xx.max() + 1; w, hh = b1 - b0, a1 - a0
    k = max(w / mat.shape[1], hh / mat.shape[0]) * 2.2; cw, ch = max(8, int(w / k)), max(8, int(hh / k)); ox, oy = (mat.shape[1] - cw) // 2, (mat.shape[0] - ch) // 2
    tex = cv2.resize(mat[oy:oy + ch, ox:ox + cw], (w, hh), interpolation=cv2.INTER_CUBIC).astype(np.float32); mm = mk[a0:a1, b0:b1]; d = ndi.distance_transform_edt(mm)
    tex *= (.55 + .45 * np.clip(d / 5, 0, 1))[..., None]; sub = o[a0:a1, b0:b1]; sub[mm] = np.clip(tex, 0, 255)[mm]
    e = ndi.binary_dilation(mk, iterations=2) & ~mk; o[e] *= .35
cv2.imwrite(out, np.clip(o, 0, 255).astype(np.uint8)); print('->', out)
