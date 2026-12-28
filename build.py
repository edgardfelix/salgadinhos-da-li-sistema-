#!/usr/bin/env python3
"""Salgadinhos da Li, Almancil, Algarve. Sistema interativo de encomendas.
Jiro Build free reference: SaaS dashboard. React Bits adaptados vanilla:
SplitText, Aurora, Particles, Spotlight, Tilted, ScrollReveal failsafe,
Magnet, ShinyText, marquee. Som opcional desligado."""
import base64, io, os
from PIL import Image, ImageEnhance, ImageFilter
BASE = os.path.dirname(os.path.abspath(__file__))

def img(name, box, w=760, bright=1.06):
    im = Image.open(os.path.join(BASE, 'fotos', name)).convert('RGB')
    W, H = im.size
    im = im.crop((int(box[0]*W), int(box[1]*H), int(box[2]*W), int(box[3]*H)))
    im = ImageEnhance.Brightness(im).enhance(bright)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im = ImageEnhance.Color(im).enhance(1.08)
    if im.width > w:
        im = im.resize((w, int(im.height*w/im.width)), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(2, 70, 3))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=60, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

I = {
 'logo':   img('DginqvnD9xm.jpg', (.285,.015,.725,.285), 380, 1.02),
 'mesa':   img('DginqvnD9xm.jpg', (.16,.30,1,.86), 720),
 'coxinha':img('DginqvnD9xm.jpg', (.20,.40,.78,.72), 540),
 'kits':   img('DhbDbeSjNnx.jpg', (.30,.20,.99,.90), 980, 1.03),
 'prato':  img('DhbDbeSjNnx.jpg', (.315,.235,.505,.435), 460, 1.04),
 'chef':   img('DhbDbeSjNnx.jpg', (.005,.02,.30,.66), 460, 1.03),
 'pao':    img('Dgp6mB6iZFb.jpg', (.10,.20,1,.97), 540),
 'burger': img('DhSXP7DAb68.jpg', (.02,.30,1,.86), 540),
 'pizza':  img('DhJPmOnjT__.jpg', (.02,.24,1,.88), 540),
 'donuts': img('DhGIemkHDPd.jpg', (.0,.27,1,.82), 540),
}
WA = 'https://wa.me/351919829285?text=Ol%C3%A1%21%20Vi%20a%20demonstra%C3%A7%C3%A3o%20do%20sistema%20de%20encomendas%20e%20quero%20saber%20mais.'

