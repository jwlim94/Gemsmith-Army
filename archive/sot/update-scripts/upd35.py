import re
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read()
def rep(o,n):
    global s; assert s.count(o)==1,o[:60]; s=s.replace(o,n)
rep('버전 1.25 · 최종 수정 2026-11-28','버전 1.26 · 최종 수정 2026-11-28')
m=re.search(r'<h4 id="armor-belt-gems">.*?</h4>',s,re.S); h=m.group(0)
s=s.replace(h,h+'''
  <p style="border-left:4px solid #16a34a;padding:8px 12px;background:rgba(22,163,74,.08)"><strong>허리띠 규칙 (모든 방어구, 확정 2026-11-28 밤, 사용자):</strong> 허리띠는 <strong>위 띠 + 아래 띠 두 줄</strong>. <strong>위 띠는 갑옷 재질·장식 그대로</strong>(전설 = 금, 천 = 갈색 가죽), <strong>아래 띠가 몸통을 한 바퀴 두르는 보석 자리</strong>(빈판에서는 무늬 없는 차분한 회색). 버클 하나·가운데 판 하나처럼 앞에만 있는 자리는 X(옆모습에서 안 보임). 정면과 옆모습 모두 같은 높이로 이어짐</p>''',1)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>모든 방어구: 허리띠 위 띠는 그대로, 아래 띠가 한 바퀴 두르는 보석 자리</strong></td><td>병사 옆모습에서도 보석 색이 보여야 함. 갑옷마다 같은 패턴</td></tr>''')
open(SOT,'w',encoding='utf-8').write(s); print('ok')
