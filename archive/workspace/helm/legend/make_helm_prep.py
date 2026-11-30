# 투구 빈 틀 준비 (2026-11-29): 배경(테두리에서 이어진, 배경색과 비슷한 곳)만 한 색으로, 투구는 원본 그대로 + 볼판 번호 그림
# 사용: python3 make_helm_prep.py <회색 맞춘 그림> <볼판 mask(1,2..)> <out_prep.png>
import sys, numpy as np, cv2
from scipy import ndimage as ndi
src, mk, out = sys.argv[1:4]
a = cv2.imread(src); M = cv2.imread(mk, 0); bgc = np.median(np.concatenate([a[:60].reshape(-1, 3), a[-60:].reshape(-1, 3)]), 0)
near = (np.abs(a.astype(int) - bgc).max(2) < 48) & (a.max(2) > bgc.max() * .78)   # 투구 안 어둠(더 어두움)은 배경이 아님
lab, n = ndi.label(near)
edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); bg = np.isin(lab, edge[edge > 0])
fg = ndi.binary_fill_holes(~bg); fg = ndi.binary_opening(fg, iterations=3); l2, n2 = ndi.label(fg); ar = ndi.sum(fg, l2, range(1, n2 + 1)); fg = l2 == np.argmax(ar) + 1
b = a.copy(); b[~fg] = bgc.round().astype(np.uint8); cv2.imwrite(out, b); cv2.imwrite(out.replace('.png', '_regions.png'), (M * (fg > 0)).astype(np.uint8))
ys, xs = np.where(fg); print('helmet box', xs.min(), xs.max(), ys.min(), ys.max(), 'bg', bgc.round())
