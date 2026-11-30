# 허리띠만 보석인 갑옷의 병사용 자료(export_armor_wear.py 의 허리띠 판). 옆모습 조각의 연회색 허리띠 픽셀마다 정면 틀의 허리띠 어느 자리에서 보석 색을 가져올지를 적는다.
# 가로: 세공 화면에서 왼쪽 → 오른쪽으로 보이는 허리띠가 병사의 앞 → 뒤로 그대로 이어짐(정면 왼쪽 반 = 병사의 앞쪽 반, 오른쪽 반 = 등 쪽 반. 가슴판 때는 옆구리에서 양 끝이 만나 끊겼음).
#       정면 허리띠는 세 토막이라 토막 사이의 금 테는 건너뛰고 보석이 있는 열만 이어서 씀.  세로: 띠의 두께 안에서 그대로.
# 사용: WID=n_short python3 export_armor_wear_belt.py <허리띠가 영역인 틀.json> <옆모습 빈 조각> <out.json>
import sys, os, json, io, base64, cv2
fj, piece, out = sys.argv[1:4]; sys.argv = [sys.argv[0], piece, '/tmp/x.gif', '/tmp/x.jpg']
exec(open('armor_side_assemble.py', encoding='utf8').read().split('tail=tail.replace')[0])
M = json.load(open(fj)); dec = lambda u, m: np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(m)); FM = dec(M['ids'], 'L') == 1
cols = np.where(FM.any(0))[0]; yc = np.array([np.where(FM[:, c])[0].mean() for c in cols], np.float32); hh = np.array([FM[:, c].sum() for c in cols], np.float32)
pa = np.asarray(P).astype(np.float32); PH, PW = pa.shape[:2]; hsv = cv2.cvtColor(pa[..., :3].astype(np.uint8), cv2.COLOR_RGB2HSV).astype(int); sil = pa[..., 3] > 200
yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
bm = sil & (hsv[..., 1] < 75) & (hsv[..., 2] > 105) & ((hsv[..., 0] > 95) | (hsv[..., 1] < 30)) & (yy > PH * .80)   # 회색 띠(연보라빛 회색까지; 금은 색상이 달라 빠짐); bm = ndi.binary_closing(ndi.binary_opening(bm, iterations=2), iterations=3)
if os.environ.get('MODE') == 'gold':                                                       # 띠 회색이 강철과 비슷할 때(희귀 비늘): 맨 아래 두 금 줄 사이를 열마다 잡음
    gd = sil & (hsv[..., 0] > 12) & (hsv[..., 0] < 38) & (hsv[..., 1] > 50) & (hsv[..., 2] > 110); bm = np.zeros_like(sil); y0g = int(PH * .78); cs, ts, bs = [], [], []
    for x in range(PW):
        g = np.where(gd[y0g:, x])[0]
        if len(g) < 3: continue
        runs = np.split(g, np.where(np.diff(g) > 3)[0] + 1)
        if len(runs) < 2: continue
        cs.append(x); ts.append(runs[-2][-1] + y0g); bs.append(runs[-1][0] + y0g)
    cs = np.array(cs); ts = ndi.median_filter(np.array(ts, float), 31); bs = ndi.median_filter(np.array(bs, float), 31); okk = (bs - ts) > PH * .02
    XA_ = np.arange(PW); TT = np.interp(XA_, cs[okk], ts[okk]); BB = np.interp(XA_, cs[okk], bs[okk])
    for x in XA_: bm[int(TT[x] + 2):int(BB[x] - 1), x] = True
    bm &= ndi.binary_erosion(sil, iterations=4) & ~gd
ys, xs = np.where(bm); B0, B1 = ys.min(), ys.max()
rowl = np.array([np.where(sil[y])[0].min() if sil[y].any() else 0 for y in range(PH)], np.float32)[:, None]; rowr = np.array([np.where(sil[y])[0].max() if sil[y].any() else PW - 1 for y in range(PH)], np.float32)[:, None]
fu = np.clip((rowr - xx) / np.maximum(1, rowr - rowl), 0, 1)   # 한 방향으로 곧게: 조각의 앞 가장자리 = 정면 허리띠의 왼쪽 끝, 뒤 가장자리 = 오른쪽 끝(끊기는 곳 없음)
fv = np.clip((yy - B0) / max(1, B1 - B0), 0, 1)
ci = np.clip((fu * (len(cols) - 1)).round().astype(int), 0, len(cols) - 1); sx = cols[ci].astype(np.float32); sy = yc[ci] + (fv - .5) * hh[ci] * .7
lum = pa[..., :3].mean(2); rel = np.clip(lum / np.percentile(lum[bm], 70), .55, 1.12)
T = IM['torso']; tw, th = T.size; rs = lambda a, i: cv2.resize(a.astype(np.float32), (tw, th), interpolation=i)
# 빈 띠 색 통일(2026-11-28 밤): 그림마다 회색 띠의 밝기·색이 달라(전설 V164, 천 V116) 병사 위의 빈 띠 색이 갑옷마다 달랐음 → 띠 픽셀을 같은 표준 회색(밝기 중앙값 170, 채도 12, 색상 115)으로 바꾸고 원래 명암만 남김
def std_grey(Timg, mask, V=170, Sat=12, Hue=115):
    A = np.asarray(Timg).copy(); hv = cv2.cvtColor(A[..., :3], cv2.COLOR_RGB2HSV).astype(np.float32); mm = mask & (A[..., 3] > 0)
    if mm.sum() < 5: return Timg
    vv = hv[..., 2]; k = V / max(1, np.median(vv[mm])); hv[..., 2][mm] = np.clip(vv[mm] * k, 0, 235); hv[..., 1][mm] = Sat; hv[..., 0][mm] = Hue
    A[..., :3] = np.where(mm[..., None], cv2.cvtColor(hv.astype(np.uint8), cv2.COLOR_HSV2RGB), A[..., :3]); return Image.fromarray(A, 'RGBA')
_bm_small = cv2.resize(bm.astype(np.float32), (tw, th), interpolation=cv2.INTER_AREA) > .5
T = std_grey(T, _bm_small)
mk = rs(bm, cv2.INTER_AREA); mxs = rs(sx, cv2.INTER_AREA); mys = rs(sy, cv2.INTER_AREA); rl = rs(rel, cv2.INTER_AREA); (fx, fy), (ox, oy) = A['torso']
enc = lambda v: np.dstack([(v.astype(int) >> 8), (v.astype(int) & 255)]).astype(np.uint8)
mx = Image.fromarray(np.dstack([enc(np.clip(mxs.round(), 0, M['w'] - 1)), np.clip(mk * 255, 0, 255).astype(np.uint8)])); my = Image.fromarray(np.dstack([enc(np.clip(mys.round(), 0, M['h'] - 1)), np.clip((rl - .5) * 400, 0, 255).astype(np.uint8)]))
def uri(im):
    b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
NCELL = M['regions'][0]['cols']; SPREAD = int(round(len(cols) / NCELL * .55))                            # 평균 낼 반폭 = 보석 한 칸 너비의 0.55배: 깎인 면(밝고 어두운 줄무늬)은 평균되어 사라지고, 칸 사이의 색 변화는 남음
json.dump(dict(spread=SPREAD, full=1, w=tw, h=th, fx=float(fx), fy=float(fy), ox=float(ox), oy=float(oy), piece=uri(T), mx=uri(mx), my=uri(my)), open(out, 'w'))
print('spread', SPREAD); print('wear', out, 'piece', T.size, 'belt px', int((mk > .5).sum()), 'front belt cols', len(cols))
