# 투구의 병사용 자료 (2026-11-29). 앞뒤가 같은(대칭) 투구는 정면 그림 그대로를 병사 옆모습으로 씀.
# 조각의 회색 머리띠 픽셀마다 정면 틀의 머리띠 어느 자리에서 보석 색을 가져올지 적음. 병사는 오른쪽을 보므로 조각의 오른쪽 끝 = 앞 = 세공 화면 머리띠의 왼쪽 끝.
# 사용: python3 export_helm_wear.py <틀.json> <배경 정리한 정면 prep.png> <regions.png> <out.json> [폭(리그 픽셀, 기본 196)] [높이]
# 2026-11-29: 천 투구는 돔이 높아 병사 머리 위에 붕 떠 보였음 → 기본 회색 투구(내용 185 x 99)와 같은 크기로: 폭 190, 높이 104 (세로로 약 15% 눌림)
import sys, json, io, base64, numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
fj, prep, regp, out = sys.argv[1:5]; TW = int(sys.argv[5]) if len(sys.argv) > 5 else 196; TH = int(sys.argv[6]) if len(sys.argv) > 6 else 0   # TH: 높이를 따로 정하면 세로로 눌러 맞춤(기본 투구 높이에 맞추기)
M = json.load(open(fj)); dec = lambda u, m: np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(m))
FM = dec(M['ids'], 'L') == 1; cols = np.where(FM.any(0))[0]; yc = np.array([np.where(FM[:, c])[0].mean() for c in cols], np.float32); hh = np.array([FM[:, c].sum() for c in cols], np.float32)
a = np.asarray(Image.open(prep).convert('RGB')).astype(int); bg = np.median(np.concatenate([a[:20].reshape(-1, 3), a[-20:].reshape(-1, 3)]), 0)
sil = np.abs(a - bg).max(2) > 25; sil = ndi.binary_opening(sil, iterations=2); lab, n = ndi.label(sil); ar = ndi.sum(sil, lab, range(1, n + 1)); sil = ndi.binary_fill_holes(lab == np.argmax(ar) + 1)
band = (np.asarray(Image.open(regp).convert('L')) > 0) & sil   # 영역 그림(번호 그림)에서 0이 아닌 곳 = 머리띠
ys, xs = np.where(sil); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
A = np.dstack([a.astype(np.uint8), (cv2.GaussianBlur(sil.astype(np.float32), (0, 0), 1.0) * 255).astype(np.uint8)])[y0:y1, x0:x1]; bm = band[y0:y1, x0:x1]
PH, PW = bm.shape; bx = np.where(bm.any(0))[0]; L, R = bx.min(), bx.max()
yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
top = np.array([np.where(bm[:, x])[0].min() if bm[:, x].any() else 0 for x in range(PW)], np.float32); bot = np.array([np.where(bm[:, x])[0].max() if bm[:, x].any() else 1 for x in range(PW)], np.float32)
fu = np.clip((R - xx) / max(1, R - L), 0, 1); fv = np.clip((yy - top[None, :]) / np.maximum(1, bot - top)[None, :], 0, 1)
ci = np.clip((fu * (len(cols) - 1)).round().astype(int), 0, len(cols) - 1); sx = cols[ci].astype(np.float32); sy = yc[ci] + (fv - .5) * hh[ci] * .7
lum = A[..., :3].astype(np.float32).mean(2); rel = np.clip(lum / np.percentile(lum[bm], 70), .55, 1.12)
th = TH or round(PH * TW / PW); rs = lambda v, i: cv2.resize(v.astype(np.float32), (TW, th), interpolation=i)
T = Image.fromarray(A, 'RGBA').resize((TW, th), Image.LANCZOS)
def std_grey(Timg, mask, V=170, Sat=12, Hue=115):   # 빈 띠 표준 회색(갑옷과 같은 값)
    B = np.asarray(Timg).copy(); hv = cv2.cvtColor(B[..., :3], cv2.COLOR_RGB2HSV).astype(np.float32); mm = mask & (B[..., 3] > 0); vv = hv[..., 2]
    k = V / max(1, np.median(vv[mm])); hv[..., 2][mm] = np.clip(vv[mm] * k, 0, 235); hv[..., 1][mm] = Sat; hv[..., 0][mm] = Hue
    B[..., :3] = np.where(mm[..., None], cv2.cvtColor(hv.astype(np.uint8), cv2.COLOR_HSV2RGB), B[..., :3]); return Image.fromarray(B, 'RGBA')
T = std_grey(T, rs(bm, cv2.INTER_AREA) > .5)
mk = rs(bm, cv2.INTER_AREA); mxs = rs(sx, cv2.INTER_AREA); mys = rs(sy, cv2.INTER_AREA); rl = rs(rel, cv2.INTER_AREA)
enc = lambda v: np.dstack([(v.astype(int) >> 8), (v.astype(int) & 255)]).astype(np.uint8)
mx = Image.fromarray(np.dstack([enc(np.clip(mxs.round(), 0, M['w'] - 1)), np.clip(mk * 255, 0, 255).astype(np.uint8)])); my = Image.fromarray(np.dstack([enc(np.clip(mys.round(), 0, M['h'] - 1)), np.clip((rl - .5) * 400, 0, 255).astype(np.uint8)]))
def uri(im):
    b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
R0 = json.load(open('/home/claude/armor/rig_soldier.json'))['parts']['helmet']   # 지금 병사 회색 투구와 같은 자리(아래 가운데 기준)
NC = M['regions'][0]['cols']; SP = int(round(len(cols) / NC * .55))
json.dump(dict(kind='helm', spread=SP, full=1, w=TW, h=th, fx=.5, fy=1.0, ox=float(R0['ox']), oy=float(R0['oy']), piece=uri(T), mx=uri(mx), my=uri(my)), open(out, 'w'))
print('helm wear', out, (TW, th), 'band px', int((mk > .5).sum()), 'spread', SP)
