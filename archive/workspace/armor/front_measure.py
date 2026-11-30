# 정면 갑옷 그림의 크기를 영웅 비늘 갑옷(기준)과 비교한다: 가로, 세로, 윤곽이 다른 넓이(기준 넓이에 대한 %). 모두 1024 기준.
# 사용: python3 front_measure.py <정면 그림> ...        (기준: scale_chibi_blank_2048.jpg = 가로 564, 세로 479, x 229~793, y 240~719)
import sys, cv2, numpy as np
from scipy import ndimage as ndi
def sil(p, N=1024):
    im = cv2.resize(cv2.imread(p), (N, N), interpolation=cv2.INTER_AREA); bgc = im[8:40, 8:40].reshape(-1, 3).mean(0)
    fg = np.abs(im.astype(int) - bgc).sum(2) > 52; lab, n = ndi.label(fg); return ndi.binary_fill_holes(lab == (np.bincount(lab.ravel())[1:].argmax() + 1))
a = sil('/home/claude/armor/scale_chibi_blank_2048.jpg')
for p in sys.argv[1:]:
    m = sil(p); ys, xs = np.where(m); print(p, 'x', xs.min(), xs.max(), 'y', ys.min(), ys.max(), '가로', xs.max() - xs.min(), '세로', ys.max() - ys.min(), '윤곽 차이 %', round(100 * (a ^ m).sum() / a.sum(), 1))
