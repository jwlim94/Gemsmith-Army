# 희귀 비늘 갑옷(2026-11-28 밤): Leonardo 가 아래 띠의 가드 모양 회색 판을 "길게"라고 해도 늘리지 않아, 코드로 늘림.
# 판(금 테와 강철 육각 틀 포함)을 오려 양 끝(뾰족한 육각 끝)은 그대로, 가운데만 가로로 늘여 양 끝 마개 바로 안쪽까지 채움.
# 사용: python3 stretch_belt_panel.py <정면 1024> <out.png> <판 x0 x1 y0 y1> <목표 x0 x1> [끝 폭=55]
import sys, cv2, numpy as np
src, out = sys.argv[1:3]; x0, x1, y0, y1, t0, t1 = map(int, sys.argv[3:9]); E = int(sys.argv[9]) if len(sys.argv) > 9 else 55
im = cv2.imread(src); c = im[y0:y1, x0:x1]; L, R, M = c[:, :E], c[:, -E:], c[:, E:-E]
mw = (t1 - t0) - 2 * E; M2 = cv2.resize(M, (mw, M.shape[0]), interpolation=cv2.INTER_CUBIC)
strip = np.hstack([L, M2, R]); o = im.copy(); o[y0:y1, t0:t1] = strip; cv2.imwrite(out, o); print('panel', x1 - x0, '->', t1 - t0)
