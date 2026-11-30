# 전설 갑옷 정면 빈 틀을 받기 위한 참고 그림을 코드로 만든다 (2026-11-28).
# 영웅 비늘 갑옷 빈 틀에서: ① 가슴판의 비늘 선을 지워 매끈한 판으로 ② 강철 테두리(목 고리, 어깨 띠, 허리띠)를 금으로
# ③ 허리띠 장식을 전설 대검의 날개 달린 금 가드(왕관 포함)로 바꿔 붙임 ④ 목 고리의 보석 자리에 작은 금 왕관 ⑤ 가슴판 둘레에 가는 금 선.
# 모양·비율은 이 그림이 정하고, 레오나르도는 깨끗하게 다시 그리기만 한다.
# 사용: python3 make_legend_ref.py <영웅 빈 틀 2048> <판 영역 그림(_regions.png)> <전설 대검 art json> <out.png> [가드 배율=1.28] [out 크기=1024]
import sys, json, base64, io, numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
src, regp, kingp, out = sys.argv[1:5]
GS = float(sys.argv[5]) if len(sys.argv) > 5 else 1.5
OUT = int(sys.argv[6]) if len(sys.argv) > 6 else 1024
im = cv2.imread(src); H, W = im.shape[:2]
plate = cv2.imread(regp, cv2.IMREAD_UNCHANGED); plate = (plate if plate.ndim == 2 else plate[..., :3].max(2)) > 0
plate = cv2.GaussianBlur(ndi.binary_fill_holes(plate).astype(np.float32), (0, 0), W * .004) > .5      # 판 가장자리의 톱니를 고르게
bgc = im[8:40, 8:40].reshape(-1, 3).mean(0)
fg = np.abs(im.astype(int) - bgc).sum(2) > 52
lab, n = ndi.label(fg); fg = ndi.binary_fill_holes(lab == (np.bincount(lab.ravel())[1:].argmax() + 1))
ys, xs = np.where(fg); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max(); cx = (x0 + x1) // 2
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32)

# ① 가슴판: 비늘 선을 지움 (판 안에서만 흐리게 평균)
pin = ndi.binary_erosion(plate, iterations=3)
m = pin.astype(np.float32); sg = W * .03
for c in (1, 2):
    b = cv2.GaussianBlur(hsv[..., c] * m, (0, 0), sg) / np.maximum(cv2.GaussianBlur(m, (0, 0), sg), 1e-3)
    hsv[..., c][plate] = b[plate]
hsv[..., 0][plate] = 118; hsv[..., 1][plate] = 12

# ② 강철 테두리 -> 금
h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
belt_y = int(y0 + (y1 - y0) * .84)
yy = np.arange(H)[:, None] * np.ones((1, W))
steel = fg & ~plate & (h > 92) & (h < 170) & (((v > 82) & (yy < belt_y)) | ((v > 66) & (yy >= belt_y)))
t = np.clip((v - 70) / 150, 0, 1)
h[steel] = 23; s[steel] = (205 - 120 * t)[steel]; v[steel] = (135 + 118 * t)[steel]

# ⑤ 가슴판 둘레의 가는 금 선
rim = plate & ~ndi.binary_erosion(plate, iterations=int(W * .0065)); rin = ndi.binary_erosion(plate, iterations=int(W * .0065)) & ~ndi.binary_erosion(plate, iterations=int(W * .0065) + 3)
h[rim] = 23; s[rim] = 150; v[rim] = 232; v[rin] = 70; s[rin] = 60; h[rin] = 20
base = cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR)

