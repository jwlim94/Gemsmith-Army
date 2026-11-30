# 전설 갑옷의 가슴판 안에 날개 돋을새김을 코드로 그린다 (2026-11-28). Leonardo 에 말로 시키면 날개가 갑옷 밖으로 튀어나온 입체 장식으로 나와서(어깨 띠를 덮음) 코드로 판 안에만 그림.
# 깃털 = 길쭉한 잎 모양. 세 줄(긴 깃, 가운데 깃, 덮깃)이 아래 가운데의 뿌리에서 위·바깥으로 부채처럼 펼쳐짐. 밝기만 다른 연회색(끝이 밝고 아래 가장자리가 어두움, 깃 밑에 부드러운 그림자) → 보석 밑에서 굴곡으로 비침.
# 사용: python3 make_legend_wings.py <전설 빈 틀 2048> <판 영역 그림(_regions.png)> <out.png> [세기=1.0]
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, regp, out = sys.argv[1:4]; K = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
im = cv2.imread(src); H, W = im.shape[:2]; S = W / 2048
plate = cv2.imread(regp, cv2.IMREAD_UNCHANGED); plate = (plate if plate.ndim == 2 else plate[..., :3].max(2)) > 0
inner = ndi.binary_erosion(plate, iterations=int(9 * S))                                     # 가는 금 선 안쪽만
ys, xs = np.where(plate); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); cx = (x0 + x1) / 2
# 판을 매끈하게(원래의 가는 선을 지움)
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32); m = ndi.binary_erosion(plate, iterations=3).astype(np.float32); sg = W * .035
base = cv2.GaussianBlur(g * m, (0, 0), sg) / np.maximum(cv2.GaussianBlur(m, (0, 0), sg), 1e-3)
L = base.copy()                                                                              # 밝기 그림(판 안에서만 씀)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
def feather(px, py, phi, ln, wd):
    global L
    a = (np.sin(phi), -np.cos(phi)); n = (np.cos(phi), np.sin(phi))
    R = int(ln + 40 * S); xa, xb, ya, yb = max(0, int(px - R)), min(W, int(px + R)), max(0, int(py - R)), min(H, int(py + R))
    dx, dy = XX[ya:yb, xa:xb] - px, YY[ya:yb, xa:xb] - py
    v = (dx * a[0] + dy * a[1]) / ln; prof = np.sin(np.pi * np.clip(v, 0, 1) ** .72) ** .55 * (wd / 2) + 1e-3
    u = (dx * n[0] + dy * n[1]) / prof; ins = (v >= 0) & (v <= 1) & (np.abs(u) <= 1)
    sub = L[ya:yb, xa:xb]
    sh = cv2.GaussianBlur(np.roll(np.roll(ins.astype(np.float32), int(10 * S), 0), int(4 * S * np.sign(n[0])), 1), (0, 0), 9 * S)   # 깃 밑의 부드러운 그림자
    sub *= 1 - .20 * K * sh * (~ins)
    b = base[ya:yb, xa:xb]
    val = b + K * (-6 + 30 * np.clip(v, 0, 1) - 24 * np.clip(u, 0, 1) ** 2 + 8 * np.clip(-u, 0, 1) ** 2 - 9 * (np.abs(u) < .07))
    edge = np.clip((np.abs(u) - .80) / .2, 0, 1) + np.clip((v - .955) / .045, 0, 1); val = val * (1 - np.clip(edge, 0, 1) * .34 * K)   # 가장자리 선: 중간 회색
    sub[ins] = val[ins]
def wing(sign):
    rx, ry = cx + sign * 34 * S, y1 - 150 * S
    rows = [(7, 12, 100, 590, 420, 124, 70),       # 줄: 깃 수, 각도 처음~끝(도, 위쪽이 0), 길이 처음~끝, 너비, 뿌리가 퍼지는 거리
            (6, 24, 102, 395, 300, 112, 40),
            (5, 36, 100, 232, 190, 98, 18)]
    for nf, p0, p1, l0, l1, wd, spread in rows:
        for i in reversed(range(nf)):                                                        # 아래 깃부터 그려 위 깃이 덮게
            t = i / (nf - 1); phi = np.radians(p0 + (p1 - p0) * t) * sign
            feather(rx + sign * spread * S * t, ry + spread * S * .5 * t, phi, (l0 + (l1 - l0) * t) * S, wd * S)
wing(1); wing(-1)
# 가운데 능선
ridge = np.exp(-((XX - cx) / (5 * S)) ** 2); L = L * (1 - .10 * K * ridge)
o = im.copy(); hsv = cv2.cvtColor(o, cv2.COLOR_BGR2HSV).astype(np.float32)
hsv[..., 2][inner] = np.clip(L[inner], 0, 255); hsv[..., 1][inner] = 12; hsv[..., 0][inner] = 118
cv2.imwrite(out, cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)); print('->', out)
