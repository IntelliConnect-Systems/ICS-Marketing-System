import re, pathlib
IMG = pathlib.Path('images')
OUT = pathlib.Path('carousels')
tex = re.search(r'<svg class="tex".*?</svg>', (IMG/'g3v2.html').read_text(), re.S).group(0)
tex = tex.replace('width="1600" height="900"','width="1080" height="1350"').replace('<rect width="1600" height="900"','<rect width="1080" height="1350"')
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:Montserrat;background:#231F20;color:#e9e4dc;position:relative;overflow:hidden}
.tex{position:absolute;inset:0;opacity:.045}
.top{position:absolute;left:80px;top:96px;right:80px}
.kicker{font-weight:700;font-size:24px;letter-spacing:5px;color:#CB9736;text-transform:uppercase}
h1{font-weight:700;font-size:58px;line-height:1.15;color:#fff;margin-top:16px}
.sub{font-size:26px;color:#bdb5aa;margin-top:18px;line-height:1.4}
.rule{width:110px;height:5px;background:#CB9736;margin-top:26px}
.foot{position:absolute;left:80px;right:80px;bottom:120px;font-size:20px;color:#8f877c;line-height:1.35}
.brand{position:absolute;right:80px;bottom:56px;font-weight:700;font-size:26px;color:#fff}
.brand span{color:#CB9736}
.pg{position:absolute;right:80px;top:100px;font-weight:700;font-size:22px;color:#8f877c}
.body{position:absolute;left:80px;right:80px}
"""
def page(inner, n, total, extra_css='', texture=True):
    pg = f'<div class="pg">{n}/{total}</div>' if n>1 else ''
    return f'<html><head><style>{CSS}{extra_css}</style></head><body>{tex if texture else ""}{inner}{pg}<div class="brand">IntelliConnect <span>Systems</span></div></body></html>'
def cover(photo, kicker, hook, sub, total):
    css = f""".ph{{position:absolute;inset:0;background:url('../../images/{photo}') center/cover}}
.ov{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(35,31,32,.15) 0%,rgba(35,31,32,.35) 40%,rgba(35,31,32,.96) 72%,#231F20 100%)}}
.cv{{position:absolute;left:80px;right:80px;bottom:190px}} .cv h1{{font-size:72px}} .swipe{{font-weight:700;font-size:26px;color:#CB9736;margin-top:30px;letter-spacing:1px}}"""
    inner = f'<div class="ph"></div><div class="ov"></div><div class="cv"><div class="kicker">{kicker}</div><h1>{hook}</h1><div class="rule"></div><div class="sub">{sub}</div><div class="swipe">Swipe &#8594;</div></div>'
    return page(inner,1,total,css,texture=False)
def head(k,h,s=''):
    return f'<div class="top"><div class="kicker">{k}</div><h1>{h}</h1>' + (f'<div class="sub">{s}</div>' if s else '') + '<div class="rule"></div></div>'
def cta(total, line, topic, blurb='Link in bio. We design the network and the smart home together, before the walls close.'):
    css = """.c{position:absolute;left:80px;right:80px;top:330px}.c h1{font-size:66px}.box{margin-top:60px;border:2px solid #CB9736;border-radius:6px;padding:40px 44px;background:rgba(203,151,54,.08)}.box .a{font-weight:700;font-size:34px;color:#fff}.box .b{font-size:26px;color:#bdb5aa;margin-top:14px;line-height:1.4}.web{margin-top:50px;font-size:28px;color:#e9e4dc}.web b{color:#CB9736}"""
    inner = f'<div class="c"><div class="kicker">{topic}</div><h1>{line}</h1><div class="rule"></div><div class="box"><div class="a">Request a Free Consultation</div><div class="b">{blurb}</div></div><div class="web">Full article at <b>intelliconnect.ae</b></div></div>'
    return page(inner,total,total,css)

# ---------- A1 ----------
g1 = (IMG/'g1v2.html').read_text()
svgs = re.findall(r'<svg class="h" width="640" height="470">.*?</svg>', g1, re.S)
def big(svg, idfix):
    s = svg.replace('<svg class="h" width="640" height="470">','<svg width="920" height="676" viewBox="0 0 640 470">')
    return s.replace('id="gl"',f'id="gl{idfix}"').replace('url(#gl)',f'url(#gl{idfix})')
key = '<div class="key"><b>&#9644;</b> Data cable &nbsp;&nbsp; <span style="display:inline-block;width:30px;height:9px;background:#fff;border-radius:50%;vertical-align:middle"></span> Ceiling access point</div>'
kcss = '.body{top:420px}.key{position:absolute;left:80px;bottom:190px;font-size:22px;color:#bdb5aa}.key b{color:#CB9736}'
T=6
a1 = [
 cover('dubai_villa_wifi_access_points_featured.jpg','Villa Wi Fi','Can one router really cover a three floor villa?','Why Wi Fi fails in UAE villas, and how to fix it before the walls close.',T),
 page(head('The typical setup','One router in a ground floor cupboard','The fibre comes in, the provider router goes in, and every floor depends on it.')+f'<div class="body">{big(svgs[0],"a")}</div><div class="foot">Illustrative. Coverage depends on layout, materials and equipment.</div>',2,T,kcss),
 page(head('A designed network','A central rack and a cabled access point in each zone','Every floor, the roof and the garden get full strength.')+f'<div class="body">{big(svgs[1],"b")}</div>{key}<div class="foot">Illustrative. Coverage depends on layout, materials and equipment.</div>',3,T,kcss),
]
row_css = """.row{position:absolute;left:80px;right:80px;background:rgba(255,255,255,.04);border:1px solid #3d3739;border-radius:6px;padding:36px 40px}
.r1{top:400px}.r2{top:790px}.row h2{font-weight:700;font-size:32px;color:#fff}.row .s{font-size:22px;margin-top:8px;color:#bdb5aa;line-height:1.4}
.chain{display:flex;align-items:center;margin-top:44px}.node{width:150px;height:100px;background:#2f2a2b;border:1px solid #CB9736;color:#fff;border-radius:4px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:700;font-size:20px}
.node .b{width:110px;height:12px;background:#444;border-radius:6px;margin-top:12px;overflow:hidden}.node .b i{display:block;height:100%;background:#CB9736}
.link{flex:1;height:0;margin:0 10px;position:relative}.wifi{border-top:4px dashed #D8AF64}.cable{border-top:6px solid #CB9736}.link span{position:absolute;top:-34px;width:100%;text-align:center;font-size:17px;font-weight:700;color:#bdb5aa}"""
def chain(labels, widths, kind, lab):
    out=''
    for i,(l,w) in enumerate(zip(labels,widths)):
        if i: out+=f'<div class="link {kind}"><span>{lab}</span></div>'
        out+=f'<div class="node">{l}<div class="b"><i style="width:{w}%"></i></div></div>'
    return f'<div class="chain">{out}</div>'
a1.append(page(head('Mesh or cable','Speed falls with every wireless hop')+
 '<div class="row r1"><h2>Wireless backhaul</h2><div class="s">Each unit relays the one before it.</div>'+chain(['Rack','Unit 1','Unit 2','Unit 3'],[100,65,38,18],'wifi','Wi Fi hop')+'</div>'+
 '<div class="row r2"><h2>Cabled backhaul</h2><div class="s">Every access point connects straight back to the rack.</div>'+chain(['Rack','AP 1','AP 2','AP 3'],[100,100,100,100],'cable','Cable')+'</div>'+
 '<div class="foot">Illustrative. Real loss per hop varies by product, distance and walls.</div>',4,T,row_css))
q_css = """.list{position:absolute;top:420px;left:80px;right:80px}.q{display:flex;align-items:center;gap:34px;padding:30px 0;border-bottom:1px solid #3d3739}.n{font-weight:700;font-size:48px;color:#CB9736;width:80px;flex:none}.t{font-size:32px;color:#f1ede6;line-height:1.3}
.x{width:60px;height:60px;flex:none;border:3px solid #e08a6c;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#e08a6c;font-weight:700;font-size:30px}"""
qs = ['Where does the central rack go, with power and ventilation?','How many access points, and is each one cabled back to the rack?','Which devices get a cable: cameras, TVs, intercom, the hub?','Is there a separate network for smart devices and guests?','Is there spare conduit to the roof, the garden and the gate?']
a1.append(page(head('Before the walls close','Five questions to ask your contractor')+'<div class="list">'+''.join(f'<div class="q"><div class="n">0{i+1}</div><div class="t">{q}</div></div>' for i,q in enumerate(qs))+'</div><div class="foot">If nobody can answer these, nobody has planned your network.</div>',5,T,q_css))
a1.append(cta(T,'Cable first. Wireless last.','Plan it once'))

# ---------- A2 ----------
T=5
h1 = (IMG/'h1.html').read_text()
cards = re.findall(r'<div class="c"><div class="n">(\d+)</div><div class="t">(.*?)</div><div class="d">(.*?)</div></div>', h1)
grid_css = """.grid{position:absolute;top:400px;left:80px;right:80px;display:grid;grid-template-columns:1fr 1fr;gap:22px}.c{background:rgba(255,255,255,.04);border:1px solid #3d3739;border-top:4px solid #CB9736;border-radius:4px;padding:24px 26px;height:178px}
.c .n{font-weight:700;font-size:30px;color:#CB9736}.c .t{font-weight:700;font-size:25px;color:#fff;margin-top:8px}.c .d{font-size:19px;color:#bdb5aa;margin-top:8px;line-height:1.35}.top h1{font-size:54px}"""
a2 = [cover('dubai_villa_smart_home_handover_featured.jpg','Handover checklist','Who holds the admin login to your smart home?','You, or your installer. Swipe for what a complete handover looks like.',T),
 page(head('Handover checklist','Eight things a complete handover pack includes')+'<div class="grid">'+''.join(f'<div class="c"><div class="n">{n}</div><div class="t">{t}</div><div class="d">{d}</div></div>' for n,t,d in cards)+'</div><div class="foot">Ask for these in the contract, not on handover day.</div>',2,T,grid_css)]
keys_css = """.cols{position:absolute;top:400px;left:80px;right:80px;display:flex;flex-direction:column;gap:30px}.col{background:rgba(255,255,255,.04);border:1px solid #3d3739;border-radius:6px;padding:30px 36px}.col h2{font-weight:700;font-size:32px;color:#fff;display:inline-block;margin-right:18px}
.tag{display:inline-block;font-size:16px;font-weight:700;letter-spacing:2px;padding:7px 12px;border-radius:3px;vertical-align:middle}.bad{background:#4a2a24;color:#e08a6c}.ok{background:#3a3020;color:#D8AF64}
.pair{display:flex;gap:18px;margin-top:22px;align-items:stretch}.role{flex:1;border:1px solid #4a4345;border-radius:4px;padding:20px 22px}.role.gold{border:2px solid #CB9736;background:rgba(203,151,54,.08)}.who{font-weight:700;font-size:24px;color:#fff}.what{font-size:19px;color:#bdb5aa;margin-top:8px;line-height:1.35}.top h1{font-size:56px}"""
def col(title,tag,cls,a,b):
    return f'<div class="col"><h2>{title}</h2><span class="tag {cls}">{tag}</span><div class="pair"><div class="role gold"><div class="who">{a[0]}</div><div class="what">{a[1]}</div></div><div class="role"><div class="who">{b[0]}</div><div class="what">{b[1]}</div></div></div></div>'
a2.append(page(head('Admin access','Who holds the keys to your smart home?')+'<div class="cols">'+
 col('Installer holds the keys','RED FLAG','bad',('Installer: owner and admin','Controls every setting, user and update'),('You: app user','Can use the house, cannot change or move the system'))+
 col('You hold the keys','WHAT TO ASK FOR','ok',('You: owner and admin','Account in your name and email, full control'),('Installer: support user','Added by you, removable by you at any time'))+
 '</div><div class="foot">On an iConnect home, the owner account on the iConnect Hub is in the client\'s name.</div>',3,T,keys_css))
flags=['The installer keeps the only admin login','There is no device list, or it lives in someone\'s head','Network passwords exist only on a sticker inside the rack','Nobody can say what happens during a power cut','Support is "call me anytime" with no written terms']
a2.append(page(head('Before you sign off','Five red flags at smart home handover')+'<div class="list">'+''.join(f'<div class="q"><div class="x">&#10005;</div><div class="t">{f}</div></div>' for f in flags)+'</div><div class="foot">Raise these before handover. They are much harder to fix later.</div>',4,T,q_css))
a2.append(cta(T,'Ask for it in the contract.','Own your system','Link in bio. Every iConnect home is handed over with the owner account in the client\'s name.'))

for name,pages in (('A1',a1),('A2',a2)):
    d=OUT/name; d.mkdir(exist_ok=True)
    for i,h in enumerate(pages,1): (d/f's{i}.html').write_text(h)
print('ok')