# ③ 전설 대검의 가드를 오려서 허리띠 가운데에 붙임
M = json.load(open(kingp))
km = np.array(Image.open(io.BytesIO(base64.b64decode(M['metal'].split(',')[-1]))).convert('RGBA'))
kb = cv2.cvtColor(km[..., :3], cv2.COLOR_RGB2BGR); kh = cv2.cvtColor(kb, cv2.COLOR_BGR2HSV).astype(np.float32)
sb = [r for r in M['regions'] if r['k'] == 'strip'][0]['b']; gy0, gy1 = int(sb[1] - 100), int(sb[3] + 44)
gold = (kh[..., 0] > 12) & (kh[..., 0] < 36) & (kh[..., 1] > 70) & (km[..., 3] > 0)
gm = np.zeros(gold.shape, bool); gm[gy0:gy1] = gold[gy0:gy1]
gm[int(sb[1]) - 4:int(sb[3]) + 4, int(sb[0]) - 4:int(sb[2]) + 4] = True                      # 가운데 은색 판(검에서는 보석 자리)도 같이
gm = ndi.binary_fill_holes(ndi.binary_closing(gm, iterations=3)); lab, n = ndi.label(gm); gm = lab == (np.bincount(lab.ravel())[1:].argmax() + 1)
gm = ndi.binary_dilation(gm, iterations=3) & (km[..., 3] > 0); gm[gy1:] = False              # 검은 윤곽선까지
silver = gm & (kh[..., 1] < 45) & (kh[..., 2] > 120)                                          # 은색 판 -> 금 (갑옷에서는 보석을 가슴판에만 넣으므로)
kh[..., 0][silver] = 23; kh[..., 1][silver] = 120; kh[..., 2][silver] = np.clip(kh[..., 2][silver] * .98, 0, 255)
kb = cv2.cvtColor(np.clip(kh, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR)
gys, gxs = np.where(gm); a0, a1, b0, b1 = gys.min(), gys.max() + 1, gxs.min(), gxs.max() + 1
k = GS * W / 2048
def paste(dst, img, msk, px, py, k):
    hh, ww = int(round(img.shape[0] * k)), int(round(img.shape[1] * k))
    I = cv2.resize(img, (ww, hh), interpolation=cv2.INTER_CUBIC); A = cv2.resize(msk.astype(np.float32), (ww, hh), interpolation=cv2.INTER_LINEAR)[..., None]
    x, y = int(px - ww / 2), int(py - hh / 2)
    O = cv2.dilate(A[..., 0], np.ones((7, 7), np.uint8))[..., None]                              # 잘린 가장자리에도 어두운 윤곽선
    d = dst[y:y + hh, x:x + ww] * (1 - O) + np.array([40, 22, 30]) * O
    dst[y:y + hh, x:x + ww] = (d * (1 - A) + I * A).astype(np.uint8)
    return x, y, ww, hh
body_c = (sb[1] + sb[3]) / 2 - a0                                                             # 가드 몸통의 가운데 높이(오린 그림 안)
gh = a1 - a0; print('guard', b1 - b0, gh, 'belt y', belt_y, y1)
paste(base, kb[a0:a1, b0:b1], gm[a0:a1, b0:b1], cx, y1 - 4 - gh * k / 2, k)                    # 가드의 아래 끝을 갑옷의 아래 끝에 맞춤 (윤곽이 아래로 늘어나지 않게)

# ④ 목 고리의 보석 자리에 작은 금 왕관 (가드의 왕관을 오려 붙임)
cr = gm.copy(); cr[int(sb[1]) - 22:] = False; cxk = (sb[0] + sb[2]) / 2; cr[:, :int(cxk - 62)] = False; cr[:, int(cxk + 62):] = False
cys, cxs = np.where(cr); c0, c1, d0, d1 = cys.min(), cys.max() + 1, cxs.min(), cxs.max() + 1
jew = fg & ~plate & (yy < y0 + (y1 - y0) * .3) & (np.abs(np.arange(W)[None, :] - cx) < W * .04) & (cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[..., 0] > 128) & (cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[..., 2] > 120)
jy, jx = np.where(jew); print('jewel', jx.mean(), jy.mean(), jew.sum())
paste(base, kb[c0:c1, d0:d1], cr[c0:c1, d0:d1], jx.mean(), jy.mean() - H * .004, k * 1.25)

cv2.imwrite(out, cv2.resize(base, (OUT, OUT), interpolation=cv2.INTER_AREA)); print('->', out)
