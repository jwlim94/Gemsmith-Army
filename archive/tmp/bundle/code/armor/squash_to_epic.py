# 받아 온 정면 갑옷이 영웅 비늘 갑옷보다 크거나 길게 나왔을 때, 영웅의 가로·세로(564 x 479, 왼쪽 위 229,240. 1024 기준)에 맞춰 눌러 다시 요청할 참고 그림을 만든다.
# 사용: python3 squash_to_epic.py <받아 온 정면 1024> <out.png>
import sys, cv2, numpy as np
from scipy import ndimage as ndi
l = cv2.imread(sys.argv[1]); bgc = l[8:40, 8:40].reshape(-1, 3).mean(0); fg = np.abs(l.astype(int) - bgc).sum(2) > 52
lab, n = ndi.label(fg); fg = lab == (np.bincount(lab.ravel())[1:].argmax() + 1); ys, xs = np.where(fg); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
P = 6; crop = l[y0 - P:y1 + 1 + P, x0 - P:x1 + 1 + P]; kx, ky = 564 / (x1 - x0 + 1), 479 / (y1 - y0 + 1)
sq = cv2.resize(crop, (round(crop.shape[1] * kx), round(crop.shape[0] * ky)), interpolation=cv2.INTER_AREA)
bg = np.zeros_like(l); bg[:] = np.median(l[:150].reshape(-1, 3), 0); X, Y = 229 - round(P * kx), 240 - round(P * ky); bg[Y:Y + sq.shape[0], X:X + sq.shape[1]] = sq
cv2.imwrite(sys.argv[2], bg); print('받은 것', x1 - x0, 'x', y1 - y0, '-> 564 x 479, 배율', round(kx, 3), round(ky, 3))
