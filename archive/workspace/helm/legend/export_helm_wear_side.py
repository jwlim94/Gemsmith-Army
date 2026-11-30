# 투구 옆모습 → 병사 자료 (2026-11-29, 스파르탄식 투구). 얼굴 구멍은 투명으로 뚫어 병사 얼굴이 보이게, 볼판 픽셀마다 세공 화면 정면 볼판(cheekL, 위→아래 칸)에서 색을 가져올 자리를 적음.
# 병사는 오른쪽을 보므로 보이는 볼은 병사의 오른뺨 = 정면 그림의 왼쪽 볼판(cheekL).
# 리그에 놓기: 얼굴 구멍 윗변(이마 띠 아래)을 눈 위(BROW_Y), 차양 앞 끝을 얼굴 앞(FRONT_X), 목 가리개 뒤 끝을 뒤통수 뒤(BACK_X)에 맞춤
# 사용: python3 export_helm_wear_side.py <정면 틀.json> <옆 prep.png> <옆 regions.png> <옆 opening.png> <out.json> [BACK_X FRONT_X BROW_Y]
import sys, json, io, base64, numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
fj, prep, regp, opp, out = sys.argv[1:6]; BACK_X, FRONT_X, BROW_Y = (float(v) for v in sys.argv[6:9]) if len(sys.argv) > 8 else (-80., 88., -197.)
M = json.load(open(fj)); dec = lambda u, m: np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(m))
FM = dec(M['ids'], 'L') == 1; fys, fxs = np.where(FM); fy0, fy1 = fys.min(), fys.max()
frow = {y: (np.where(FM[y])[0].min(), np.where(FM[y])[0].max()) for y in range(fy0, fy1 + 1) if FM[y].any()}
a = cv2.cvtColor(cv2.imread(prep), cv2.COLOR_BGR2RGB); bgc = a[5, 5].astype(int)
fg = ndi.binary_fill_holes(np.abs(a.astype(int) - bgc).max(2) > 20); fg = ndi.binary_opening(fg, iterations=2); lab, n = ndi.label(fg); ar = ndi.sum(fg, lab, range(1, n + 1)); fg = lab == np.argmax(ar) + 1
op = cv2.imread(opp, 0) > 128; P = cv2.imread(regp, 0) == 1
alpha = fg & ~op
ys, xs = np.where(fg); Y0, Y1, X0, X1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
oys, oxs = np.where(op); brow = oys.min(); front = X1 - 1; back = X0
s = (FRONT_X - BACK_X) / (front - back)
import os
if os.environ.get('SCALE'): s = float(os.environ['SCALE'])   # 크기 고정(뒤쪽을 밀어 폭이 바뀌어도 투구 크기는 그대로): 차양 앞 끝을 FRONT_X 에 맞춤
# 볼판 픽셀 → 정면 cheekL 자리
pys, pxs = np.where(P); py0, py1 = pys.min(), pys.max()
sx = np.zeros(a.shape[:2], np.float32); sy = np.zeros(a.shape[:2], np.float32)
for y in range(py0, py1 + 1):
    r = np.where(P[y])[0]
    if not len(r): continue
    v = (y - py0) / max(1, py1 - py0); yf = int(round(fy0 + v * (fy1 - fy0))); yf = min(frow, key=lambda k: abs(k - yf)); lo, hi = frow[yf]
    u = (r - r.min()) / max(1, r.max() - r.min()); sx[y, r] = lo + u * (hi - lo); sy[y, r] = yf
lum = a.astype(np.float32).mean(2); rel = np.clip(lum / np.percentile(lum[P], 70), .55, 1.12)
crop = lambda v: v[Y0:Y1, X0:X1]; tw, th = round((X1 - X0) * s), round((Y1 - Y0) * s)
rs = lambda v, i: cv2.resize(crop(v).astype(np.float32), (tw, th), interpolation=i)
al = (cv2.GaussianBlur(alpha.astype(np.float32), (0, 0), 1.0) * 255).astype(np.uint8)
T = Image.fromarray(np.dstack([crop(a), crop(al)]), 'RGBA').resize((tw, th), Image.LANCZOS)
mk = rs(P, cv2.INTER_AREA); enc = lambda v: np.dstack([(v.astype(int) >> 8), (v.astype(int) & 255)]).astype(np.uint8)
mx = Image.fromarray(np.dstack([enc(np.clip(rs(sx, cv2.INTER_NEAREST).round(), 0, M['w'] - 1)), np.clip(mk * 255, 0, 255).astype(np.uint8)]))
my = Image.fromarray(np.dstack([enc(np.clip(rs(sy, cv2.INTER_NEAREST).round(), 0, M['h'] - 1)), np.clip((rs(rel, cv2.INTER_AREA) - .5) * 400, 0, 255).astype(np.uint8)]))
def uri(im):
    b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
ox = (FRONT_X - (front - X0) * s) if os.environ.get('SCALE') else (BACK_X - (back - X0) * s); oy = BROW_Y - (brow - Y0) * s
cellh = (fy1 - fy0) / M['regions'][0]['rows']
json.dump(dict(kind='helm', spread=int(cellh * .25), full=1, w=tw, h=th, fx=0.0, fy=0.0, ox=float(ox), oy=float(oy), piece=uri(T), mx=uri(mx), my=uri(my)), open(out, 'w'))
T.save(out.replace('.json', '_piece.png')); print('piece', (tw, th), 'scale', round(s, 3), 'at', round(ox, 1), round(oy, 1))
