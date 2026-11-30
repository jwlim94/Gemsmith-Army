"""AI 그림 두 장을 게임용 장비 부품으로 바꾸는 도구 (pixbypix).

입력
  --blank   빈 틀 그림. 보석이 들어갈 자리는 전부 같은 밝은 회색(무늬 없음), 어두운 단색 배경, 정면, 똑바로.
  --grades  같은 틀을 한 보석(루비)으로 꽉 채운 네 자루. 왼쪽부터 일반, 희귀, 영웅, 전설.
  --grid    영역별 칸 정의(JSON). 위에서 아래 순서로, 영역마다 [이름, 열, 행, 첫 칸 번호].
            기사 검: '[["blade",2,5,0],["strip",4,1,10],["grip",1,2,14],["cab",1,1,16]]'
  --gem     채운 그림의 보석 (기본 ruby). 보석마다 따로 뽑았을 때 사용. 결과의 tex 를 그 보석 전용 질감으로 쓴다.
  --height  결과 캔버스 높이 (기본 640). 원본 크기를 살리려면 크게.
  --out     결과 JSON 경로. 같은 이름의 _preview.jpg 도 만든다.

결과 JSON
  w,h      캔버스 크기
  metal    빈 틀 (투명 배경 PNG, data URI)
  ids      영역 지도 (픽셀 값 0=아님, 1..n=영역 번호)
  soft     영역 가장자리를 부드럽게 한 마스크
  tex[4]   등급별 질감 (일반, 희귀, 영웅, 전설). 루비 색으로 저장, 게임에서 보석 색으로 돌림
  regions  [{k,b:[x0,y0,x1,y1],cols,rows,base}]
  ring,pad 흰 테두리 그림과 그 여백 (검 밑에 (-pad,-pad) 위치로 깔기)

게임에서 그리는 법 (세공 화면 pixbypix-forge.html 의 renderArt 참고)
  픽셀마다: 영역 → 주변 네 칸의 보석을 거리로 섞어 색과 등급을 구함 → 등급에 맞는 질감 두 장을 비율로 섞음
  → 색상만 보석 색으로 바꿈 → soft 로 금속 그림 위에 얹음.

사용 예
  python3 import_weapon.py --blank knight_blank.jpg --grades knight_ruby4.jpg \
     --grid '[["blade",2,5,0],["strip",4,1,10],["grip",1,2,14],["cab",1,1,16]]' --out art_knight.json
"""
import argparse, base64, io, json
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi


