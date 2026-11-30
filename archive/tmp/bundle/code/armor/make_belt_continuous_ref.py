# 정면 갑옷의 허리띠 보석 띠를 세 토막(사이에 금 테, 육각 판 양 끝에 빈 구석)이 아니라 왼쪽 끝에서 오른쪽 끝까지 한 줄로 이어지게 바꾼 참고 그림 (2026-11-28).
# 세 토막의 위 끝·아래 끝을 2차 곡선으로 이어 그 사이를 통째로 보석 재질로 채우고, 위아래에 가는 금 테를 그림. 가운데 육각 틀의 빗변은 띠에 덮여 사라짐 → Leonardo 가 깨끗이 다시 칠함.
# 사용: python3 make_belt_continuous_ref.py <정면 2048> <허리띠 영역 그림(_regions.png)> <등급 재질 2x2 그림> <out.png> [out 크기=1024]
import sys, cv2, numpy as np
from scipy import ndimage as ndi
src, regp, tierp, out = sys.argv[1:5]; OUT = int(sys.argv[5]) if len(sys.argv) > 5 else 1024
im = cv2.imread(src); H, W = im.shape[:2]; S = W / 2048; m = cv2.imread(regp, cv2.IMREAD_UNCHANGED); m = (m if m.ndim == 2 else m[..., :3].max(2)) > 0
xs = np.where(m.any(0))[0]; top = np.array([np.where(m[:, x])[0].min() for x in xs], float); bot = np.array([np.where(m[:, x])[0].max() for x in xs], float)
x0, x1 = xs.min(), xs.max(); XA = np.arange(W); ok = (xs > x0 + 30 * S) & (xs < x1 - 30 * S)                       # 토막 끝의 둥근 부분은 빼고 맞춤
T = np.polyval(np.polyfit(xs[ok], ndi.median_filter(top, 41)[ok], 2), XA); B = np.polyval(np.polyfit(xs[ok], ndi.median_filter(bot, 41)[ok], 2), XA)
YY, XX = np.mgrid[0:H, 0:W]; band = (YY >= T[None, :]) & (YY <= B[None, :]) & (XX >= x0) & (XX <= x1)
band = cv2.GaussianBlur(band.astype(np.float32), (0, 0), 7 * S) > .5                                                  # 양 끝을 둥글게
Tm = cv2.imread(tierp); th, tw = Tm.shape[:2]; mat = Tm[int(th * .672):int(th * .857), int(tw * .08):int(tw * .43)]    # 영웅 칸의 판 안쪽
ys_, xs_ = np.where(band); a0, a1, b0, b1 = ys_.min(), ys_.max() + 1, xs_.min(), xs_.max() + 1; w, h = b1 - b0, a1 - a0
sh = int(mat.shape[1] / 4.5); strip = mat[(mat.shape[0] - sh) // 2:(mat.shape[0] - sh) // 2 + sh]; tex = cv2.resize(strip, (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32)
o = im.astype(np.float32); mm = band[a0:a1, b0:b1]; d = ndi.distance_transform_edt(mm); tex *= (.6 + .4 * np.clip(d / (8 * S), 0, 1))[..., None]; sub = o[a0:a1, b0:b1]; sub[mm] = tex[mm]
rim = ndi.binary_dilation(band, iterations=int(7 * S)) & ~band; o[rim] = (70, 170, 226)                                # 가는 금 테
edge = ndi.binary_dilation(band, iterations=int(10 * S)) & ~ndi.binary_dilation(band, iterations=int(7 * S)); o[edge] *= .3
cv2.imwrite(out, cv2.resize(np.clip(o, 0, 255).astype(np.uint8), (OUT, OUT), interpolation=cv2.INTER_AREA)); print('띠', b0, b1, a0, a1, '->', out)
