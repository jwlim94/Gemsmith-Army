# 전설 갑옷의 가슴판 안에 덩굴 돋을새김(가운데 줄기에서 양옆으로 말려 나가는 소용돌이, 좌우 대칭)을 코드로 그린다 (2026-11-28).
# 사용자가 보여 준 본보기(판금 흉갑의 덩굴 새김)를 우리 그림체에 맞게 굵고 단순하게: 선 수는 적고 굵게(작게 봐도, 보석 밑에서도 읽히게).
# 방법: 곡선들을 높이 그림에 굵게 그리고 흐려 둥근 단면을 만든 뒤, 왼쪽 위에서 오는 빛으로 밝기를 냄(돋을새김). 판의 가는 금 선 안쪽에만 넣음.
# 사용: python3 make_legend_scroll.py <전설 빈 틀 2048> <판 영역 그림(_regions.png)> <out.png> [세기=1.0] [선 굵기 배율=1.0]
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, regp, out = sys.argv[1:4]; K = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0; TK = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
im = cv2.imread(src); H, W = im.shape[:2]; S = W / 2048
plate = cv2.imread(regp, cv2.IMREAD_UNCHANGED); plate = (plate if plate.ndim == 2 else plate[..., :3].max(2)) > 0
inner = ndi.binary_erosion(plate, iterations=int(9 * S))
ys, xs = np.where(plate); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); cx = (x0 + x1) / 2; U = (x1 - x0) / 2      # 단위 U = 판의 반 폭. 좌표 (u, v): u = 가운데에서 옆으로, v = 판 위쪽에서 아래로
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32); m = ndi.binary_erosion(plate, iterations=3).astype(np.float32); sg = W * .035
base = cv2.GaussianBlur(g * m, (0, 0), sg) / np.maximum(cv2.GaussianBlur(m, (0, 0), sg), 1e-3)
hm = np.zeros((H, W), np.float32)
GX, GY, GO = 1.28, 1.16, -.07                                       # 무늬 전체를 판에 꽉 차게 키움(가로, 세로 배율과 세로 옮김)
def stroke(pts, t0, t1):                                           # 굵기가 t0 에서 t1 으로 가늘어지는 선(좌우 대칭으로 두 번)
    for sgn in (1, -1):
        P = np.array([[cx + sgn * u * U * GX, y0 + (v * GY + GO) * U] for u, v in pts])
        for i in range(len(P) - 1):
            t = i / max(1, len(P) - 2); th = max(2, int(round((t0 + (t1 - t0) * t) * S * TK)))
            cv2.line(hm, tuple(np.round(P[i]).astype(int)), tuple(np.round(P[i + 1]).astype(int)), 1.0, th, cv2.LINE_AA)
def bez(p0, c1, c2, p3, n=40):
    t = np.linspace(0, 1, n)[:, None]; p0, c1, c2, p3 = map(np.array, (p0, c1, c2, p3)); return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * c1 + 3 * (1 - t) * t ** 2 * c2 + t ** 3 * p3
def scroll(p0, d0, C, R, a0, dr, turns, t0=26, t1=11, lead=.5):   # 줄기에서 나와(p0, 방향 d0) 중심 C 둘레로 말려 들어가는 소용돌이. a0 = 소용돌이가 시작하는 각도(도), dr = 도는 방향(+1/-1)
    a0 = np.radians(a0); C = np.array(C, float); St = C + R * np.array([np.cos(a0), np.sin(a0)]); tg = dr * np.array([-np.sin(a0), np.cos(a0)])
    d0 = np.array(d0, float); d0 /= np.linalg.norm(d0); ln = np.linalg.norm(St - np.array(p0)) * lead
    b = bez(p0, np.array(p0) + d0 * ln, St - tg * ln, St)
    t = np.linspace(0, 1, 90); a = a0 + dr * 2 * np.pi * turns * t; rho = R * ((1 - t) ** 1.25 * .86 + .14)
    sp = C + np.stack([rho * np.cos(a), rho * np.sin(a)], 1); pts = np.vstack([b, sp[1:]])
    stroke(pts, t0, t1); e = sp[-1]
    for sgn in (1, -1): cv2.circle(hm, (int(round(cx + sgn * e[0] * U * GX)), int(round(y0 + (e[1] * GY + GO) * U))), int(round(t1 * S * TK * .95)), 1.0, -1, cv2.LINE_AA)   # 끝의 둥근 맺음
def leaf(p, ang, ln, wd):                                          # 물방울 모양 잎(채운 것)
    ang = np.radians(ang); a = np.array([np.cos(ang), np.sin(ang)]); n = np.array([-a[1], a[0]]); t = np.linspace(0, 1, 24); prof = np.sin(np.pi * t ** .8) ** .8 * wd / 2
    poly = np.vstack([np.array(p) + a * ln * t[:, None] + n * prof[:, None], (np.array(p) + a * ln * t[:, None] - n * prof[:, None])[::-1]])
    for sgn in (1, -1): cv2.fillPoly(hm, [np.round(np.stack([cx + sgn * poly[:, 0] * U * GX, y0 + (poly[:, 1] * GY + GO) * U], 1)).astype(np.int32)], 1.0, cv2.LINE_AA)
VH = (y1 - y0) / U
stroke([(0, VH * .80), (0, .30)], 30, 22); leaf((0, .34), -90, .30, .13)                 # 가운데 줄기와 꼭대기의 봉오리
scroll((0, .98), (1, .15), (.50, .76), .25, 90, -1, 1.35, 28, 12)                        # 아래의 큰 소용돌이
scroll((0, .66), (.7, -.7), (.36, .40), .185, 90, -1, 1.30, 24, 11)                      # 가운데 소용돌이
scroll((.70, .62), (.35, -1), (.72, .26), .15, 0, -1, 1.25, 20, 10, .45)                 # 바깥 위 소용돌이(큰 소용돌이에서 갈라짐)
scroll((.22, 1.00), (1, .45), (.60, 1.17), .10, -90, 1, 1.10, 18, 9, .45)                # 아래 바깥의 작은 소용돌이
scroll((0, .42), (.6, -.8), (.17, .17), .085, 90, -1, 1.10, 16, 8)                       # 봉오리 옆의 작은 소용돌이
leaf((.04, .80), -28, .20, .075); leaf((.04, .52), -40, .15, .06); leaf((.27, .99), 200, .13, .06); leaf((.78, .52), 20, .13, .055)
h = cv2.GaussianBlur(np.clip(hm, 0, 1), (0, 0), 4.2 * S); h = np.clip(h * 1.35, 0, 1)
gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=5); gy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=5); sh = -(gx * -.55 + gy * -.83); sh /= np.abs(sh).max() + 1e-6
ao = np.clip(cv2.GaussianBlur(h, (0, 0), 13 * S) * 1.5 - h, 0, 1)                         # 선 옆의 부드러운 그늘
L = base + K * (10 * h - 46 * sh * (sh > 0) * 1.0 + 30 * (-sh) * (sh < 0) - 16 * ao)
o = im.copy(); hsv = cv2.cvtColor(o, cv2.COLOR_BGR2HSV).astype(np.float32)
hsv[..., 2][inner] = np.clip(L[inner], 0, 255); hsv[..., 1][inner] = 12; hsv[..., 0][inner] = 118
cv2.imwrite(out, cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)); print('->', out)