def cut(path, tol=((14, 14, 14), (22, 18, 14)), min_area=400):
    """배경 지우기: 네 귀퉁이와 변 가운데에서 비슷한 어두운 색을 따라가며 지움. 떨어진 조각도 크면 남김."""
    a = np.asarray(Image.open(path).convert('RGB')).copy(); h, w = a.shape[:2]
    mask = np.zeros((h + 2, w + 2), np.uint8); bg = a.copy()
    for seed in [(3, 3), (w - 4, 3), (3, h - 4), (w - 4, h - 4), (w // 2, 3), (w // 2, h - 4), (3, h // 2), (w - 4, h // 2)]:
        cv2.floodFill(bg, mask, seed, (255, 0, 255), tol[0], tol[1], flags=cv2.FLOODFILL_FIXED_RANGE | (255 << 8) | 4)
    m = (mask[1:-1, 1:-1] == 0).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    return a, np.isin(lab, [i for i in range(1, n) if st[i, 4] > min_area])


def smooth_silhouette(binary, sigma, ss=3):
    """윤곽선을 따라가며 점들을 부드럽게 다듬은 뒤(잔물결 제거, 큰 모양은 유지) 3배 크기로 그려서 줄임 → 계단 없는 가장자리."""
    h, w = binary.shape; big = np.zeros((h * ss, w * ss), np.uint8)
    cs, _ = cv2.findContours(binary.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    for c in cs:
        if len(c) < 40: continue
        pts = c[:, 0, :].astype(np.float32); pts = np.stack([ndi.gaussian_filter1d(pts[:, i], sigma, mode='wrap') for i in (0, 1)], 1)
        cv2.fillPoly(big, [np.round((pts + .5) * ss).astype(np.int32)], 255, lineType=cv2.LINE_AA)
    return cv2.resize(big, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255


def uri(img, fmt, **kw):
    b = io.BytesIO(); img.save(b, fmt, **kw)
    return f'data:image/{fmt.lower()};base64,' + base64.b64encode(b.getvalue()).decode()


# 채운 그림에서 보석 덩어리를 찾는 기준 (OpenCV HSV: 색상 0~179). 다이아몬드는 색이 옅어 "밝고 채도 낮음"으로 찾는다.
GEM_RULE = dict(ruby=lambda h, s, v: ((h < 9) | (h > 168)) & (s > 95) & (v > 70), topaz=lambda h, s, v: (h > 18) & (h < 34) & (s > 90) & (v > 110),
                amethyst=lambda h, s, v: (h > 128) & (h < 152) & (s > 70) & (v > 70), diamond=lambda h, s, v: (s < 60) & (v > 150),
                emerald=lambda h, s, v: (h > 55) & (h < 85) & (s > 90) & (v > 60), amber=lambda h, s, v: (h > 8) & (h < 19) & (s > 110) & (v > 100),
                sapphire=lambda h, s, v: (h > 104) & (h < 126) & (s > 100) & (v > 60), turquoise=lambda h, s, v: (h > 84) & (h < 100) & (s > 80) & (v > 80))


def run(blank, grades, grid, out, height=640, grey_s=46, grey_v=118, gem='ruby', sil_thr=19, outline_v=78, blade_outline_v=None, blade_sat_max=None, blade_fill_inside=False, regions=None):
    # 1. 빈 틀: 배경 제거, 잘라내기
    A, al = cut(blank); ys, xs = np.where(al); X0, Y0, X1, Y1 = xs.min() - 3, ys.min() - 3, xs.max() + 4, ys.max() + 4
    A = A[Y0:Y1, X0:X1]; al = al[Y0:Y1, X0:X1]; H, W = al.shape
    hsv = cv2.cvtColor(A, cv2.COLOR_RGB2HSV); V = hsv[..., 2]; yy, xx = np.mgrid[0:H, 0:W]
    # 2. 회색 자리: 채도 낮고 밝은 픽셀 → 덩어리 → 큰 것부터 영역 수만큼, 위에서 아래로 정렬
    grey = ndi.binary_opening((hsv[..., 1] < grey_s) & (V > grey_v) & al, iterations=2)
    lab, n = ndi.label(grey); sl = ndi.find_objects(lab); areas = ndi.sum(grey, lab, range(1, n + 1))
    # 금속의 밝은 반사도 '채도 낮고 밝은 픽셀'이라 같이 잡힌다. 보석 자리는 꽉 찬 덩어리, 반사는 가늘고 성긴 띠이므로 넓이 x 꽉 찬 정도로 고른다
    solid = np.array([areas[i] / max(1, (sl[i][0].stop - sl[i][0].start) * (sl[i][1].stop - sl[i][1].start)) for i in range(n)]); thick = np.array([min(sl[i][0].stop - sl[i][0].start, sl[i][1].stop - sl[i][1].start) for i in range(n)])
    top = sorted(np.argsort(-(areas * solid * np.minimum(thick, 60)))[:len(grid)], key=lambda i: sl[i][0].start)
    fill = lambda m: ndi.binary_fill_holes(ndi.binary_closing(m, iterations=4))
    R, bbox = [], []
    Vi = V.astype(int); KS = max(Image.open(blank).size) / 1024; gap = max(1, int(round(1.5 * KS))); notout_all = al & (Vi > outline_v)
    # 날만 따로: 톱니·미늘 밑의 어두운 경사면(밝기 55~78)까지 보석 자리로 넣고 싶을 때 --blade-outline-v 를 낮춘다(외곽선은 30 이하, 바탕은 al 로 이미 빠짐)
    notout_blade = notout_all if blade_outline_v is None else al & (Vi > blade_outline_v)
    if blade_sat_max is not None: notout_all = notout_all & (hsv[..., 1] < blade_sat_max); notout_blade = notout_blade & (hsv[..., 1] < blade_sat_max)   # 채도 높은 곳(금)으로는 어느 보석 자리도 번지지 않게(날 → 왕관·가드, 가드 홈 → 금 테). 손잡이 쪽이 금인 전설 검에 씀
    # 미리 만든 영역 지도(--regions): 보석 자리를 직접 찾는 대신, 다른 도구(armor/prep_field.py)가 만든 번호 그림(1, 2, 3 … = grid 의 순서)을 그대로 쓴다. 비늘 밭처럼 어두운 선으로 잘게 나뉜 자리에 씀
    RM = None if regions is None else np.asarray(Image.open(regions).convert('L'))[Y0:Y1, X0:X1]
    for gi, i in enumerate(top if RM is None else []):
        seed = lab == i + 1
        notout = notout_blade if grid[gi][0] == 'blade' else notout_all
        # 보석 자리 전체 = 밝은 가운데(seed)에서 시작해 '어두운 외곽선'에 닿을 때까지의 전부. 자리 안의 경사면은 밝기가 달라도 포함된다.
        # 외곽선에 작은 틈이 있어도 새지 않게, 외곽선 아닌 곳을 조금 깎은 뒤 덩어리를 찾고 다시 부풀린다.
        # 그래도 금속 쪽으로 새서 터무니없이 커지면 밝은 가운데만 쓴다.
        er = ndi.binary_erosion(notout, iterations=gap); l2, _ = ndi.label(er); ks = np.unique(l2[seed & er]); m = ndi.binary_dilation(np.isin(l2, ks[ks > 0]), iterations=gap + 1) & notout
        s_ = sl[i]; box = (s_[0].stop - s_[0].start) * (s_[1].stop - s_[1].start)
        if m.sum() > max(2.6 * seed.sum(), 1.9 * box) or m.sum() < seed.sum() * .6:
            # 새어 나감(예: 손잡이와 위아래 고리 사이에 외곽선이 없음). 밝은 가운데가 차지하는 줄 범위 안으로만 잘라서 다시 본다: 옆으로는 외곽선까지 넓어지고 위아래로는 넘어가지 않는다
            clip = np.zeros_like(m); clip[s_[0].start:s_[0].stop] = True; m2 = m & clip
            l3, _ = ndi.label(m2); k3 = np.unique(l3[seed]); m2 = np.isin(l3, k3[k3 > 0])
            m = m2 if seed.sum() * .6 < m2.sum() < max(2.6 * seed.sum(), 1.9 * box) else seed
        if blade_fill_inside and grid[gi][0] == 'blade':
            # 날 윤곽 안쪽은 전부 보석으로: 미늘 밑의 짙은 그림자나 밑동의 파인 홈처럼 밝기로는 못 잡는 곳도, 검 실루엣 안이고(외곽선 두께만큼 안쪽) 날의 줄 범위 안이며 금색이 아니면 날에 붙인다
            ys_ = np.where(m.any(1))[0]; rowsok = np.zeros_like(m); rowsok[ys_.min():ys_.max() + 1] = True
            cand = ndi.binary_erosion(al, iterations=gap * 2 + 1) & rowsok & (hsv[..., 1] < (blade_sat_max or 80)) & ~m
            l4, _ = ndi.label(cand | m); k4 = np.unique(l4[m]); m = np.isin(l4, k4[k4 > 0])
        if blade_sat_max is not None and grid[gi][0] == 'blade':
            # 금색 옆의 가는 띠 떼기: 금 날개 가드의 윗선에는 채도 낮은 밝은 반사가 길게 있어, 날이 그 반사를 타고 날개 끝까지 번진다(보석 색이 손잡이 위쪽에 칠해짐).
            # 날에서 '가는 부분'(둥근 붓으로 열었을 때 사라지는 곳) 중 금색 바로 옆에 있는 것만 뗀다. 날 끝·미늘처럼 금색에서 먼 뾰족한 곳은 그대로 둔다.
            el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(12 * KS) + 1, int(12 * KS) + 1)); core = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, el) > 0
            goldm = ndi.binary_dilation((hsv[..., 1] >= blade_sat_max + 10) & (V > 90), iterations=int(14 * KS))
            m = m & ~((m & ~ndi.binary_dilation(core, iterations=2)) & goldm); l5, _ = ndi.label(m); k5 = np.unique(l5[seed & m]); m = np.isin(l5, k5[k5 > 0])
        m = ndi.binary_erosion(fill(m), iterations=1)
        R.append(m); ys, xs = np.where(m); bbox.append([int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1])
    if RM is not None:
        for gi in range(len(grid)): m = (RM == gi + 1) & al; R.append(m); ys, xs = np.where(m); bbox.append([int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1])
    ids = np.zeros((H, W), np.uint8)
    for k, m in enumerate(R, 1): ids[m] = k
    # 3. 네 등급 그림: 붉은 덩어리 → x 위치로 네 자루, 자루 안에서는 위에서 아래로 영역과 짝지음
    if grades in (None, '', 'none'):   # 등급 그림 없이 틀만 만들기: 보석 자리 그림은 build_crystal.py 가 채운다 (2026-11-27부터의 기본 순서)
        tex = [A.astype(np.float32).copy() for _ in range(4)]
    else:
        T = np.asarray(Image.open(grades).convert('RGB')); th = cv2.cvtColor(T, cv2.COLOR_RGB2HSV)
        red = GEM_RULE[gem](th[..., 0].astype(int), th[..., 1].astype(int), th[..., 2].astype(int))
        red = ndi.binary_opening(ndi.binary_fill_holes(ndi.binary_closing(red, iterations=3)), iterations=2)
        lab2, n2 = ndi.label(red); sl2 = ndi.find_objects(lab2); ar2 = ndi.sum(red, lab2, range(1, n2 + 1))
        comps = [(sl2[i], i + 1) for i in range(n2) if ar2[i] > 1500]
        cols = [[], [], [], []]
        for s, li in comps: cols[min(3, int(((s[1].start + s[1].stop) / 2) / (T.shape[1] / 4)))].append((s, li))
        tex = []
        for t, cs in enumerate(cols):
            assert len(cs) == len(grid), f'등급 {t}: 보석 덩어리 {len(cs)}개 (영역은 {len(grid)}개). 그림이나 기준 값을 확인하세요.'
            cs.sort(key=lambda c: c[0][0].start); o = np.zeros((H, W, 3), np.float32)
            for k, (s, li) in enumerate(cs):
                m = lab2[s] == li; patch = T[s].copy()
                # 4. 가장자리 바깥으로 안쪽 색을 밀어내 빈틈을 없앤 뒤, 빈 틀의 해당 자리 크기로 늘림
                idx = ndi.distance_transform_edt(~ndi.binary_erosion(m, iterations=7), return_distances=False, return_indices=True); patch = patch[idx[0], idx[1]]
                x0, y0, x1, y1 = bbox[k]; pr = np.asarray(Image.fromarray(patch).resize((x1 - x0, y1 - y0), Image.LANCZOS)).astype(np.float32)
                sel = R[k][y0:y1, x0:x1]; o[y0:y1, x0:x1][sel] = pr[sel]
            tex.append(o)
    # 5. 저장
    rs = lambda a, mode, res=Image.LANCZOS: Image.fromarray(a, mode).resize((w, h), res)
    sc = height / H; w, h = int(W * sc), height
    # 가장자리를 부드럽게: 배경 지우기가 어두운 외곽선을 조금 파먹으므로 1px 넓힌 뒤 흐림 (딱딱한 0/255 알파는 기울이면 계단이 짐)
    a_soft = cv2.GaussianBlur(cv2.dilate(al.astype(np.uint8) * 255, np.ones((3, 3), np.uint8)), (0, 0), 1.1)
    im = np.dstack([A, a_soft])
    # 윤곽 다시 그리기: AI 그림의 바깥 외곽선은 해상도가 낮아 계단이 진다. 결과 크기로 키운 뒤 윤곽을 매끈하게 다듬고,
    # 그 윤곽을 따라 일정한 굵기의 어두운 선을 새로 그려 원래의 거친 외곽선을 덮는다. 크게 보여도 가장자리가 깨지지 않는다.
    k = sc
    # 실루엣: 배경색과 다른 픽셀 전부(어두운 외곽선 포함). 귀퉁이 색을 배경으로 본다.
    full = np.asarray(Image.open(blank).convert('RGB'))[Y0:Y1, X0:X1].astype(np.float32); bgc = np.median(full[:6, :6].reshape(-1, 3), 0)
    diff = np.abs(cv2.GaussianBlur(full, (0, 0), 1.0) - bgc).max(2)
    # sil_thr 가 9처럼 낮으면 그림 둘레의 옅은 그림자까지 잡혀 윤곽이 물결친다
    sil = ndi.binary_fill_holes(ndi.binary_opening(diff > sil_thr, iterations=1)); lab_s, n_s = ndi.label(sil)
    if n_s > 1: sil = np.isin(lab_s, [i + 1 for i, a_ in enumerate(ndi.sum(sil, lab_s, range(1, n_s + 1))) if a_ > 400])
    sil = ndi.binary_fill_holes(ndi.binary_closing(sil, iterations=2))
    m_up = np.asarray(Image.fromarray(sil.astype(np.uint8) * 255, 'L').resize((w, h), Image.LANCZOS)) > 127
    sm_soft = smooth_silhouette(m_up, sigma=7 * max(1, k)); sm = (sm_soft > .5).astype(np.uint8)
    el_ = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    inner = cv2.GaussianBlur(cv2.erode(sm, el_(max(2, int(round(4.2 * k))))).astype(np.float32), (0, 0), 0.8)
    band = np.clip(sm_soft - inner, 0, 1)[..., None]
    A_up = np.asarray(Image.fromarray(A, 'RGB').resize((w, h), Image.LANCZOS)).astype(np.float32)
    A_up = A_up * (1 - band) + np.array([24, 18, 30], np.float32) * band
    metal_img = Image.fromarray(np.dstack([A_up, sm_soft * 255]).clip(0, 255).astype(np.uint8), 'RGBA')
    meta = dict(w=w, h=h, metal=uri(metal_img, 'PNG', optimize=True), ids=uri(rs(ids, 'L', Image.NEAREST), 'PNG', optimize=True),
                soft=uri(rs((ndi.gaussian_filter((ids > 0).astype(np.float32), 1.0) * 255).astype(np.uint8), 'L'), 'PNG', optimize=True),
                tex=[uri(rs(t.clip(0, 255).astype(np.uint8), 'RGB'), 'WEBP', quality=92) for t in tex],
                regions=[dict(k=g[0], b=[v * sc for v in bbox[i]], cols=g[1], rows=g[2], base=g[3]) for i, g in enumerate(grid)])
    # 흰 테두리 + 남색 선을 미리 그려 둠 (상자와 같은 스티커 테두리). 게임에서는 이 그림을 검 밑에 깔기만 하면 됨
    kk = h / 640; pad = int(round(18 * kk)); alpha_s = np.asarray(metal_img)[..., 3]
    big = np.zeros((h + 2 * pad, w + 2 * pad), np.uint8); big[pad:pad + h, pad:pad + w] = sm * 255
    el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    wm = smooth_silhouette(cv2.dilate(big, el(int(round(8 * kk)))) > 0, sigma=5 * max(1, k))
    ink = smooth_silhouette(cv2.dilate(big, el(int(round(12 * kk)))) > 0, sigma=5 * max(1, k))
    ring = np.zeros(big.shape + (4,), np.float32)
    for c, (iv, wv) in enumerate(((27, 255), (16, 255), (53, 255))): ring[..., c] = iv * (1 - wm) + wv * wm
    ring[..., 3] = 255 * np.maximum(ink, wm)
    meta['ring'] = uri(Image.fromarray(ring.astype(np.uint8), 'RGBA'), 'PNG', optimize=True); meta['pad'] = pad
    json.dump(meta, open(out, 'w'))
    sheet = Image.new('RGB', (W * 5 + 60, H + 20), (122, 47, 240)); base = Image.fromarray(im, 'RGBA'); sheet.paste(base, (10, 10), base)
    for t in range(4):
        c = im.copy(); c[..., :3][ids > 0] = tex[t][ids > 0]; ci = Image.fromarray(c, 'RGBA'); sheet.paste(ci, (10 + (t + 1) * (W + 10), 10), ci)
    sheet.save(out.replace('.json', '_preview.jpg'), quality=90)
    print('영역', [(g[0], b) for g, b in zip(grid, bbox)], '캔버스', (w, h))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--blank', required=True); ap.add_argument('--grades', default='none')
    ap.add_argument('--grid', required=True); ap.add_argument('--out', required=True); ap.add_argument('--height', type=int, default=640); ap.add_argument('--grey-v', type=int, default=118, help='보석 자리로 보는 최소 밝기. 금속이 밝은 회색이면 150 정도로 올림'); ap.add_argument('--grey-s', type=int, default=46); ap.add_argument('--regions', default=None, help='미리 만든 영역 번호 그림(빈 틀과 같은 크기, 0 = 없음, 1.. = grid 순서)'); ap.add_argument('--blade-fill-inside', action='store_true', help='날 윤곽 안쪽의 짙은 그림자·홈까지 전부 보석 자리로 넣음'); ap.add_argument('--blade-sat-max', type=int, default=None, help='보석 자리가 번질 수 있는 최대 채도. 손잡이 쪽이 금인 전설 검일 때 80'); ap.add_argument('--blade-outline-v', type=int, default=None, help='날 안에서 외곽선으로 보는 밝기 한계(기본 78). 톱니 밑 어두운 경사면까지 보석으로 채우려면 50 정도로 낮춤'); ap.add_argument('--gem', default='ruby', help='채운 그림의 보석: ' + ', '.join(GEM_RULE))
    a = ap.parse_args(); run(a.blank, a.grades, json.loads(a.grid), a.out, a.height, grey_s=a.grey_s, grey_v=a.grey_v, gem=a.gem, blade_outline_v=a.blade_outline_v, blade_sat_max=a.blade_sat_max, blade_fill_inside=a.blade_fill_inside, regions=a.regions)
