# 병사 투구를 얼굴형에 맞게 자르기 (2026-11-29). 이마 띠 아래에서 병사 머리 윤곽(+여유) 밖으로 나온 부분과 턱 쪽 투구 안 어둠 조각을 잘라냄.
# 4배로 키워서 매끈한 곡선으로 자르고, 잘린 곳에만 금테 + 어두운 윤곽을 그린 뒤 다시 줄임.
# 사용: python3 clip_helm_to_face.py <wear.json> <out.json> [앞 여유 px] [뒤 여유 px] [띠 아래 y(리그)]
import sys, json, io, base64, numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
src, out = sys.argv[1:3]; MF = float(sys.argv[3]) if len(sys.argv) > 3 else 2; MB = float(sys.argv[4]) if len(sys.argv) > 4 else 7; BAND = float(sys.argv[5]) if len(sys.argv) > 5 else -197
W = json.load(open(src)); R = json.load(open('/home/claude/armor/rig_soldier.json'))['parts']['head']; S = 4
dec = lambda u: Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')
w, h = W['w'], W['h']; P = np.asarray(dec(W['piece']).resize((w * S, h * S), Image.LANCZOS)).astype(np.float32)
hd = np.asarray(dec(R['src']).resize((round(R['w'] * S), round(R['h'] * S)), Image.LANCZOS))[..., 3] / 255.
hx, hy = (R['ox'] - R['w'] * R['fx'] - W['ox']) * S, (R['oy'] - R['h'] * R['fy'] - W['oy']) * S
Hm = np.zeros((h * S, w * S), np.float32); x0, y0 = int(round(hx)), int(round(hy))
xs0, ys0 = max(0, -x0), max(0, -y0); xe, ye = min(hd.shape[1], w * S - x0), min(hd.shape[0], h * S - y0)
Hm[y0 + ys0:y0 + ye, x0 + xs0:x0 + xe] = hd[ys0:ye, xs0:xe]; head = Hm > .5
cx = (np.where(head)[1].min() + np.where(head)[1].max()) / 2
dist = ndi.distance_transform_edt(~head) / S
yy, xx = np.mgrid[0:h * S, 0:w * S]; band = (BAND - W['oy']) * S
low = yy > band + 3 * S
keep = ~low | (dist <= np.where(xx > cx, MF, MB))
a = P[..., 3] / 255.; v = P[..., :3].max(2)
dark = low & (v < 60) & (a > .5) & (xx > cx - 6 * S) & (head | (yy > band + 22 * S))   # 턱 쪽 투구 안 어둠(머리 밖 턱 아래 조각 포함)
dark = ndi.binary_opening(dark, iterations=S)
keep &= ~dark
FRONT_END = float(sys.argv[6]) if len(sys.argv) > 6 else 0
if FRONT_END:
    PL = np.asarray(dec(W['mx']).resize((w * S, h * S), Image.NEAREST))[..., 2] > 60; PL = ndi.binary_dilation(PL, iterations=5 * S)   # 볼판(+금테)은 빼고
    keep &= ~((xx > cx + 4 * S) & (yy > band + FRONT_END * S) & ~PL)   # 앞 막대 아래 끝을 턱 위에서 끝냄
keep = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 1.5 * S) > .5    # 매끈하게
na = a * keep
now = (na > .5).astype(np.uint8)
cnts, _ = cv2.findContours(now, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
was = ndi.binary_dilation(a > .5, iterations=2 * S)
img = P[..., :3].copy()
for c in cnts:
    pts = c[:, 0, :]
    for i in range(len(pts)):
        x, y = pts[i]; xo = min(w * S - 1, x + 3); yo = min(h * S - 1, y + 3)
        cut = (not keep[y, x] or not keep[min(h*S-1,y+2*S), x] or not keep[y, min(w*S-1,x+2*S)] or not keep[y, max(0,x-2*S)]) and low[y, x] and a[y, x] > .5
        if cut:
            cv2.circle(img, (int(x), int(y)), int(1.1 * S), (28, 22, 26), -1, lineType=cv2.LINE_AA)
for c in cnts:   # 금 안쪽 줄
    pts = c[:, 0, :]
    for x, y in pts:
        if low[y, x] and (not keep[min(h*S-1,y+2*S), x] or not keep[y, min(w*S-1,x+2*S)] or not keep[y, max(0,x-2*S)]):
            nx, ny = cx - x, (band + 40 * S) - y; L = max(1, (nx * nx + ny * ny) ** .5)
            gx, gy = int(x + nx / L * 2.2 * S), int(y + ny / L * 2.2 * S)
            if 0 <= gx < w * S and 0 <= gy < h * S and keep[gy, gx]: cv2.circle(img, (gx, gy), int(.8 * S), (205, 168, 90), -1, lineType=cv2.LINE_AA)
out_rgba = np.dstack([img, na * 255]).clip(0, 255).astype(np.uint8)
Pn = Image.fromarray(out_rgba).resize((w, h), Image.LANCZOS)
MX = np.asarray(dec(W['mx'])).copy(); kk = cv2.resize(keep.astype(np.float32), (w, h), interpolation=cv2.INTER_AREA); MX[..., 2] = (MX[..., 2] * kk).astype(np.uint8)
def uri(im):
    b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
W['piece'] = uri(Pn); W['mx'] = uri(Image.fromarray(MX)); json.dump(W, open(out, 'w')); Pn.save(out.replace('.json', '_piece.png')); print('ok')
