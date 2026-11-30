import json, datetime
themes = {
 "Forge": dict(code="A", title="FORGE", ko="대장장이 판타지", desc="화로의 따뜻한 빛, 두드린 금속 질감. 재질 블록과 가장 자연스럽게 어울림.",
   bg="#1d1613", ink="#f3e9dd", muted="#c9b8a6", acc="#f0a24a", frameBg="#2b211c", frameLine="#6b5546", slot="#3a2d26",
   outline="#120c0a", flat=False,
   rar={"일반":("#8a7a6c","none","#c9b8a6"),"희귀":("#4aa3df","0 0 10px #4aa3df88","#7cc3f0"),"영웅":("#b06ee8","0 0 12px #b06ee8aa","#cfa2f5"),"전설":("#f5c542","0 0 16px #f5c542cc","#f5c542")},
   mats={"iron":dict(b="#7b8189",h="#b4bac2",s="#4c5157",a="#d9dde2",d="#33373c"),
         "feather":dict(b="#e9e2d0",h="#fffaf0",s="#b8ad94",a="#8a7a5c",d="#6f6450"),
         "crystal":dict(b="#2f6f8f",h="#bff0ff",s="#1d4458",a="#5fc4e8",d="#14303e"),
         "ember":dict(b="#8a2f14",h="#ffd166",s="#561a0a",a="#ff7a2f",d="#3a1206"),
         "magnet":dict(b="#5b5f66",h="#e8ecef",s="#3a3d42",a="#d6453d",d="#2a2c30"),
         "gravity":dict(b="#1a1426",h="#fff3c4",s="#0e0a16",a="#f0a24a",d="#0e0a16")},
   pros=["철·돌·나무·불씨 재질과 세계관이 바로 연결됨","\"두드려서 만든다\"는 제작 행위와 잘 맞음","따뜻한 톤이라 오래 봐도 편함"],
   cons=["판타지 대장간 게임이 많아 첫인상이 평범할 수 있음","희귀 블록의 화려함은 다른 안보다 약함"]),
 "Alchemy": dict(code="B", title="ALCHEMY", ko="연금술 · 마법 실험실", desc="빛나는 결정과 신비한 재료. 어두운 배경 위 네온 발광.",
   bg="#141127", ink="#ece8ff", muted="#b4acd8", acc="#5ee6d0", frameBg="#1f1a3a", frameLine="#4b4380", slot="#2a2450",
   outline="#0a0816", flat=False,
   rar={"일반":("#6c6699","none","#b4acd8"),"희귀":("#3ee0c8","0 0 12px #3ee0c899","#5ee6d0"),"영웅":("#d46cff","0 0 14px #d46cffaa","#e3a2ff"),"전설":("#ffe36e","0 0 20px #ffe36ecc, 0 0 6px #ff7ad9","#ffe36e")},
   mats={"iron":dict(b="#5d6a8a",h="#a9b6d8",s="#3a4462",a="#9ff3ff",d="#262d45"),
         "feather":dict(b="#b9c4ff",h="#f2f4ff",s="#7f8bd1",a="#5ee6d0",d="#4c568f"),
         "crystal":dict(b="#3b2a8f",h="#e6ddff",s="#231861",a="#a98bff",d="#170f42"),
         "ember":dict(b="#7a1a5c",h="#ffe36e",s="#4a0e38",a="#ff5fa8",d="#2e0823"),
         "magnet":dict(b="#3a3f63",h="#dfe6ff",s="#262a45",a="#5ee6d0",d="#1b1e33"),
         "gravity":dict(b="#0b0718",h="#ffffff",s="#05030c",a="#d46cff",d="#05030c")},
   pros=["희귀·전설 블록 연출이 가장 화려함 (뽑는 재미 극대화)","발광 효과로 등급 구분이 한눈에 보임","각인 같은 마법적 옵션과 설정이 잘 맞음"],
   cons=["철·나무·돌 같은 평범한 재질이 세계관에서 어색할 수 있음","발광 효과가 많으면 화면이 산만해질 수 있음"]),
 "Arcade": dict(code="C", title="ARCADE", ko="레트로 아케이드", desc="테트리스 블록 같은 밝은 원색과 굵은 외곽선. 가볍고 캐주얼한 톤.",
   bg="#f6f1e6", ink="#1b1b22", muted="#4a4a55", acc="#d63b2f", frameBg="#ffffff", frameLine="#1b1b22", slot="#e6dfd0",
   outline="#1b1b22", flat=True,
   rar={"일반":("#1b1b22","none","#4a4a55"),"희귀":("#1f6fd6","4px 4px 0 #1f6fd6","#1f5fb8"),"영웅":("#8a3fd1","4px 4px 0 #8a3fd1","#7a35bb"),"전설":("#d63b2f","4px 4px 0 #f2b705","#b8301f")},
   mats={"iron":dict(b="#8d99a8",h="#d3dae3",s="#5f6b7a",a="#ffffff",d="#5f6b7a"),
         "feather":dict(b="#ffe066",h="#fff6c2",s="#e0b300",a="#ffffff",d="#e0b300"),
         "crystal":dict(b="#3db5ff",h="#c9ecff",s="#1f6fd6",a="#ffffff",d="#1f6fd6"),
         "ember":dict(b="#ff6b35",h="#ffd0b8",s="#d63b2f",a="#ffe066",d="#d63b2f"),
         "magnet":dict(b="#e8463c",h="#ffc2bd",s="#b8301f",a="#ffffff",d="#b8301f"),
         "gravity":dict(b="#5a2ca0",h="#f2b705",s="#3b1a70",a="#ff8fd1",d="#3b1a70")},
   pros=["가장 단순해서 솔로 개발로 만들기 쉬움","블록·칸 배치 퍼즐 느낌이 직관적으로 전달됨","밝아서 스크린샷·썸네일에서 눈에 잘 띔"],
   cons=["캐주얼해 보여서 깊은 전략 게임 느낌은 약함","재질의 질감(철, 나무 등) 표현이 제한적"]),
}
blocks=[("iron","철","일반"),("feather","깃털","일반"),("crystal","수정","희귀"),("ember","불씨","희귀"),("magnet","자석","영웅"),("gravity","중력핵","전설")]
order=list(themes)
TPL=open('/home/claude/tpl.html',encoding='utf-8').read()
for i,name in enumerate(order):
    t=themes[name]
    cfg=dict(outline=t["outline"],flat=t["flat"],mats=t["mats"],rar={k:list(v) for k,v in t["rar"].items()},blocks=[list(b) for b in blocks],slot=t["slot"])
    html=TPL
    for k,v in dict(TITLE=t["title"],CODE=t["code"],KO=t["ko"],DESC=t["desc"],BG=t["bg"],INK=t["ink"],MUTED=t["muted"],ACC=t["acc"],FRAMEBG=t["frameBg"],FRAMELINE=t["frameLine"]).items():
        html=html.replace("%%"+k+"%%",v)
    html=html.replace("%%PROS%%","".join(f'<li>{p}</li>' for p in t["pros"]))
    html=html.replace("%%CONS%%","".join(f'<li>{p}</li>' for p in t["cons"]))
    html=html.replace("%%CFG%%",json.dumps(cfg,ensure_ascii=False))
    fn="Main.dc.html" if i==0 else f"{name}.dc.html"
    open(f"/home/claude/canvas/project/{fn}","w",encoding="utf-8").write(html)
now=datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
W,H=880,820
canvas={"v":3,"createdOnFiles":{"v":1,"at":now},"title":"pixbypix 블록 컨셉 비교","launch":{"view":"canvas"},"pages":[],
 "boards":{("Main.dc.html" if i==0 else f"{n}.dc.html"):{"x":i*(W+80),"y":0,"w":W,"h":H,"title":f"{themes[n]['code']}. {themes[n]['ko']}"} for i,n in enumerate(order)},
 "order":["Main.dc.html","Alchemy.dc.html","Arcade.dc.html"],
 "notes":{"t":{"x":0,"y":-300,"text":"pixbypix 블록 아트 컨셉 3안","kind":"title1","maxW":3*W+160}},"designSystems":[]}
json.dump(canvas,open("/home/claude/canvas/project/canvas.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
