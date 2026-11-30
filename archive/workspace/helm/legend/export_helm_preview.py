# 병사에 씌운 투구 그림(Leonardo, 병사 + 투구)에서 투구(얼굴 포함)를 오려 병사용 자료로 만듦 (2026-11-29, 전설 투구 미리보기)
# 얼굴까지 같이 오려서 병사 머리 대신 그림(hideHead). 보석 자리 연결은 아직 없음(mx 비어 있음).
# 그림 → 리그 좌표: 몸통 폭(그림 204px = 리그 121px)과 몸통 아래 끝(그림 y866 = 리그 -17), 몸통 가운데(그림 x517 = 리그 -1)로 맞춤
import sys, json, io, base64, numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
src, out = sys.argv[1:3]
a = np.asarray(Image.open(src).convert('RGB')); ai = a.astype(int); bg = np.median(ai[:40, :40].reshape(-1, 3), 0)
fg = np.abs(ai - bg).max(2) > 45; fg = ndi.binary_opening(fg, iterations=1); lab, n = ndi.label(fg); ar = ndi.sum(fg, lab, range(1, n + 1)); fg = ndi.binary_fill_holes(lab == np.argmax(ar) + 1)
hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV).astype(int); gold = (hsv[..., 0] > 15) & (hsv[..., 0] < 35) & (hsv[..., 1] > 90) & (hsv[..., 2] > 120)
H, W = fg.shape; Y0, Y1 = 630, 725; cut = np.full(W, np.nan)
for x in range(W):
    g = np.where(gold[Y0:Y1, x])[0]
    if len(g): cut[x] = Y0 + g.max() + 6          # 금 테 아래 검은 윤곽선까지
xs = np.arange(W); ok = ~np.isnan(cut); cut = np.interp(xs, xs[ok], ndi.median_filter(cut[ok], 9))
m = fg & (np.arange(H)[:, None] <= cut[None, :])
m = ndi.binary_opening(m, iterations=1); lab, n = ndi.label(m); ar = ndi.sum(m, lab, range(1, n + 1)); m = lab == np.argmax(ar) + 1
ys, xs_ = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs_.min(), xs_.max() + 1
s = 121 / 204; cx, by = 517, 866
al = (cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8) * 255).astype(np.uint8)
P = Image.fromarray(np.dstack([a, al])[y0:y1, x0:x1], 'RGBA'); tw, th = round((x1 - x0) * s), round((y1 - y0) * s); P = P.resize((tw, th), Image.LANCZOS)
ox = -1 + (x0 - cx) * s; oy = -17 + (y0 - by) * s            # 왼쪽 위 모서리의 리그 좌표 (fx=fy=0)
def uri(im):
    b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
z = Image.new('RGBA', (tw, th), (0, 0, 0, 0))
json.dump(dict(kind='helm', hideHead=1, spread=1, full=1, w=tw, h=th, fx=0.0, fy=0.0, ox=float(ox), oy=float(oy), piece=uri(P), mx=uri(z), my=uri(z)), open(out, 'w'))
P.save(out.replace('.json', '_piece.png')); print('piece', (tw, th), 'at', round(ox, 1), round(oy, 1))
