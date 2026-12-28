from PIL import Image,ImageDraw,ImageFont
import pathlib
base=pathlib.Path.home()/"workspace/goals/blog-videoization-and-vtuber-prototype/files/blog-video-prototype/figures-s01"
font="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
def F(s): return ImageFont.truetype(font,s)
def canvas(t,sub=""):
    im=Image.new("RGB",(1920,1080),(247,243,234));d=ImageDraw.Draw(im)
    d.rectangle([0,0,1920,110],fill=(20,33,61));d.text((60,30),t,font=F(48),fill=(247,243,234))
    if sub: d.text((60,130),sub,font=F(32),fill=(90,90,90))
    return im,d
def bars(fname,title,sub,data,unit,src,highlight=None):
    im,d=canvas(title,sub);mx=max(v for _,v in data);y=230
    for lab,v in data:
        d.text((80,y),lab,font=F(38),fill=(20,33,61));w=int(1100*v/mx)
        d.rectangle([80,y+55,80+w,y+110],fill=(178,58,72) if lab==highlight else (31,122,109))
        d.text((100+w,y+58),f"{v:,}{unit}",font=F(36),fill=(20,33,61));y+=165
    d.text((60,1000),src,font=F(28),fill=(120,120,120));im.save(base/fname)
bars("fig8-population.png","市の人口比べ","2025年国勢調査",[("川口市",591712),("草加市",249000),("練馬区",750000),("和光市",83591)],"人","出典：総務省 2025年国勢調査（草加・練馬は概数、要公式確認）","川口市")
bars("fig9-benefit-cost.png","得する分 vs かかる分（年・推定）","中央ケース",[("川口側の得",29),("北側の損",29),("建設・維持費",22),("損＋費用 合計",51)],"億円","出典：運営者試算（前提は概要欄）","損＋費用 合計")
bars("fig10-sensitivity.png","前提で結論がひっくり返る","B/C（1.0が損益分岐）",[("楽観ケース",110),("中央ケース",57),("悲観ケース",30)],"（×0.01）","出典：運営者試算。楽観1.1／中央0.57／悲観0.3","中央ケース")
# timeline
im,d=canvas("川口停車の歩み","確定情報")
events=[("2025年4月","川口市とJR東日本が基本協定"),("総事業費","約431億円、大部分は川口市負担"),("停車見込み","2037〜2040年ごろ"),("2026年12月","JR回答：費用便益は川口市が主体")]
y=260
for a,b in events:
    d.ellipse([120,y,180,y+60],fill=(201,162,39));d.text((230,y),a,font=F(44),fill=(178,58,72));d.text((650,y),b,font=F(42),fill=(20,33,61));y+=170
d.text((60,1000),"出典：川口市・JR東日本公表",font=F(28),fill=(120,120,120));im.save(base/"fig11-timeline.png")
# three ledgers
im,d=canvas("帳簿は3つある","誰の帳簿で見るかで結論が変わる")
cols=[("川口市の帳簿","地価・税収・市民の時間\n→ 説明できる"),("JRの帳簿","運賃は移転が主\n→ ほぼ増えない"),("社会全体の帳簿","北側の損まで入れる\n→ B/C 0.57（推定）")]
for i,(t,b) in enumerate(cols):
    x=70+i*610;d.rounded_rectangle([x,260,x+560,820],36,fill=(20,33,61))
    d.text((x+40,320),t,font=F(44),fill=(201,162,39))
    for j,ln in enumerate(b.split("\n")): d.text((x+40,470+j*90),ln,font=F(40),fill=(247,243,234))
im.save(base/"fig12-three-ledgers.png")
print("ok")