html = r'''<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Salgadinhos da Li | Sistema de encomendas automáticas no Algarve</title>
<meta name="description" content="Demonstração interativa: atendimento automático no WhatsApp, orçamentos, agenda, folha de encomenda, planilha, calendário, MB Way, produção e fidelização, ligados ao site e às ferramentas que já usa.">
<link rel="canonical" href="https://salgadinhos-da-li-sistema.vercel.app/">
<meta property="og:title" content="Salgadinhos da Li | Sistema de encomendas">
<meta property="og:description" content="Do pedido no WhatsApp à produção organizada, sem perder o histórico nem o controlo.">
<meta property="og:type" content="website"><meta property="og:url" content="https://salgadinhos-da-li-sistema.vercel.app/">
<meta property="og:image" content="__MESA__">
<meta name="theme-color" content="#1d0f06">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%231d0f06'/%3E%3Ctext x='32' y='44' font-size='34' text-anchor='middle' fill='%23f26d21' font-family='Georgia'%3ELi%3C/text%3E%3C/svg%3E">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FoodEstablishment","name":"Salgadinhos da Li","servesCuisine":"Salgadinhos artesanais","telephone":"+351919829285","address":{"@type":"PostalAddress","addressLocality":"Almancil","addressRegion":"Algarve","addressCountry":"PT"}}</script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
:root{--bg:#1d0f06;--bg2:#2a1608;--card:rgba(255,243,224,.06);--line:rgba(255,190,110,.22);
--cream:#fff3e0;--mut:#e8c9a8;--orange:#f26d21;--gold:#ffb347;--red:#c1272d;--green:#25d366;--wa:#0b141a}
html{scroll-behavior:smooth}body{background:var(--bg);color:var(--cream);font-family:Georgia,'Times New Roman',serif;overflow-x:hidden}
body::before{content:'';position:fixed;inset:0;background:radial-gradient(900px 500px at 85% -5%,rgba(242,109,33,.28),transparent 60%),radial-gradient(800px 500px at -10% 30%,rgba(255,179,71,.16),transparent 60%),linear-gradient(180deg,#1d0f06,#2a1608 45%,#1d0f06);z-index:-2}
#particles{position:fixed;inset:0;z-index:-1;pointer-events:none;opacity:.75}
#loader{position:fixed;inset:0;background:#1d0f06;z-index:99;display:grid;place-items:center;transition:opacity .45s;font-size:1.4rem;color:var(--gold)}
#loader.done{opacity:0;pointer-events:none}
.wrap{max-width:1240px;margin:0 auto;padding:0 20px}
header{position:sticky;top:0;z-index:50;backdrop-filter:blur(14px);background:rgba(29,15,6,.78);border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;gap:18px;padding:10px 0}
.nav img.logo{height:52px;border-radius:12px;object-fit:cover}
.nav nav{display:flex;gap:18px;margin-left:auto;font-family:Arial,sans-serif;font-size:.92rem}
.nav nav a{color:var(--mut);text-decoration:none}.nav nav a:hover{color:var(--gold)}
.btn{display:inline-block;background:linear-gradient(135deg,var(--orange),#d94f04);color:#fff;border:0;border-radius:12px;
padding:14px 24px;font-family:Arial,sans-serif;font-weight:700;font-size:1rem;cursor:pointer;text-decoration:none;
box-shadow:0 10px 30px rgba(242,109,33,.35);transition:transform .25s,box-shadow .25s}
.btn:hover{transform:translateY(-2px);box-shadow:0 16px 38px rgba(242,109,33,.5)}
.btn.ghost{background:rgba(255,243,224,.08);border:1px solid var(--line);color:var(--cream);box-shadow:none}
.btn.small{padding:9px 16px;font-size:.9rem}
.btn.green{background:linear-gradient(135deg,#1faa55,#128c4a)}
#soundBtn{background:none;border:1px solid var(--line);color:var(--mut);border-radius:10px;padding:8px 12px;cursor:pointer;font-family:Arial,sans-serif}
.hero{padding:64px 0 30px;display:grid;grid-template-columns:1.05fr .95fr;gap:44px;align-items:center}
.eyebrow{font-family:Arial,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);font-size:.8rem;font-weight:700}
h1{font-size:clamp(2.4rem,5.4vw,4.1rem);line-height:1.06;margin:16px 0}
h1 .w{display:inline-block;opacity:0;transform:translateY(26px) rotate(2deg);animation:rise .8s forwards}
@keyframes rise{to{opacity:1;transform:none}}
.shiny{background:linear-gradient(100deg,#ffb347,#fff3e0,#f26d21,#ffb347);background-size:220% 100%;
-webkit-background-clip:text;background-clip:text;color:transparent;animation:shine 4s linear infinite}
@keyframes shine{to{background-position:-220% 0}}
.lead{font-size:1.16rem;color:var(--mut);line-height:1.65;max-width:560px}
.heroBtns{display:flex;gap:14px;margin:28px 0;flex-wrap:wrap}
.heroNote{font-family:Arial,sans-serif;color:var(--mut);font-size:.92rem}
.heroNote b{color:var(--gold)}
.stage{position:relative;perspective:1100px}
.dash{background:linear-gradient(160deg,rgba(255,243,224,.12),rgba(255,243,224,.04));border:1px solid var(--line);
border-radius:22px;padding:18px;backdrop-filter:blur(12px);box-shadow:0 34px 80px rgba(0,0,0,.5);transform-style:preserve-3d;transition:transform .35s}
.dashTop{display:flex;justify-content:space-between;align-items:center;font-family:Arial,sans-serif;font-size:.85rem;color:var(--mut);margin-bottom:12px}
.dot{width:9px;height:9px;border-radius:50%;background:var(--green);display:inline-block;margin-right:6px;animation:pulse 1.6s infinite}
@keyframes pulse{50%{opacity:.35}}
.dash img.main{width:100%;height:230px;object-fit:cover;border-radius:14px}
.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px}
.kpi{background:rgba(29,15,6,.55);border:1px solid var(--line);border-radius:14px;padding:12px;font-family:Arial,sans-serif}
.kpi b{font-size:1.35rem;color:var(--gold);display:block}.kpi span{font-size:.78rem;color:var(--mut)}
.floatCard{position:absolute;background:rgba(29,15,6,.92);border:1px solid var(--line);border-radius:14px;padding:12px 16px;
font-family:Arial,sans-serif;font-size:.88rem;box-shadow:0 18px 44px rgba(0,0,0,.5);animation:floaty 5s ease-in-out infinite}
.floatCard b{color:var(--gold)}
.fc1{left:-26px;top:38px}.fc2{right:-14px;bottom:56px;animation-delay:1.4s}
@keyframes floaty{50%{transform:translateY(-11px)}}
.marquee{overflow:hidden;border-block:1px solid var(--line);padding:14px 0;margin:36px 0 8px;background:rgba(255,243,224,.03)}
.marquee div{display:flex;gap:44px;white-space:nowrap;font-family:Arial,sans-serif;font-weight:700;letter-spacing:.08em;color:var(--mut);animation:mq 26s linear infinite;width:max-content}
@keyframes mq{to{transform:translateX(-50%)}}
section{padding:58px 0}
h2{font-size:clamp(1.9rem,3.6vw,2.7rem);line-height:1.15;margin:12px 0 14px}
.sub{color:var(--mut);line-height:1.65;max-width:760px;font-size:1.05rem}
.reveal{opacity:0;transform:translateY(34px);transition:opacity .85s,transform .85s}
.reveal.in{opacity:1;transform:none}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:30px}
.step{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px;cursor:pointer;transition:.3s;position:relative;overflow:hidden}
.step:hover{transform:translateY(-4px);border-color:var(--orange)}
.step .n{font-family:Arial,sans-serif;font-weight:800;color:var(--orange);font-size:.85rem;letter-spacing:.14em}
.step h3{margin:8px 0 6px;font-size:1.08rem}.step p{color:var(--mut);font-size:.94rem;line-height:1.5}
.step::after{content:'';position:absolute;inset:0;background:radial-gradient(320px circle at var(--mx,50%) var(--my,50%),rgba(255,179,71,.16),transparent 65%);opacity:0;transition:.3s}
.step:hover::after{opacity:1}
.panel{background:linear-gradient(165deg,rgba(255,243,224,.09),rgba(255,243,224,.03));border:1px solid var(--line);
border-radius:20px;padding:20px;backdrop-filter:blur(10px);transition:box-shadow .4s,border-color .4s}
.panel.hot{border-color:var(--gold);box-shadow:0 0 0 2px rgba(255,179,71,.55),0 24px 60px rgba(242,109,33,.35)}
.panel h3{font-size:1.22rem;margin-bottom:4px}
.panel .hint{font-family:Arial,sans-serif;color:var(--mut);font-size:.86rem;line-height:1.5;margin-bottom:14px}
.tag{display:inline-block;font-family:Arial,sans-serif;font-size:.72rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;
color:#1d0f06;background:var(--gold);border-radius:8px;padding:3px 9px;margin-bottom:10px}
.simGrid{display:grid;grid-template-columns:370px 1fr;gap:20px;margin-top:30px;align-items:start}
.phone{background:var(--wa);border-radius:26px;border:1px solid rgba(255,255,255,.14);overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.55)}
.phoneHead{background:#1f2c34;padding:13px 16px;display:flex;gap:12px;align-items:center;font-family:Arial,sans-serif}
.phoneHead img{width:42px;height:42px;border-radius:50%;object-fit:cover}
.phoneHead b{display:block;font-size:.98rem}.phoneHead span{font-size:.8rem;color:#8fd6a8}
#chat{height:430px;overflow-y:auto;padding:16px 13px;display:flex;flex-direction:column;gap:9px;
background:radial-gradient(500px 300px at 80% 0,rgba(37,211,102,.08),transparent),#0b141a;font-family:Arial,sans-serif}
.msg{max-width:84%;padding:10px 13px;border-radius:13px;font-size:.93rem;line-height:1.48;animation:pop .35s;white-space:pre-line}
@keyframes pop{from{opacity:0;transform:translateY(8px) scale(.97)}}
.msg.bot{background:#1f2c34;align-self:flex-start;border-top-left-radius:4px}
.msg.me{background:#005c4b;align-self:flex-end;border-top-right-radius:4px}
.msg.sys{background:rgba(255,179,71,.16);border:1px solid rgba(255,179,71,.4);align-self:center;text-align:center;font-size:.84rem}
.typing{align-self:flex-start;background:#1f2c34;border-radius:13px;padding:12px 16px;display:flex;gap:5px}
.typing i{width:7px;height:7px;border-radius:50%;background:#9fb3bd;animation:tp 1s infinite}
.typing i:nth-child(2){animation-delay:.18s}.typing i:nth-child(3){animation-delay:.36s}
@keyframes tp{40%{transform:translateY(-5px);opacity:1}0%,100%{opacity:.4}}
.quick{display:flex;flex-wrap:wrap;gap:8px;padding:11px 13px;background:#111b21}
.quick button{background:rgba(37,211,102,.13);border:1px solid rgba(37,211,102,.55);color:#b9f4cd;border-radius:10px;
padding:8px 13px;font-family:Arial,sans-serif;font-size:.88rem;cursor:pointer;transition:.25s}
.quick button:hover{background:rgba(37,211,102,.3);transform:translateY(-1px)}
.chatInput{display:flex;gap:9px;padding:11px 13px;background:#111b21}
.chatInput input{flex:1;background:#2a3942;border:0;border-radius:11px;color:#fff;padding:12px 14px;font-size:.95rem;outline:none}
.chatInput button{background:var(--green);border:0;border-radius:11px;padding:0 18px;font-weight:800;cursor:pointer;color:#06281a}
.rightCol{display:grid;gap:20px}
.calcRow{display:flex;align-items:center;gap:13px;padding:11px 0;border-bottom:1px dashed rgba(255,190,110,.18)}
.calcRow img{width:56px;height:56px;border-radius:12px;object-fit:cover}
.calcRow .info{flex:1}.calcRow b{display:block;font-size:1rem}
.calcRow small{color:var(--mut);font-family:Arial,sans-serif;font-size:.82rem;line-height:1.4;display:block}
.stepper{display:flex;align-items:center;gap:9px;font-family:Arial,sans-serif}
.stepper button{width:32px;height:32px;border-radius:9px;border:1px solid var(--line);background:rgba(255,243,224,.08);color:var(--cream);font-size:1.05rem;cursor:pointer}
.stepper b{min-width:22px;text-align:center}
.price{font-family:Arial,sans-serif;font-weight:800;color:var(--gold);min-width:74px;text-align:right}
.calcCtl{display:grid;grid-template-columns:1fr 1fr 1fr;gap:13px;margin-top:16px;font-family:Arial,sans-serif}
.calcCtl label{font-size:.82rem;color:var(--mut);display:block;margin-bottom:6px}
.calcCtl select{width:100%;background:#2a1608;color:var(--cream);border:1px solid var(--line);border-radius:11px;padding:12px;font-size:.95rem}
.totals{margin-top:16px;background:rgba(29,15,6,.55);border:1px solid var(--line);border-radius:14px;padding:15px 17px;font-family:Arial,sans-serif}
.totals div{display:flex;justify-content:space-between;padding:4px 0;color:var(--mut)}
.totals .grand{border-top:1px solid var(--line);margin-top:8px;padding-top:11px;color:var(--cream);font-size:1.22rem;font-weight:800}
.totals .grand span:last-child{color:var(--gold)}
.agenda{display:grid;grid-template-columns:repeat(4,1fr);gap:11px;font-family:Arial,sans-serif}
.day{background:rgba(29,15,6,.5);border:1px solid var(--line);border-radius:14px;padding:12px}
.day b{display:block;margin-bottom:9px;font-size:.92rem}
.slot{display:block;width:100%;text-align:center;padding:8px 4px;margin:6px 0;border-radius:9px;border:1px solid rgba(37,211,102,.5);
background:rgba(37,211,102,.1);color:#b9f4cd;cursor:pointer;font-size:.88rem;transition:.25s}
.slot:hover{background:rgba(37,211,102,.28)}
.slot.busy{border-color:rgba(255,255,255,.14);background:rgba(255,255,255,.05);color:#8d7a66;cursor:not-allowed;text-decoration:line-through}
.slot.sel{background:var(--orange);border-color:var(--orange);color:#fff;font-weight:800}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:20px}
table{width:100%;border-collapse:collapse;font-family:Arial,sans-serif;font-size:.88rem}
th{text-align:left;color:var(--gold);padding:9px 8px;border-bottom:2px solid rgba(255,179,71,.4);font-size:.8rem;letter-spacing:.05em;text-transform:uppercase}
td{padding:9px 8px;border-bottom:1px solid rgba(255,190,110,.14);color:var(--cream);vertical-align:top}
tr.newRow{animation:flash 1.6s}@keyframes flash{0%{background:rgba(255,179,71,.4)}100%{background:transparent}}
.badge{display:inline-block;border-radius:8px;padding:3px 9px;font-size:.76rem;font-weight:700;font-family:Arial,sans-serif}
.badge.wait{background:rgba(255,179,71,.2);color:var(--gold);border:1px solid rgba(255,179,71,.5)}
.badge.ok{background:rgba(37,211,102,.16);color:#8fd6a8;border:1px solid rgba(37,211,102,.5)}
.sheetHead{display:flex;align-items:center;gap:10px;font-family:Arial,sans-serif;font-size:.9rem;color:var(--mut);margin-bottom:8px}
.sheetHead .ic{width:26px;height:26px;border-radius:7px;display:grid;place-items:center;font-weight:800;color:#fff;font-size:.8rem}
.folha{background:#fff8ec;color:#3a2110;border-radius:14px;padding:20px;font-family:Arial,sans-serif}
.folha h4{font-family:Georgia,serif;font-size:1.25rem;margin-bottom:2px}
.folha .fh{display:flex;justify-content:space-between;border-bottom:2px dashed #e0b98a;padding-bottom:11px;margin-bottom:11px}
.folha table td{color:#3a2110;border-bottom:1px solid #f0dcbc}
.folha .ft{display:flex;justify-content:space-between;font-weight:800;font-size:1.1rem;margin-top:11px}
.calEv{display:flex;gap:13px;padding:11px 0;border-bottom:1px dashed rgba(255,190,110,.18);font-family:Arial,sans-serif}
.calEv .when{background:rgba(242,109,33,.16);border:1px solid rgba(242,109,33,.45);border-radius:11px;padding:8px 11px;text-align:center;min-width:76px}
.calEv .when b{display:block;color:var(--gold)}
.calEv p{color:var(--mut);font-size:.9rem;line-height:1.45}
.prodRow{display:flex;align-items:center;gap:13px;padding:10px 0;border-bottom:1px dashed rgba(255,190,110,.16);font-family:Arial,sans-serif}
.prodRow .bar{flex:1;height:11px;background:rgba(255,243,224,.1);border-radius:6px;overflow:hidden}
.prodRow .bar i{display:block;height:100%;background:linear-gradient(90deg,var(--orange),var(--gold));border-radius:6px;transition:width .8s}
.prodRow b{min-width:130px}.prodRow .q{font-weight:800;color:var(--gold);min-width:64px;text-align:right}
.client{display:flex;gap:13px;padding:13px 0;border-bottom:1px dashed rgba(255,190,110,.16);font-family:Arial,sans-serif;align-items:flex-start}
.avatar{width:44px;height:44px;border-radius:50%;background:linear-gradient(135deg,var(--orange),var(--red));display:grid;place-items:center;font-weight:800;color:#fff;flex:none}
.client b{display:block}.client p{color:var(--mut);font-size:.88rem;line-height:1.5}
.client .sug{color:#8fd6a8;font-size:.86rem}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:30px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;transition:.35s}
.card:hover{transform:translateY(-6px) rotate(-.4deg);border-color:var(--orange);box-shadow:0 26px 54px rgba(0,0,0,.45)}
.card img{width:100%;height:205px;object-fit:cover}
.card .cb{padding:18px}.card h3{margin-bottom:7px}.card p{color:var(--mut);line-height:1.55;font-size:.96rem}
.card .cp{font-family:Arial,sans-serif;font-weight:800;color:var(--gold);margin-top:11px}
.integ{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin-top:30px}
.integ .card .cb{padding:16px}.integ h3{font-size:1.02rem}
.integ .ic2{width:46px;height:46px;border-radius:13px;display:grid;place-items:center;font-family:Arial,sans-serif;font-weight:800;color:#fff;margin-bottom:12px;font-size:1.05rem}
.priceBox{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:30px}
.bigPrice{font-size:3rem;color:var(--gold);font-weight:700}
.checks{list-style:none;margin-top:14px;font-family:Arial,sans-serif}
.checks li{padding:7px 0 7px 30px;position:relative;color:var(--mut);line-height:1.5}
.checks li::before{content:'✓';position:absolute;left:0;color:var(--green);font-weight:800}
.cta{text-align:center;padding:70px 20px;background:linear-gradient(160deg,rgba(242,109,33,.2),rgba(193,39,45,.14));
border:1px solid var(--line);border-radius:26px;margin:20px 0 60px}
footer{border-top:1px solid var(--line);padding:28px 0 40px;color:var(--mut);font-family:Arial,sans-serif;font-size:.9rem}
.demoBar{display:flex;gap:13px;flex-wrap:wrap;margin-top:22px}
#demoStatus{font-family:Arial,sans-serif;color:var(--gold);align-self:center;font-size:.95rem}
@media(max-width:980px){.hero{grid-template-columns:1fr}.steps{grid-template-columns:1fr 1fr}.simGrid{grid-template-columns:1fr}
.grid2,.priceBox{grid-template-columns:1fr}.cards{grid-template-columns:1fr 1fr}.integ{grid-template-columns:1fr 1fr}
.nav nav{display:none}.fc1{left:2px}.fc2{right:2px}.agenda{grid-template-columns:1fr 1fr}.calcCtl{grid-template-columns:1fr}}
@media(max-width:560px){.cards{grid-template-columns:1fr}.steps{grid-template-columns:1fr}.kpis{grid-template-columns:1fr 1fr 1fr}
#chat{height:390px}.hero{padding-top:38px}section{padding:42px 0}}

/* === Revisao mobile + animacoes estrategicas (28/12) === */
img,table{max-width:100%}
section,.panel,.phone{scroll-margin-top:84px}
.btn:active,.quick button:active,.slot:active,.stepper button:active{transform:scale(.97)}
.card img{transition:transform .6s ease}.card:hover img{transform:scale(1.06)}
.panel.updated{animation:panelGlow 1.5s ease}
@keyframes panelGlow{0%{box-shadow:0 0 0 2px rgba(255,179,71,.85),0 24px 60px rgba(242,109,33,.45)}100%{box-shadow:0 0 0 0 transparent}}
.reveal.in .step,.reveal.in .realItem{animation:chainUp .7s both}
.reveal.in .step:nth-child(2),.reveal.in .realItem:nth-child(2){animation-delay:.08s}
.reveal.in .step:nth-child(3),.reveal.in .realItem:nth-child(3){animation-delay:.16s}
.reveal.in .step:nth-child(4),.reveal.in .realItem:nth-child(4){animation-delay:.24s}
.reveal.in .step:nth-child(5),.reveal.in .realItem:nth-child(5){animation-delay:.32s}
.reveal.in .step:nth-child(6),.reveal.in .realItem:nth-child(6){animation-delay:.4s}
.reveal.in .step:nth-child(7),.reveal.in .realItem:nth-child(7){animation-delay:.48s}
.reveal.in .step:nth-child(8),.reveal.in .realItem:nth-child(8){animation-delay:.56s}
@keyframes chainUp{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}
.flowTrack{position:relative;margin:34px 0 6px;padding:26px 18px 18px;background:rgba(29,15,6,.5);border:1px solid var(--line);border-radius:18px;overflow:hidden}
.flowTrack h3{font-size:1.05rem;margin-bottom:20px}
.flowLine{position:relative;height:4px;border-radius:4px;background:linear-gradient(90deg,var(--green),var(--gold),var(--orange),var(--red));margin:0 8px}
.flowDot{position:absolute;top:50%;left:0;width:18px;height:18px;border-radius:50%;background:#fff3e0;border:4px solid var(--orange);transform:translate(-50%,-50%);box-shadow:0 0 22px rgba(255,179,71,.95);animation:flowTravel 9s ease-in-out infinite}
@keyframes flowTravel{0%{left:1%}12%{left:14%}25%{left:28%}37%{left:42%}50%{left:56%}62%{left:70%}75%{left:84%}88%,100%{left:99%}}
.flowNodes{display:grid;grid-template-columns:repeat(8,1fr);gap:6px;margin-top:16px;font-family:Arial,sans-serif;text-align:center}
.flowNode{font-size:.72rem;color:var(--mut);line-height:1.3;padding:8px 2px;border-radius:10px;animation:nodePulse 9s ease-in-out infinite}
.flowNode b{display:block;color:var(--cream);font-size:.78rem;margin-bottom:2px}
.flowNode:nth-child(2){animation-delay:1.1s}.flowNode:nth-child(3){animation-delay:2.2s}.flowNode:nth-child(4){animation-delay:3.3s}
.flowNode:nth-child(5){animation-delay:4.4s}.flowNode:nth-child(6){animation-delay:5.5s}.flowNode:nth-child(7){animation-delay:6.6s}.flowNode:nth-child(8){animation-delay:7.7s}
@keyframes nodePulse{0%,18%,100%{background:transparent;transform:none}6%{background:rgba(255,179,71,.2);transform:translateY(-4px)}}
.realGrid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:28px}
.realItem{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px}
.realItem h3{font-size:1.08rem;margin-bottom:8px}.realItem p{color:var(--mut);line-height:1.62;font-size:.97rem}
.realItem .n{font-family:Arial,sans-serif;font-weight:800;color:var(--orange);font-size:.82rem;letter-spacing:.13em;text-transform:uppercase}
.realCols{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;margin-top:20px}
.realNote{margin-top:20px;padding:20px;border:1px solid rgba(255,179,71,.55);border-radius:16px;background:rgba(255,179,71,.09);line-height:1.65;color:var(--cream)}
@media(max-width:760px){
 .wrap{padding:0 14px}
 .nav{gap:8px;padding:8px 0;flex-wrap:nowrap}
 .nav img.logo{height:38px;width:52px;flex:none}
 #soundBtn{padding:8px 9px;font-size:.78rem;white-space:nowrap;min-height:40px}
 .nav .btn.small{margin-left:auto;padding:10px 12px;font-size:.82rem;white-space:nowrap;min-height:40px}
 .hero{padding:28px 0 18px;gap:24px}
 .eyebrow{font-size:.7rem;letter-spacing:.13em;line-height:1.5}
 h1{font-size:clamp(2rem,10.5vw,2.65rem);line-height:1.08;margin:12px 0}
 .lead{font-size:1rem;line-height:1.58}
 .heroBtns{gap:10px;margin:20px 0}.heroBtns .btn{flex:1 1 100%;text-align:center;padding:15px 18px;min-height:52px}
 .heroNote{font-size:.88rem;line-height:1.55}
 .dash{padding:13px;border-radius:18px}.dash img.main{height:175px}
 .dashTop{font-size:.76rem;gap:8px}.kpis{gap:7px}.kpi{padding:9px 7px}.kpi b{font-size:1.12rem}.kpi span{font-size:.68rem;line-height:1.3;display:block}
 .floatCard{position:static;margin-top:10px;animation:none;font-size:.84rem}
 .marquee{margin:24px 0 0;padding:11px 0}
 section{padding:38px 0}h2{font-size:clamp(1.62rem,7.6vw,2.1rem)}.sub{font-size:.98rem;line-height:1.6}
 .steps,.cards,.integ,.realGrid,.realCols{grid-template-columns:1fr;gap:12px;margin-top:22px}
 .flowNodes{grid-template-columns:repeat(4,1fr);gap:4px}.flowNode{font-size:.66rem}.flowNode b{font-size:.7rem}
 .panel{padding:15px;border-radius:16px}.panel h3{font-size:1.12rem}
 .demoBar{gap:10px}.demoBar .btn{flex:1 1 100%;text-align:center;min-height:50px}#demoStatus{flex:1 1 100%}
 .simGrid{gap:16px;margin-top:22px}.phone{border-radius:20px}#chat{height:370px;padding:13px 10px}
 .msg{max-width:90%;font-size:.9rem}.quick button{min-height:42px;padding:9px 11px}
 .chatInput input{min-width:0;font-size:16px}.chatInput button{min-height:46px;padding:0 14px}
 .calcRow{flex-wrap:wrap;gap:10px}.calcRow img{width:46px;height:46px}
 .calcRow .info{flex:1 1 calc(100% - 60px);min-width:0}
 .stepper{margin-left:56px}.stepper button{width:40px;height:40px}
 .price{min-width:0;margin-left:auto}
 .calcCtl{gap:10px}.calcCtl select{min-height:48px;font-size:16px}
 .agenda{grid-template-columns:1fr 1fr;gap:9px}.day{padding:10px}.slot{min-height:42px;padding:9px 3px}
 .grid2{gap:16px;margin-top:16px}
 table{font-size:.72rem;table-layout:fixed}th,td{padding:7px 4px;overflow-wrap:break-word}th{letter-spacing:0;font-size:.66rem}th:nth-child(1){width:25%}th:nth-child(2){width:19%}th:nth-child(3){width:22%}th:nth-child(4){width:14%}th:nth-child(5){width:20%}td:nth-child(4){white-space:nowrap}.badge{font-size:.62rem;padding:3px 5px;white-space:normal;line-height:1.3}
 .folha{padding:14px;overflow-wrap:anywhere}.folha .fh{flex-wrap:wrap;gap:8px}
 .calEv{gap:10px;flex-wrap:wrap}.calEv .when{min-width:66px}.calEv .btn{flex:1 1 100%;min-height:46px}
 .prodRow{flex-wrap:wrap;gap:8px}.prodRow b{min-width:0;flex:1 1 60%}.prodRow .bar{order:3;flex:1 1 100%}
 .client{gap:10px}.avatar{width:40px;height:40px}
 .card img{height:185px}.card .cb{padding:15px}
 .bigPrice{font-size:2.45rem}.cta{padding:42px 16px;margin-bottom:42px}.cta .btn{width:100%;text-align:center;min-height:52px}
 footer{padding-bottom:30px;line-height:1.6}
}
@media(max-width:390px){.agenda{grid-template-columns:1fr 1fr}.kpi span{font-size:.64rem}.nav .btn.small{padding:9px 10px}}

@media print{body>*{display:none}#folhaPanel{display:block!important}}
@media(prefers-reduced-motion:reduce){*{animation-duration:.01ms!important;transition-duration:.01ms!important}.reveal{opacity:1;transform:none}h1 .w{opacity:1;transform:none}}
</style></head><body>
<div id="loader">Salgadinhos da Li</div>
<canvas id="particles"></canvas>
<header><div class="wrap nav">
<img class="logo" src="__LOGO__" alt="Logótipo Salgadinhos da Li">
<nav><a href="#fluxo">O fluxo</a><a href="#sistema">Demonstração</a><a href="#produtos">Produtos</a><a href="#integracoes">Integrações</a><a href="#sistema-real">Sistema real</a><a href="#investimento">Investimento</a></nav>
<button id="soundBtn" aria-label="Ativar som da demonstração">Som: desligado</button>
<a class="btn small" href="#sistema">Ver a funcionar</a>
</div></header>
'''
html += r'''
<main class="wrap">
<div class="hero">
 <div>
  <p class="eyebrow">Sistema de encomendas · Almancil, Algarve</p>
  <h1 id="splitTitle">As suas encomendas a trabalhar sozinhas, do WhatsApp à produção.</h1>
  <p class="lead">Um funcionário virtual atende no WhatsApp, calcula o orçamento com kits, descontos e entrega por localidade, consulta a sua agenda, gera a folha de encomenda e regista tudo na planilha e no calendário que já usa. O histórico continua seu. A confirmação continua sua.</p>
  <div class="heroBtns">
   <button class="btn" id="guidedBtn">Ver demonstração guiada</button>
   <a class="btn ghost" href="#sistema">Testar eu mesmo</a>
  </div>
  <p class="heroNote">Ligado ao <b>site que já tem</b>, ao <b>WhatsApp Business</b>, ao <b>Google Sheets</b>, ao <b>Google Calendar</b> e ao <b>MB Way</b>. Nada de começar do zero.</p>
 </div>
 <div class="stage">
  <div class="dash" id="tiltCard">
   <div class="dashTop"><span><span class="dot"></span>Sistema a atender agora</span><span>Almancil · Algarve</span></div>
   <img class="main" src="__MESA__" alt="Mesa de salgadinhos artesanais da Li">
   <div class="kpis">
    <div class="kpi"><b id="kpiOrders">3</b><span>encomendas registadas</span></div>
    <div class="kpi"><b id="kpiProd">180</b><span>salgadinhos a produzir</span></div>
    <div class="kpi"><b id="kpiWait">1</b><span>MB Way a aguardar</span></div>
   </div>
  </div>
  <div class="floatCard fc1">Novo pedido no WhatsApp<br><b>Kit 1 · 49,00 €</b> calculado sozinho</div>
  <div class="floatCard fc2">Folha de encomenda gerada<br><b>Planilha e calendário atualizados</b></div>
 </div>
</div>
<div class="marquee" aria-hidden="true"><div id="mq"></div></div>

<section id="fluxo" class="reveal">
 <p class="eyebrow">Exatamente o que pediu</p>
 <h2>Um fluxo só, do primeiro olá ao cliente que volta</h2>
 <p class="sub">Toque em cada passo para ir direto à parte da demonstração. Tudo o que vê abaixo funciona nesta página, com os seus kits e preços reais. Os dados de clientes e encomendas são de demonstração, para mostrar o sistema a trabalhar sem tocar no seu histórico.</p>
 <div class="steps" id="steps"></div>
 <div class="flowTrack" aria-label="Fluxo animado de uma encomenda">
  <h3>Veja uma encomenda a atravessar o sistema inteiro</h3>
  <div class="flowLine"><span class="flowDot"></span></div>
  <div class="flowNodes">
   <div class="flowNode"><b>WhatsApp</b>cliente pede</div>
   <div class="flowNode"><b>Orçamento</b>kits e entrega</div>
   <div class="flowNode"><b>Agenda</b>horário livre</div>
   <div class="flowNode"><b>Folha</b>gerada sozinha</div>
   <div class="flowNode"><b>Sheets + Calendar</b>registado</div>
   <div class="flowNode"><b>MB Way</b>você confirma</div>
   <div class="flowNode"><b>Produção</b>quantidades somadas</div>
   <div class="flowNode"><b>Fidelização</b>cliente volta</div>
  </div>
 </div>
</section>

<section id="sistema">
 <p class="eyebrow reveal">Demonstração interativa</p>
 <h2 class="reveal">Faça um pedido como se fosse o seu cliente</h2>
 <p class="sub reveal">Converse com o funcionário virtual no telemóvel, ou ajuste o orçamento ao lado. Quando o pedido fecha, veja a folha, a planilha, o calendário, o MB Way, a produção e a fidelização a atualizar ao mesmo tempo.</p>
 <div class="demoBar reveal">
  <button class="btn" id="guidedBtn2">Demonstração guiada automática</button>
  <button class="btn ghost" id="resetBtn">Recomeçar a demonstração</button>
  <span id="demoStatus"></span>
 </div>
 <div class="simGrid">
  <div class="phone reveal" id="panelChat">
   <div class="phoneHead"><img src="__LOGO__" alt="Salgadinhos da Li"><div><b>Salgadinhos da Li</b><span>funcionário virtual · responde já</span></div></div>
   <div id="chat" aria-live="polite"></div>
   <div class="quick" id="quick"></div>
   <form class="chatInput" id="chatForm"><input id="chatText" placeholder="Escreva como cliente..." autocomplete="off"><button type="submit">Enviar</button></form>
  </div>
  <div class="rightCol">
   <div class="panel reveal" id="panelCalc">
    <span class="tag">Passo 2 · Orçamento automático</span>
    <h3>Produtos, kits, desconto e entrega</h3>
    <p class="hint">Kits a 49,00 € e pão de queijo 20 por 20,00 € são os seus preços reais. Mini cheeseburger, mini pizza e donuts estão com valores de exemplo ajustáveis, porque ainda não os divulgou. Entrega no Algarve a partir de 5,00 €, como anuncia.</p>
    <div id="calcRows"></div>
    <div class="calcCtl">
     <div><label for="locSel">Localidade de entrega</label><select id="locSel"></select></div>
     <div><label for="discSel">Desconto</label><select id="discSel">
      <option value="0">Sem desconto</option><option value="5">5% fidelidade</option>
      <option value="10">10% cliente frequente</option><option value="15">15% campanha</option></select></div>
     <div><label for="slotSel">Dia e hora (agenda)</label><select id="slotSel"></select></div>
    </div>
    <div class="totals" id="totals"></div>
   </div>
   <div class="panel reveal" id="panelAgenda">
    <span class="tag">Passo 3 · Agenda consultada antes de confirmar</span>
    <h3>Disponibilidade no seu calendário</h3>
    <p class="hint">O sistema só oferece horários livres. Os ocupados já estão no seu Google Calendar e nunca são prometidos a outro cliente.</p>
    <div class="agenda" id="agenda"></div>
   </div>
  </div>
 </div>

 <div class="grid2">
  <div class="panel reveal" id="folhaPanel">
   <span class="tag">Passo 4 · Folha de encomenda automática</span>
   <h3>Pronta para imprimir ou partilhar</h3>
   <p class="hint">Gerada no instante em que o cliente confirma, com tudo o que a produção e a entrega precisam.</p>
   <div class="folha" id="folha"></div>
   <div style="margin-top:14px"><button class="btn small ghost" onclick="window.print()">Imprimir a folha</button></div>
  </div>
  <div class="panel reveal" id="panelMbway">
   <span class="tag">Passo 6 · MB Way com o seu controlo</span>
   <h3>Pagamentos pendentes e confirmados</h3>
   <p class="hint">O sistema pede e regista. Quem confirma é você, com um toque, depois de ver o dinheiro na conta. Nenhuma encomenda entra em produção sem a sua confirmação.</p>
   <div id="mbwayList"></div>
  </div>
 </div>

 <div class="grid2">
  <div class="panel reveal" id="panelSheet">
   <span class="tag">Passo 5 · Registo automático</span>
   <h3>A sua planilha, sempre atualizada</h3>
   <div class="sheetHead"><span class="ic" style="background:#1e8e4f">S</span>Google Sheets · Encomendas Salgadinhos da Li <span class="badge ok">histórico preservado</span></div>
   <div style="overflow-x:auto"><table><thead><tr><th>Cliente</th><th>Pedido</th><th>Entrega</th><th>Total</th><th>Estado</th></tr></thead><tbody id="sheetBody"></tbody></table></div>
  </div>
  <div class="panel reveal" id="panelCal">
   <span class="tag">Passo 5 · Registo automático</span>
   <h3>O seu calendário, sem marcações falhadas</h3>
   <div class="sheetHead"><span class="ic" style="background:#2b6cb0">31</span>Google Calendar · Entregas e produção</div>
   <div id="calList"></div>
  </div>
 </div>

 <div class="grid2">
  <div class="panel reveal" id="panelProd">
   <span class="tag">Passo 7 · Produção organizada</span>
   <h3>Quantidades a produzir, somadas sozinhas</h3>
   <p class="hint">Cada encomenda confirmada entra na soma por produto. A cozinha vê exatamente o que fazer, sem contar pedidos um a um.</p>
   <div id="prodList"></div>
  </div>
  <div class="panel reveal" id="panelClients">
   <span class="tag">Passo 8 · Fidelização pelo histórico</span>
   <h3>Quem compra, volta a ser chamado</h3>
   <p class="hint">O sistema lembra o que cada cliente pediu, quando pediu e sugere a mensagem certa na altura certa.</p>
   <div id="clientList"></div>
  </div>
 </div>
</section>

<section id="produtos" class="reveal">
 <p class="eyebrow">Os seus produtos reais</p>
 <h2>O cardápio que o sistema vende por si</h2>
 <p class="sub">Os mesmos salgadinhos artesanais das suas publicações, com os kits da Passagem de Ano a 49,00 € e entrega no Algarve a partir de 5,00 €.</p>
 <div class="cards" id="productCards"></div>
</section>

<section id="integracoes" class="reveal">
 <p class="eyebrow">Sem deitar nada fora</p>
 <h2>Liga-se ao que já construiu</h2>
 <p class="sub">O seu site continua a receber clientes, o WhatsApp Business continua a ser o seu número, a planilha e o calendário continuam a ser os seus. O sistema só faz o trabalho repetitivo entre eles.</p>
 <div class="integ" id="integCards"></div>
</section>


<section id="sistema-real" class="reveal">
 <p class="eyebrow">Sem confusão</p>
 <h2>Como funciona o sistema real</h2>
 <p class="sub">Esta página é uma <b>demonstração</b>: serve para ver o fluxo a funcionar antes de decidir. O sistema real não é esta página solta. Na implantação, ligamos a automação ao seu WhatsApp Business, ao site que já tem, à sua folha Google Sheets e ao seu Google Calendar, mantendo o histórico que já construiu. A confirmação das encomendas continua sempre sua.</p>
 <div class="realGrid">
  <article class="realItem"><span class="n">1 · WhatsApp automático</span><h3>Atendimento no seu número</h3><p>O funcionário virtual atende no seu WhatsApp Business, apresenta os produtos, monta o pedido e pergunta localidade, dia, hora e nome. Quando uma conversa fugir do padrão, passa para si em vez de inventar respostas.</p></article>
  <article class="realItem"><span class="n">2 · Orçamentos</span><h3>Cálculo com as suas regras</h3><p>Produtos, kits, quantidades, descontos e taxa de entrega por localidade são calculados com os preços e regras que validar connosco. Se mudar um preço ou uma taxa, ajustamos no plano mensal.</p></article>
  <article class="realItem"><span class="n">3 · Agenda</span><h3>Só horários realmente livres</h3><p>Antes de prometer, o sistema consulta o seu Google Calendar e a capacidade que definir. Horários ocupados ou dias fechados nunca são oferecidos ao cliente.</p></article>
  <article class="realItem"><span class="n">4 · Folha de encomenda</span><h3>Documento gerado no fecho</h3><p>Ao fechar, nasce a folha com cliente, itens, quantidades, entrega, total e estado do pagamento, pronta para imprimir ou partilhar com quem produz e entrega.</p></article>
  <article class="realItem"><span class="n">5 · Sheets e Calendar</span><h3>Registo no que já usa</h3><p>Cada encomenda entra na sua planilha e no seu calendário, nas colunas e eventos combinados consigo. O histórico antigo fica onde está: ligamos ao que existe, não começamos do zero.</p></article>
  <article class="realItem"><span class="n">6 · MB Way</span><h3>Você confere e confirma</h3><p>O sistema pede e regista o pagamento como pendente. Só depois de ver o valor na conta é que você confirma, com um toque. Nada entra em produção sem a sua confirmação.</p></article>
  <article class="realItem"><span class="n">7 · Produção</span><h3>Quantidades somadas por produto</h3><p>As encomendas confirmadas somam automaticamente o que é preciso produzir por produto e por dia, para a cozinha trabalhar sem contar pedidos um a um.</p></article>
  <article class="realItem"><span class="n">8 · Fidelização</span><h3>Histórico a trazer clientes de volta</h3><p>Com o histórico de compras, o sistema sugere quem chamar, quando e com que oferta, por exemplo antes de feriados ou quando abrir uma agenda especial. A mensagem só sai com a sua aprovação.</p></article>
 </div>
 <div class="realCols">
  <article class="realItem"><span class="n">Nesta demonstração</span><h3>O que é simulação</h3><p>Clientes, encomendas, agenda e pagamentos mostrados são dados de exemplo. Os kits a 49,00 €, o pão de queijo a 20,00 € e a entrega desde 5,00 € são reais; preços de mini cheeseburger, mini pizza e donuts, e taxas acima da base, são exemplos ajustáveis.</p></article>
  <article class="realItem"><span class="n">Na implantação</span><h3>O que ligamos de verdade</h3><p>WhatsApp Business, site atual, Google Sheets, Google Calendar e controlo MB Way, com cardápio, taxas, descontos, horários e capacidade reais. Testamos consigo antes de abrir aos clientes.</p></article>
  <article class="realItem"><span class="n">Da sua parte</span><h3>O que precisamos que forneça</h3><p>Acesso ou partilha da planilha e do calendário, cardápio completo com preços, taxas por localidade, regras de desconto e sinal, horários, capacidade por dia e logo/fotos em alta. O resto tratamos nós.</p></article>
 </div>
 <p class="realNote">Tudo isto está incluído na proposta: <b>349 € de implantação</b>, podendo dividir sem cartão, e <b>49 € por mês</b> com manutenção, suporte e ajustes. Sem custos escondidos e sem prometer nada fora deste plano.</p>
</section>

<section id="investimento" class="reveal">
 <p class="eyebrow">Proposta inicial, ajustável ao seu volume</p>
 <h2>Investimento claro, sem surpresas</h2>
 <div class="priceBox">
  <div class="panel">
   <span class="tag">Implantação</span>
   <div class="bigPrice">349 €</div>
   <p class="hint">Único, podendo dividir sem cartão. Inclui ligar o sistema ao seu site, WhatsApp, planilha e calendário, carregar o cardápio com os seus preços e taxas, e migrar o histórico que já tem.</p>
   <ul class="checks"><li>Funcionário virtual treinado nos seus produtos</li><li>Orçamentos, agenda, folha, MB Way e produção</li><li>Teste consigo antes de abrir aos clientes</li></ul>
  </div>
  <div class="panel">
   <span class="tag">Mensalidade</span>
   <div class="bigPrice">49 €<span style="font-size:1.2rem;color:var(--mut)">/mês</span></div>
   <p class="hint">Manutenção, suporte e ajustes incluídos: preços novos, kits de época, taxas de entrega e mensagens de fidelização, sem custos escondidos.</p>
   <ul class="checks"><li>Suporte direto comigo no WhatsApp</li><li>Ajustes de cardápio e campanhas incluídos</li><li>Sem fidelização forçada, cancela quando quiser</li></ul>
  </div>
 </div>
</section>

<div class="cta reveal">
 <h2>Imagine isto a atender enquanto está na cozinha</h2>
 <p class="sub" style="margin:0 auto 26px">Cada pedido calculado, registado e organizado, com o seu histórico intacto e a confirmação sempre nas suas mãos.</p>
 <a class="btn green" href="__WA__" target="_blank" rel="noopener">Falar no WhatsApp</a>
</div>
</main>
<footer><div class="wrap">Salgadinhos da Li · Almancil, Algarve · WhatsApp 919 829 285 · Demonstração interativa do sistema de encomendas. Dados de clientes e encomendas nesta página são de demonstração.</div></footer>
'''
html += r'''
<script>
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const eur=v=>v.toFixed(2).replace('.',',')+' €';
const PRODUCTS=[
 {id:'kit1',name:'Kit 1 Passagem de Ano',desc:'15 camarão · 15 carne · 15 coxinha · 15 chamuça',price:49,img:'__PRATO__',comp:{'Rissóis de camarão':15,'Rissóis de carne':15,'Coxinhas de frango':15,'Chamuças':15}},
 {id:'kit2',name:'Kit 2 Passagem de Ano',desc:'15 camarão · 15 carne · 15 coxinha · 8 jalapeño · 8 chamuça',price:49,img:'__PRATO__',comp:{'Rissóis de camarão':15,'Rissóis de carne':15,'Coxinhas de frango':15,'Jalapeño':8,'Chamuças':8}},
 {id:'kit3',name:'Kit 3 Passagem de Ano',desc:'10 de cada: camarão, carne, coxinha, jalapeño, chamuça, bolinha',price:49,img:'__COXINHA__',comp:{'Rissóis de camarão':10,'Rissóis de carne':10,'Coxinhas de frango':10,'Jalapeño':10,'Chamuças':10,'Bolinhas':10}},
 {id:'pao',name:'Pão de queijo · 20 unidades',desc:'Assadinhos na hora, quentinhos à entrega',price:20,img:'__PAO__',comp:{'Pães de queijo':20}},
 {id:'burger',name:'Mini cheeseburger da Li',desc:'Preço de exemplo ajustável, por unidade',price:2.5,img:'__BURGER__',comp:{'Mini cheeseburgers':1}},
 {id:'pizza',name:'Mini pizza de pepperoni',desc:'Preço de exemplo ajustável, por unidade',price:3,img:'__PIZZA__',comp:{'Mini pizzas':1}},
 {id:'donuts',name:'Donuts da Li',desc:'Preço de exemplo ajustável, por unidade',price:2,img:'__DONUTS__',comp:{'Donuts':1}},
];
const LOCS=[['Almancil',5],['Estoi',6],['Vilamoura',7],['Loulé',7],['Faro',8],['São Brás de Alportel',8]];
const DAYS=[['Ter 30/12',['10:00','12:30','16:00','18:30']],['Qua 31/12',['10:00','12:30','16:00','18:30']],
['Qui 01/01',['11:00','13:00','17:00']],['Sex 02/01',['10:00','12:30','16:00','18:30']]];
let state;
function seed(){return{
 qty:{kit1:1,kit2:0,kit3:0,pao:0,burger:0,pizza:0,donuts:0},loc:'Almancil',disc:0,slot:'Qua 31/12 · 16:00',
 busy:new Set(['Ter 30/12 · 12:30','Qua 31/12 · 12:30','Qui 01/01 · 13:00']),
 orders:[
  {n:1041,client:'Marta S. (demonstração)',items:'Kit 2 x1',slot:'Qua 31/12 · 12:30',loc:'Vilamoura',total:56,pay:'confirmado',comp:{'Rissóis de camarão':15,'Rissóis de carne':15,'Coxinhas de frango':15,'Jalapeño':8,'Chamuças':8}},
  {n:1042,client:'João P. (demonstração)',items:'Kit 1 x2',slot:'Qua 31/12 · 18:30',loc:'Almancil',total:103,pay:'confirmado',comp:{'Rissóis de camarão':30,'Rissóis de carne':30,'Coxinhas de frango':30,'Chamuças':30}},
  {n:1043,client:'Inês R. (demonstração)',items:'Pão de queijo x1',slot:'Qui 01/01 · 11:00',loc:'Estoi',total:26,pay:'pendente',comp:{'Pães de queijo':20}}],
 clients:[
  {name:'Marta S.',hist:'4 encomendas · última: Kit 2, Passagem de Ano',sug:'Sugerir Kit 2 outra vez no próximo feriado, com 5% de fidelidade.'},
  {name:'João P.',hist:'7 encomendas · costuma pedir 2 kits para festas',sug:'Avisar quando abrir a agenda do Carnaval, antes de esgotar.'},
  {name:'Inês R.',hist:'2 encomendas · pão de queijo ao fim de semana',sug:'Mensagem de sábado de manhã: pão de queijo quentinho hoje?'}],
 nextN:1044,lastOrder:null,step:'start',draftName:'',sound:false};}
state=seed();

/* som opcional, desligado */
let audioCtx=null;
$('#soundBtn').onclick=()=>{state.sound=!state.sound;
 $('#soundBtn').textContent='Som: '+(state.sound?'ligado':'desligado');
 if(state.sound){audioCtx=audioCtx||new (window.AudioContext||window.webkitAudioContext)();chime(660);}};
function chime(f){if(!state.sound||!audioCtx)return;const o=audioCtx.createOscillator(),g=audioCtx.createGain();
 o.frequency.value=f;o.type='sine';g.gain.setValueAtTime(.12,audioCtx.currentTime);
 g.gain.exponentialRampToValueAtTime(.001,audioCtx.currentTime+.35);o.connect(g).connect(audioCtx.destination);o.start();o.stop(audioCtx.currentTime+.4);}

/* hero split + marquee + steps */
(function(){const t=$('#splitTitle');t.innerHTML=t.textContent.split(' ').map((w,i)=>
 `<span class="w" style="animation-delay:${i*70}ms">${w==='sozinhas,'?'<span class="shiny">'+w+'</span>':w}</span>`).join(' ');
 const items=['ALMANCIL','VILAMOURA','LOULÉ','FARO','ESTOI','SÃO BRÁS DE ALPORTEL','KITS 49 €','ENTREGA DESDE 5 €','MB WAY','GOOGLE SHEETS','GOOGLE CALENDAR'];
 $('#mq').innerHTML=(items.concat(items)).map(i=>`<span>${i}</span>`).join('');
 const steps=[['Passo 1','Atendimento automático no WhatsApp','O funcionário virtual responde já, monta o pedido e pergunta só o necessário.','#panelChat'],
 ['Passo 2','Orçamentos calculados sozinhos','Produtos, kits, descontos e taxa de entrega por localidade, sem contas de cabeça.','#panelCalc'],
 ['Passo 3','Agenda consultada antes','Só oferece horários livres no seu calendário. Nunca promete o que já está ocupado.','#panelAgenda'],
 ['Passo 4','Folha de encomenda automática','Cliente, itens, quantidades, total, entrega e pagamento, pronta a imprimir.','#folhaPanel'],
 ['Passo 5','Planilha e calendário registados','Cada encomenda entra no Google Sheets e no Calendar, com o histórico que já tem.','#panelSheet'],
 ['Passo 6','MB Way com o seu controlo','Pendente ou confirmado, quem valida o pagamento é você, com um toque.','#panelMbway'],
 ['Passo 7','Produção organizada','Quantidades somadas por produto, para a cozinha saber exatamente o que fazer.','#panelProd'],
 ['Passo 8','Fidelização pelo histórico','Quem já comprou recebe a sugestão certa na altura certa e volta.','#panelClients']];
 $('#steps').innerHTML=steps.map(s=>`<article class="step" data-go="${s[3]}"><span class="n">${s[0]}</span><h3>${s[1]}</h3><p>${s[2]}</p></article>`).join('');
 $$('.step').forEach(el=>{el.onclick=()=>{document.querySelector(el.dataset.go).scrollIntoView({behavior:'smooth',block:'center'});flash(el.dataset.go);};
  el.onmousemove=e=>{const r=el.getBoundingClientRect();el.style.setProperty('--mx',((e.clientX-r.left)/r.width*100)+'%');el.style.setProperty('--my',((e.clientY-r.top)/r.height*100)+'%');};});
 const cards=[['__KITS__','Kits Passagem de Ano','Kit 1, Kit 2 e Kit 3 com rissóis de camarão e carne, coxinhas, chamuças, jalapeño e bolinhas. Entregas a 31 de dezembro e 1 de janeiro.','49,00 € cada kit'],
 ['__PAO__','Pão de queijo quentinho','Vinte pães de queijo assadinhos na hora, acabados de fazer, entregues ainda quentes.','20 unidades · 20,00 €'],
 ['__BURGER__','Mini cheeseburger da Li','Pão caseiro, carne, cheddar, alface e tomate, com o molho dos dois lados do pão.','Sob encomenda'],
 ['__PIZZA__','Mini pizza de pepperoni','Cinco rodelinhas de pepperoni em cada uma, postas uma a uma antes do forno.','Sob encomenda'],
 ['__DONUTS__','Donuts da Li','Cobertura clara ou de chocolate, com confeitos coloridos e ar de aniversário.','Sob encomenda'],
 ['__MESA__','Festas e lanches rápidos','Salgadinhos artesanais para festas, aniversários e aquele lanche sem trabalho nenhum.','Entrega no Algarve desde 5,00 €']];
 $('#productCards').innerHTML=cards.map(c=>`<article class="card"><img src="${c[0]}" alt="${c[1]}"><div class="cb"><h3>${c[1]}</h3><p>${c[2]}</p><p class="cp">${c[3]}</p></div></article>`).join('');
 const integ=[['Site atual','#c1272d','S','Continua a receber clientes com o cardápio e a ligação ao WhatsApp que já tem.'],
 ['WhatsApp Business','#128c4a','W','O seu número de sempre, agora com funcionário virtual a atender 24 horas.'],
 ['Google Sheets','#1e8e4f','S','A sua planilha recebe cada encomenda registada, sem apagar o histórico.'],
 ['Google Calendar','#2b6cb0','31','Entregas e produção marcadas sozinhas, sem choques de horário.'],
 ['MB Way','#e6007e','MB','Pedido de pagamento automático e confirmação sempre nas suas mãos.']];
 $('#integCards').innerHTML=integ.map(c=>`<article class="card"><div class="cb"><div class="ic2" style="background:${c[1]}">${c[2]}</div><h3>${c[0]}</h3><p>${c[3]}</p></div></article>`).join('');
})();
function flash(sel){const el=document.querySelector(sel);if(!el)return;el.classList.add('hot');setTimeout(()=>el.classList.remove('hot'),2200);}

/* calculadora */
function fee(){return LOCS.find(l=>l[0]===state.loc)[1];}
function totals(){let sub=0;PRODUCTS.forEach(p=>sub+=p.price*(state.qty[p.id]||0));
 const disc=sub*state.disc/100,total=sub-disc+fee();return{sub,disc,fee:fee(),total};}
function itemsText(){return PRODUCTS.filter(p=>state.qty[p.id]>0).map(p=>p.name.split(' ·')[0]+' x'+state.qty[p.id]).join(' · ')||'Sem itens';}
function compOf(){const c={};PRODUCTS.forEach(p=>{const q=state.qty[p.id]||0;if(!q)return;
 Object.entries(p.comp).forEach(([k,v])=>c[k]=(c[k]||0)+v*q);});return c;}
function renderCalc(){
 $('#calcRows').innerHTML=PRODUCTS.map(p=>`<div class="calcRow"><img src="${p.img}" alt="${p.name}">
  <div class="info"><b>${p.name}</b><small>${p.desc}</small></div>
  <div class="stepper"><button data-dec="${p.id}" aria-label="Tirar">−</button><b>${state.qty[p.id]||0}</b><button data-inc="${p.id}" aria-label="Adicionar">+</button></div>
  <div class="price">${eur(p.price*(state.qty[p.id]||0))}</div></div>`).join('');
 $$('[data-inc]').forEach(b=>b.onclick=()=>{state.qty[b.dataset.inc]++;renderCalc();});
 $$('[data-dec]').forEach(b=>b.onclick=()=>{state.qty[b.dataset.dec]=Math.max(0,state.qty[b.dataset.dec]-1);renderCalc();});
 const t=totals();
 $('#totals').innerHTML=`<div><span>Produtos e kits</span><span>${eur(t.sub)}</span></div>
  <div><span>Desconto ${state.disc}%</span><span>− ${eur(t.disc)}</span></div>
  <div><span>Entrega em ${state.loc}</span><span>${eur(t.fee)}</span></div>
  <div class="grand"><span>Total do orçamento</span><span>${eur(t.total)}</span></div>`;
 renderFolhaPreview();
}
function renderAgenda(){
 $('#agenda').innerHTML=DAYS.map(([d,slots])=>`<div class="day"><b>${d}</b>${slots.map(h=>{
  const key=d+' · '+h,busy=state.busy.has(key);
  return `<button class="slot ${busy?'busy':''} ${state.slot===key?'sel':''}" data-slot="${key}" ${busy?'disabled':''}>${h}${busy?' ocupado':''}</button>`;}).join('')}</div>`).join('');
 $$('[data-slot]').forEach(b=>b.onclick=()=>{state.slot=b.dataset.slot;$('#slotSel').value=state.slot;renderAgenda();renderFolhaPreview();});
 const sel=$('#slotSel');sel.innerHTML=DAYS.flatMap(([d,slots])=>slots.map(h=>{const k=d+' · '+h;
  return `<option ${state.busy.has(k)?'disabled':''} ${state.slot===k?'selected':''}>${k}${state.busy.has(k)?' (ocupado)':''}</option>`;})).join('');
}
function folhaHTML(o){const rows=o.lines.map(l=>`<tr><td>${l[0]}</td><td>${l[1]}</td><td style="text-align:right">${eur(l[2])}</td></tr>`).join('');
 return `<div class="fh"><div><h4>Salgadinhos da Li</h4><small>Almancil, Algarve · 919 829 285</small></div>
 <div style="text-align:right"><b>Folha nº ${o.n}</b><br><small>${o.slot}</small></div></div>
 <p><b>Cliente:</b> ${o.client} &nbsp; <b>Entrega:</b> ${o.loc} &nbsp; <b>Pagamento:</b> MB Way ${o.pay}</p>
 <table><tbody>${rows}<tr><td>Entrega em ${o.loc}</td><td></td><td style="text-align:right">${eur(o.fee)}</td></tr>
 ${o.disc?`<tr><td>Desconto</td><td></td><td style="text-align:right">− ${eur(o.disc)}</td></tr>`:''}</tbody></table>
 <div class="ft"><span>Total</span><span>${eur(o.total)}</span></div>`;}
function currentLines(){return PRODUCTS.filter(p=>state.qty[p.id]>0).map(p=>[p.name,'x'+state.qty[p.id],p.price*state.qty[p.id]]);}
function renderFolhaPreview(){if(state.lastOrder)return;const t=totals();
 $('#folha').innerHTML=folhaHTML({n:state.nextN,client:state.draftName||'(nome do cliente)',slot:state.slot,loc:state.loc,
 lines:currentLines().length?currentLines():[['Kit 1 Passagem de Ano','x1',49]],fee:t.fee,disc:t.disc,total:t.total,pay:'a aguardar'});}
function renderOrders(newN){
 $('#sheetBody').innerHTML=state.orders.map(o=>`<tr class="${o.n===newN?'newRow':''}"><td>${o.client}</td><td>${o.items}</td>
  <td>${o.slot}<br>${o.loc}</td><td>${eur(o.total)}</td>
  <td><span class="badge ${o.pay==='confirmado'?'ok':'wait'}">${o.pay==='confirmado'?'MB Way confirmado':'A aguardar MB Way'}</span></td></tr>`).join('');
 $('#calList').innerHTML=state.orders.map(o=>{const[d,h]=o.slot.split(' · ');
  return `<div class="calEv"><div class="when"><b>${h}</b>${d}</div><div><b>Entrega nº ${o.n} · ${o.loc}</b>
  <p>${o.items} para ${o.client}. Produção marcada antes da entrega.</p></div></div>`;}).join('');
 $('#mbwayList').innerHTML=state.orders.slice().reverse().map(o=>`<div class="calEv">
  <div class="when"><b>${eur(o.total)}</b>nº ${o.n}</div><div style="flex:1"><b>${o.client}</b>
  <p>${o.items} · ${o.slot} · ${o.loc}</p></div>
  ${o.pay==='confirmado'?'<span class="badge ok">Confirmado por si</span>':`<button class="btn small green" data-confirm="${o.n}">Confirmar MB Way</button>`}
  </div>`).join('');
 $$('[data-confirm]').forEach(b=>b.onclick=()=>confirmPay(+b.dataset.confirm));
 const prod={};state.orders.filter(o=>o.pay==='confirmado').forEach(o=>Object.entries(o.comp).forEach(([k,v])=>prod[k]=(prod[k]||0)+v));
 const max=Math.max(...Object.values(prod),1);
 $('#prodList').innerHTML=Object.entries(prod).sort((a,b)=>b[1]-a[1]).map(([k,v])=>
  `<div class="prodRow"><b>${k}</b><div class="bar"><i style="width:${v/max*100}%"></i></div><span class="q">${v} un.</span></div>`).join('')
  +'<p class="hint" style="margin-top:10px">Só entra na produção o que você confirmou no MB Way.</p>';
 $('#clientList').innerHTML=state.clients.map(c=>`<div class="client"><div class="avatar">${c.name[0]}</div>
  <div><b>${c.name}</b><p>${c.hist}</p><p class="sug">${c.sug}</p></div></div>`).join('');
 $('#kpiOrders').textContent=state.orders.length;
 $('#kpiProd').textContent=Object.values(prod).reduce((a,b)=>a+b,0);
 $('#kpiWait').textContent=state.orders.filter(o=>o.pay!=='confirmado').length;
 countKpis(); glowPanels(newN);
}

function countKpis(){[['#kpiOrders',state.orders.length],['#kpiProd',+$('#kpiProd').textContent||0],['#kpiWait',state.orders.filter(o=>o.pay!=='confirmado').length]].forEach(([sel,target])=>{
 const el=$(sel);if(!el)return;const from=+el.dataset.v||0;el.dataset.v=target;
 if(matchMedia('(prefers-reduced-motion: reduce)').matches||from===target){el.textContent=target;return;}
 const t0=performance.now();(function tick(t){const k=Math.min(1,(t-t0)/650);
  el.textContent=Math.round(from+(target-from)*(1-Math.pow(1-k,3)));
  if(k<1)requestAnimationFrame(tick);})(t0);});}
function glowPanels(newN){if(!newN)return;['#panelSheet','#panelCal','#panelProd','#panelClients'].forEach((sel,i)=>{
 const el=$(sel);if(!el)return;setTimeout(()=>{el.classList.remove('updated');void el.offsetWidth;el.classList.add('updated');},i*180);});}
function confirmPay(n){const o=state.orders.find(x=>x.n===n);if(!o||o.pay==='confirmado')return;
 o.pay='confirmado';chime(880);renderOrders(n);flash('#panelProd');
 if(state.lastOrder&&state.lastOrder.n===n){$('#folha').innerHTML=folhaHTML(o);
  botSay(`Pagamento confirmado pela Li. A sua encomenda nº ${n} entrou em produção para ${o.slot} em ${o.loc}. Obrigado pela preferência!`);}}
'''
html += r'''
/* conversa WhatsApp */
const chatEl=$('#chat');
function addMsg(text,cls){const d=document.createElement('div');d.className='msg '+cls;d.textContent=text;
 chatEl.appendChild(d);chatEl.scrollTop=chatEl.scrollHeight;return d;}
function botSay(text,delay=650){return new Promise(res=>{const t=document.createElement('div');
 t.className='typing';t.innerHTML='<i></i><i></i><i></i>';chatEl.appendChild(t);chatEl.scrollTop=chatEl.scrollHeight;
 setTimeout(()=>{t.remove();addMsg(text,'bot');chime(520);res();},delay);});}
function quick(opts){$('#quick').innerHTML=opts.map(o=>`<button data-q="${o}">${o}</button>`).join('');
 $$('#quick [data-q]').forEach(b=>b.onclick=()=>handleClient(b.dataset.q));}
async function startChat(){chatEl.innerHTML='';state.step='product';
 await botSay('Olá! Sou o atendimento da Salgadinhos da Li, em Almancil. Temos kits de Passagem de Ano a 49,00 € e pão de queijo quentinho, 20 por 20,00 €. O que deseja encomendar?',500);
 quick(['Quero o Kit 1','Quero o Kit 2','Quero o Kit 3','Pão de queijo']); }
async function handleClient(text){
 addMsg(text,'me');quick([]);
 const low=text.toLowerCase();
 if(state.step==='product'){
  const map={'kit 1':'kit1','kit 2':'kit2','kit 3':'kit3','pão':'pao','pao':'pao'};
  const hit=Object.keys(map).find(k=>low.includes(k));
  if(!hit){await botSay('Posso ajudar com o Kit 1, Kit 2, Kit 3 ou pão de queijo. Qual prefere?');
   quick(['Quero o Kit 1','Quero o Kit 2','Quero o Kit 3','Pão de queijo']);return;}
  PRODUCTS.forEach(p=>state.qty[p.id]=0);state.qty[map[hit]]=1;renderCalc();flash('#panelCalc');
  const p=PRODUCTS.find(x=>x.id===map[hit]);state.step='loc';
  await botSay(`${p.name}: ${p.desc}. Fica ${eur(p.price)}. Para onde é a entrega? A taxa é calculada por localidade, a partir de 5,00 € no Algarve.`);
  quick(LOCS.map(l=>l[0]));return;}
 if(state.step==='loc'){
  const hit=LOCS.find(l=>low.includes(l[0].toLowerCase().split(' ')[0]));
  if(!hit){await botSay('Entregamos em Almancil, Estoi, Vilamoura, Loulé, Faro e São Brás de Alportel. Qual é a sua localidade?');
   quick(LOCS.map(l=>l[0]));return;}
  state.loc=hit[0];$('#locSel').value=state.loc;renderCalc();
  const free=DAYS.flatMap(([d,ss])=>ss.map(h=>d+' · '+h)).filter(k=>!state.busy.has(k)).slice(0,4);
  state.step='slot';flash('#panelAgenda');
  await botSay(`Entrega em ${state.loc}: taxa de ${eur(fee())}. Consultei a agenda e estes horários estão livres. Qual prefere?`);
  quick(free);return;}
 if(state.step==='slot'){
  const hit=DAYS.flatMap(([d,ss])=>ss.map(h=>d+' · '+h)).find(k=>text.includes(k.split(' · ')[1])&&text.includes(k.split(' · ')[0].split(' ')[1]));
  if(!hit||state.busy.has(hit)){await botSay('Esse horário não está livre na agenda. Escolha um dos horários livres, por favor.');
   quick(DAYS.flatMap(([d,ss])=>ss.map(h=>d+' · '+h)).filter(k=>!state.busy.has(k)).slice(0,4));return;}
  state.slot=hit;renderAgenda();renderCalc();state.step='name';
  await botSay(`Perfeito, ${state.slot} está reservado para si. Qual é o seu nome para a folha de encomenda?`);
  quick(['Ana M. (demonstração)']);return;}
 if(state.step==='name'){
  state.draftName=text;renderCalc();state.step='confirm';const t=totals();
  await botSay(`Resumo da sua encomenda, ${text}:\n${itemsText()}\nEntrega: ${state.loc}, ${state.slot}\nProdutos: ${eur(t.sub)}${t.disc?'\nDesconto: − '+eur(t.disc):''}\nTaxa de entrega: ${eur(t.fee)}\nTotal: ${eur(t.total)}\nPagamento por MB Way. Confirmo a encomenda?`);
  quick(['Confirmar encomenda','Quero ajustar']);return;}
 if(state.step==='confirm'){
  if(low.includes('ajustar')){state.step='product';
   await botSay('Sem problema. Ajuste as quantidades no orçamento ao lado, ou diga-me o que prefere.');
   quick(['Quero o Kit 1','Quero o Kit 2','Quero o Kit 3','Pão de queijo']);return;}
  await closeOrder();return;}
 await botSay('Obrigado! Se quiser fazer outra encomenda, diga-me o que deseja.');
 quick(['Quero o Kit 1','Quero o Kit 3','Pão de queijo']);state.step='product';
}
async function closeOrder(){
 const t=totals();
 const o={n:state.nextN++,client:state.draftName||'Cliente (demonstração)',items:itemsText(),slot:state.slot,
  loc:state.loc,total:t.total,fee:t.fee,disc:t.disc,pay:'pendente',comp:compOf(),lines:currentLines()};
 state.orders.push(o);state.lastOrder=o;state.busy.add(state.slot);
 if(!state.clients.some(c=>c.name===o.client.split(' ')[0]+' '+(o.client.split(' ')[1]||'')))
  state.clients.unshift({name:o.client.replace(' (demonstração)',''),hist:'Nova cliente · primeira encomenda: '+o.items,
   sug:'Agradecer após a entrega e sugerir o próximo kit em época de festa.'});
 renderAgenda();renderOrders(o.n);$('#folha').innerHTML=folhaHTML(o);
 addMsg('Folha de encomenda nº '+o.n+' gerada · planilha e calendário registados','sys');
 flash('#folhaPanel');setTimeout(()=>flash('#panelSheet'),500);setTimeout(()=>flash('#panelCal'),1000);
 setTimeout(()=>flash('#panelMbway'),1500);chime(740);
 await botSay(`Encomenda nº ${o.n} registada! Enviei o pedido de pagamento MB Way de ${eur(o.total)}. Assim que a Li confirmar o pagamento, a sua encomenda entra em produção.`,800);
 state.step='done';
}
$('#chatForm').onsubmit=e=>{e.preventDefault();const v=$('#chatText').value.trim();if(!v)return;$('#chatText').value='';handleClient(v);};
$('#locSel').innerHTML=LOCS.map(l=>`<option>${l[0]}</option>`).join('');
$('#locSel').onchange=e=>{state.loc=e.target.value;renderCalc();};
$('#discSel').onchange=e=>{state.disc=+e.target.value;renderCalc();};
$('#slotSel').onchange=e=>{state.slot=e.target.value.replace(' (ocupado)','');renderAgenda();renderFolhaPreview();};

/* demonstração guiada */
let guiding=false;
const wait=ms=>new Promise(r=>setTimeout(r,ms));
async function guided(){
 if(guiding)return;guiding=true;resetDemo();
 document.querySelector('#sistema').scrollIntoView({behavior:'smooth'});
 const st=$('#demoStatus');
 st.textContent='Demonstração a correr: a cliente pede no WhatsApp...';await wait(900);
 await handleClient('Quero o Kit 1');await wait(700);
 st.textContent='Orçamento calculado e agenda consultada...';
 await handleClient('Vilamoura');await wait(700);
 await handleClient('Qua 31/12 · 16:00');await wait(500);
 await handleClient('Ana M. (demonstração)');await wait(700);
 st.textContent='A fechar: folha, planilha e calendário a registar...';
 await handleClient('Confirmar encomenda');await wait(1600);
 document.querySelector('#panelMbway').scrollIntoView({behavior:'smooth',block:'center'});
 st.textContent='MB Way a aguardar. Agora a Li confirma com um toque...';await wait(1700);
 if(state.lastOrder)confirmPay(state.lastOrder.n);
 await wait(900);document.querySelector('#panelProd').scrollIntoView({behavior:'smooth',block:'center'});
 st.textContent='Produção atualizada e cliente no histórico de fidelização. É assim, todos os dias.';
 guiding=false;}
function resetDemo(){const keepSound=state.sound;state=seed();state.sound=keepSound;
 $('#locSel').value=state.loc;$('#discSel').value='0';
 renderAgenda();renderCalc();renderOrders();startChat();$('#demoStatus').textContent='';}
$('#guidedBtn').onclick=guided;$('#guidedBtn2').onclick=guided;
$('#resetBtn').onclick=()=>{resetDemo();document.querySelector('#sistema').scrollIntoView({behavior:'smooth'});};

/* efeitos */
(function(){const c=$('#particles'),x=c.getContext('2d');let W,H,ps=[];
 function size(){W=c.width=innerWidth;H=c.height=innerHeight;
  ps=Array.from({length:Math.min(90,W/14)},()=>({x:Math.random()*W,y:Math.random()*H,r:Math.random()*2.2+.6,s:Math.random()*.45+.12,o:Math.random()*.6+.2}));}
 size();addEventListener('resize',size);
 (function loop(){x.clearRect(0,0,W,H);ps.forEach(p=>{p.y-=p.s;if(p.y<-4){p.y=H+4;p.x=Math.random()*W;}
  x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fillStyle=`rgba(255,190,110,${p.o})`;x.fill();});
  requestAnimationFrame(loop);})();})();
(function(){const card=$('#tiltCard');if(!card||matchMedia('(hover:none)').matches)return;
 card.parentElement.onmousemove=e=>{const r=card.getBoundingClientRect();
  const dx=(e.clientX-r.left)/r.width-.5,dy=(e.clientY-r.top)/r.height-.5;
  card.style.transform=`rotateY(${dx*9}deg) rotateX(${-dy*9}deg)`;};
 card.parentElement.onmouseleave=()=>card.style.transform='';})();
(function(){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)e.target.classList.add('in');}),{threshold:.12});
 $$('.reveal').forEach(el=>io.observe(el));
 setTimeout(()=>$$('.reveal').forEach(el=>el.classList.add('in')),2600);})();

renderAgenda();renderCalc();renderOrders();startChat();
addEventListener('load',()=>setTimeout(()=>$('#loader').classList.add('done'),350));
setTimeout(()=>{const l=$('#loader');l.classList.add('done');setTimeout(()=>l.remove(),500);},1100);
</script></body></html>'''

for k, v in I.items():
    html = html.replace('__' + k.upper() + '__', v)
html = html.replace('__WA__', WA)
assert '__' not in html, [w for w in html.split() if '__' in w][:5]
with open(os.path.join(BASE, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(html)
print('index.html', len(html))
