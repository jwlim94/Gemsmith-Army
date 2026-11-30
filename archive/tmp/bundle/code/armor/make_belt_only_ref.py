# 허리띠만 보석 띠로 하기로 함(2026-11-28). 보석 띠 그림에서 어깨 띠의 붉은 막대를 둘레의 금색으로 메워 "허리띠만" 인 참고 그림을 만든다.
# 사용: python3 make_belt_only_ref.py <보석 띠 그림 1024> <out.png>
import sys, cv2, numpy as np
from scipy import ndimage as ndi
im = cv2.imread(sys.argv[1])[..., :3].copy(); H, W = im.shape[:2]; hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
bgc = im[8:40, 8:40].reshape(-1, 3).mean(0); fg = np.abs(im.astype(int) - bgc).sum(2) > 52; ys, xs = np.where(fg); y0, y1 = ys.min(), ys.max()
x0, x1 = xs.min(), xs.max(); FX = (np.arange(W)[None, :] - x0) / (x1 - x0) * np.ones((H, 1))
red = ((h < 7) | (h > 166)) & (s > 110) & (v > 70) & ((FX < .2) | (FX > .8)); red[int(y0 + (y1 - y0) * .58):] = False; red[:int(y0 + (y1 - y0) * .1)] = False   # 양옆 어깨 띠 구역의 붉은 것만
m = ndi.binary_dilation(ndi.binary_closing(red, iterations=3), iterations=6).astype(np.uint8) * 255
cv2.imwrite(sys.argv[2], cv2.inpaint(im, m, 9, cv2.INPAINT_TELEA)); print('메운 넓이', int((m > 0).sum()))
