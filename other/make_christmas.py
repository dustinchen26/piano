
# -*- coding: utf-8 -*-
"""
讀取 index.html -> 產生 index_christmas.html
用法: python make_christmas.py [輸入.html] [輸出.html]
"""
import sys, pathlib
src = pathlib.Path(sys.argv[1] if len(sys.argv)>1 else "index.html")
dst = pathlib.Path(sys.argv[2] if len(sys.argv)>2 else "index_christmas.html")
html = src.read_text(encoding="utf-8")

# 1) 標題與文字
repls = [
 ("<title>For Winny電子琴~by Dustin</title>", "<title>🎄 Merry Christmas Winny ❤️ by Dustin</title>"),
 ("歡迎使用 For Winny 電子琴", "🎄 Winny，聖誕快樂！"),
 ("支援手機多指觸控和弦與自動示範彈奏", "這是我 12/25 送妳的小禮物 ❤️ 打開聲音，有驚喜喔"),
 ("For Winny電子琴", "🎄 For Winny · 聖誕快樂"),
 ("~by Dustin", "❤️ by Dustin"),
 ("🔊 我知道了，啟動音效並開始彈奏！", "🎁 點我打開禮物・播放聖誕歌 🎄"),
 ("內建歌曲（給愛麗絲、小星星、小幸運、聖誕歌）", "內建歌曲（月亮代表我的心、給愛麗絲、小星星、小幸運、聖誕歌）"),
]
for a,b in repls: html = html.replace(a,b)

# 在教學區最前面塞祝福卡
blessing = """
<div class="p-3 rounded-xl bg-gradient-to-br from-rose-500/25 to-emerald-500/20 border border-rose-300/50 text-center">
  <div class="text-2xl mb-1">🎄✨❤️✨🎄</div>
  <p class="font-black text-white">Winny，Merry Christmas!</p>
  <p class="text-rose-100 mt-1">謝謝妳陪我走過今年的每一天。<br>願妳的聖誕像雪一樣純白、像燈一樣閃亮，<br>而我的心，就像月亮一樣，一直陪著妳。🌙</p>
  <p class="text-amber-200 font-bold mt-2">按下禮物，會自動為妳彈《月亮代表我的心》🎹</p>
</div>
"""
html = html.replace('<div class="space-y-2 text-xs sm:text-sm text-slate-200 leading-relaxed">',
                    '<div class="space-y-2 text-xs sm:text-sm text-slate-200 leading-relaxed">' + blessing, 1)

# 2) 新增歌曲：月亮代表我的心 (C大調, 右手旋律 + c=左手和弦, 沿用原格式)
# 旋律: 你問我愛你有多深 G C E G C B E G / 我愛你有幾分 G A B C' A G ...
def N(n,s,d,l,c=None):
    chord = f", c: {c}" if c else ""
    return f"{{ n: '{n}', s: '{s}', d: {d}, l: '{l}'{chord} }}"
C=['C3','E3','G3']; F=['F3','A3','C4']; G=['G3','B3','D4']; Am=['A3','C4','E4']; Em=['E3','G3','B3']
rows = [
 [('G3','.5',.5,'你',None),('C4','1•',1.5,'問',None),('E4','3•',.5,'我',None),('G4','5•',1,'愛',None),('C4','1•',.5,'你',None),('B3','7',1.5,'有',None),('E4','3•',1,'多深',None),('G4','5•',1,'我',None),('A4','6•',1.5,'愛',None),('B4','7•',.5,'你',None),('C5','1••',1,'有',None),('A4','6•',1,'幾',None),('G4','5•',2,'分',None),('E4','3•',.5,'我',None),('D4','2•',.5,'的',None),('C4','1•',1.5,'情',None),('C4','1•',.5,'也',None),('C4','1•',1,'真',None),('E4','3•',.5,'我',None),('D4','2•',.5,'的',None),('C4','1•',1.5,'愛',None),('C4','1•',.5,'也',None),('C4','1•',1,'真',None),('D4','2•',.5,'月',None),('E4','3•',.5,'亮',None),('D4','2•',1.5,'代',None),('C4','1•',.5,'表',None),('A3','6',.5,'我',None),('D4','2•',.5,'的',None),('E4','3•',.5,'—',None),('D4','2•',3,'心',None)],
 [('G3','.5',.5,'你',None),('C4','1•',1.5,'問',None),('E4','3•',.5,'我',None),('G4','5•',1,'愛',None),('C4','1•',.5,'你',None),('B3','7',1.5,'有',None),('E4','3•',1,'多深',None),('G4','5•',1,'我',None),('A4','6•',1.5,'愛',None),('B4','7•',.5,'你',None),('C5','1••',1,'有',None),('A4','6•',1,'幾',None),('G4','5•',2,'分',None),('E4','3•',.5,'我',None),('D4','2•',.5,'的',None),('C4','1•',1.5,'情',None),('C4','1•',.5,'不',None),('C4','1•',1,'移',None),('E4','3•',.5,'我',None),('D4','2•',.5,'的',None),('C4','1•',1.5,'愛',None),('C4','1•',.5,'不',None),('C4','1•',1,'變',None),('D4','2•',.5,'月',None),('E4','3•',.5,'亮',None),('D4','2•',1.5,'代',None),('A3','6',.5,'表',None),('B3','7',.5,'我',None),('C4','1•',.5,'的',None),('D4','2•',.5,'—',None),('C4','1•',3,'心',None)]
]
notes_js = ",\n                    ".join(", ".join(N(*x) for x in r) for r in rows)
song = f""",
            {{
                id: 'moon-represents-my-heart',
                title: '🌙 月亮代表我的心',
                tempo: 66,
                phrases: ['你問我愛你有多深','我愛你有幾分','我的情也真','我的愛也真','月亮代表我的心','你問我愛你有多深','我愛你有幾分','我的情不移','我的愛不變','月亮代表我的心'],
                notes: [
                    {notes_js}
                ]
            }}
"""
marker = "\n        ];\n\n        function isFreePlaySong"
assert marker in html, "找不到 SONG_LIBRARY 結尾，html 版本可能不同"
if "moon-represents-my-heart" not in html:
    html = html.replace(marker, song + marker, 1)

# 3) 開場特效: 雪花 + 彩燈 + 愛心 + 彩帶爆發 (純 canvas, 不需外部套件)
effect = r"""
<style>
#xmasSnow{position:fixed;inset:0;pointer-events:none;z-index:40}
body{background:#ffffff!important;background-image:linear-gradient(180deg,#fff7ed,#ffffff 40%,#fdf2f8)!important;color:#1e293b!important}
.synth-chassis{background:linear-gradient(180deg,#ffffff,#f1f5f9)!important;border-color:#e2e8f0!important;position:relative;z-index:50}
.tutor-bar{background:#fffbeb!important}
header{position:relative!important;z-index:90!important}
h1{position:relative;z-index:91;font-size:clamp(19px,3.2vw,26px)!important;background-image:linear-gradient(90deg,#be123c,#15803d)!important;-webkit-background-clip:text!important;background-clip:text!important;color:transparent!important}
h1+span{position:relative;z-index:91;font-size:clamp(13px,2vw,16px)!important;color:#334155!important;font-weight:700}
header button,header select{font-size:15px!important;min-height:36px}
#songSelector{font-size:16px!important;font-weight:800;min-height:40px;max-width:52vw}
.compact-btn{font-size:16px!important;min-height:40px;padding:6px 14px!important}
.tutor-bar{font-size:16px!important}
button{font-size:15px}
.ktv-char{font-size:clamp(24px,4.6vw,36px)!important}
#ktvLine{flex-wrap:nowrap;max-width:100%}
#tutorFeedbackText{color:#047857!important;font-size:16px!important}
#welcomeGuideModal{background:rgba(255,255,255,.94)!important;z-index:100!important}
#welcomeGuideModal>div{background:#ffffff!important;max-width:min(94vw,560px)!important;text-align:center!important;padding:28px 22px!important}
#welcomeGuideModal *{color:#1f2937!important}
#startPlayModalBtn{background:linear-gradient(90deg,#e11d48,#16a34a)!important;color:#ffffff!important;font-size:clamp(20px,5vw,26px)!important;padding:16px 20px!important;border-radius:18px!important}
@media(max-width:640px){h1{font-size:19px!important}#songSelector{font-size:15px!important;max-width:44vw}.compact-btn{font-size:15px!important;padding:6px 10px!important}.ktv-char{font-size:26px!important}}
/* 紅框文字撐滿每個區域 */
header{gap:8px!important}
header>div:first-child{flex:1;min-width:0}
header button{font-size:clamp(15px,2.4vw,20px)!important;min-height:46px;padding:8px 16px!important}
h1{font-size:clamp(23px,4.4vw,38px)!important}
h1+span{font-size:clamp(15px,2.6vw,22px)!important}
.tutor-bar{gap:6px!important;padding:6px 8px!important}
.tutor-bar>div{width:100%;display:flex;gap:6px}
.tutor-bar>div>div{flex:1;display:flex;gap:6px;min-width:0}
.tutor-bar label{font-size:clamp(17px,2.8vw,24px)!important;align-self:center;color:#92400e!important}
#songSelector{flex:1.6;min-width:0;max-width:none!important;font-size:clamp(17px,2.8vw,24px)!important;min-height:54px}
.compact-btn{flex:1;justify-content:center;font-size:clamp(16px,2.7vw,23px)!important;min-height:54px;padding:10px 8px!important;white-space:nowrap}
.preset-btn{flex:1}
#tutorFeedbackText{font-size:clamp(16px,2.6vw,22px)!important}
#songProgressBadge{font-size:clamp(13px,2vw,16px)!important;padding:6px 10px}
.ktv-char{font-size:clamp(30px,7vw,54px)!important}
#activeNotesDisplay{font-size:15px!important}
@media(max-width:640px){h1{font-size:6vw!important}h1+span{font-size:4vw!important}.compact-btn{font-size:4.3vw!important;min-height:48px;padding:8px 2px!important}#songSelector{font-size:4.3vw!important;min-height:48px}.tutor-bar label{font-size:4.3vw!important}.ktv-char{font-size:9vw!important}header button{font-size:3.8vw!important;min-height:42px;padding:6px 8px!important}#tutorFeedbackText{font-size:4.2vw!important}}
#xmasLights{position:fixed;top:0;left:0;right:0;height:26px;pointer-events:none;z-index:1;opacity:.55;display:flex;justify-content:space-around}
#xmasLights i{width:9px;height:9px;border-radius:50%;margin-top:8px;animation:tw 1s infinite alternate}
@keyframes tw{from{opacity:.25;transform:scale(.8)}to{opacity:1;transform:scale(1.25)}}
.xmas-heart{position:fixed;z-index:82;pointer-events:none;font-size:22px;animation:floatUp 2.6s ease-out forwards}
@keyframes floatUp{to{transform:translateY(-180px) rotate(20deg);opacity:0}}
#xmasBanner{position:fixed;left:50%;top:16%;transform:translate(-50%,-50%) scale(.6);z-index:95;pointer-events:none;
 font-weight:900;font-size:clamp(28px,7vw,64px);color:#e11d48;text-align:center;opacity:0;
 text-shadow:0 0 18px #f43f5e,0 0 42px #22c55e;transition:all .7s cubic-bezier(.2,1.6,.4,1)}
#xmasBanner.show{opacity:1;transform:translate(-50%,-50%) scale(1)}
/* 最小行高緊湊：高度還給琴鍵 */
header,.tutor-bar,.compact-btn,#songSelector,.preset-btn,h1,h1+span,#tutorFeedbackText,.ktv-char{line-height:1.05!important}
header{margin-bottom:2px!important}
header button{min-height:32px!important;padding:3px 12px!important;font-size:clamp(14px,2vw,18px)!important}
h1{font-size:clamp(20px,3.4vw,30px)!important}
h1+span{font-size:clamp(13px,2vw,18px)!important}
.tutor-bar{gap:3px!important;padding:3px 6px!important}
.tutor-bar>div{gap:4px}
.tutor-bar label{font-size:clamp(15px,2.2vw,20px)!important}
#songSelector{min-height:34px!important;font-size:clamp(15px,2.2vw,20px)!important;padding:2px 6px!important}
.compact-btn{min-height:34px!important;padding:3px 6px!important;font-size:clamp(14px,2.2vw,20px)!important}
#tutorFeedbackText{font-size:clamp(14px,2vw,18px)!important}
#ktvLyrics{overflow:hidden!important;min-height:0!important}
#ktvLine{max-width:100%;overflow:hidden;flex-wrap:nowrap}
.ktv-char{font-size:clamp(20px,3.6vw,32px)!important}
@media(max-width:640px){h1{font-size:5vw!important}h1+span{font-size:3.4vw!important}.compact-btn{font-size:3.9vw!important;min-height:32px!important;padding:2px!important}#songSelector{font-size:3.9vw!important;min-height:32px!important}.tutor-bar label{font-size:3.9vw!important}.ktv-char{font-size:6.5vw!important}header button{font-size:3.6vw!important;min-height:30px!important;padding:2px 6px!important}#tutorFeedbackText{font-size:3.8vw!important}}
/* 防切字 */
header{padding-top:8px!important;overflow:visible!important}
h1{line-height:1.3!important;overflow:visible!important}
#songSelector{flex:2.4!important;text-overflow:clip}
#demoPlayBtn,#toggleGuideBtn,#resetSongBtn{flex:.85!important}
</style>
<canvas id="xmasSnow"></canvas><div id="xmasLights"></div>
<div id="xmasBanner">🎄 Merry Christmas<br>Winny ❤️</div>
<script>
(function(){
 const cols=['#f43f5e','#facc15','#22c55e','#38bdf8','#e879f9'];
 const lights=document.getElementById('xmasLights');
 for(let i=0;i<36;i++){const d=document.createElement('i');d.style.background=cols[i%5];
   d.style.boxShadow=`0 0 12px 3px ${cols[i%5]}`;d.style.animationDelay=(i*0.07)+'s';lights.appendChild(d);}
 const cv=document.getElementById('xmasSnow'),ctx=cv.getContext('2d');let W,H,flakes=[],confetti=[];
 function resize(){W=cv.width=innerWidth;H=cv.height=innerHeight;}resize();addEventListener('resize',resize);
 for(let i=0;i<140;i++)flakes.push({x:Math.random()*innerWidth,y:Math.random()*innerHeight,r:1+Math.random()*3,s:.4+Math.random()*1.4,ph:Math.random()*6.28});
 window.xmasBurst=function(){
   document.getElementById('xmasBanner').classList.add('show');
   setTimeout(()=>document.getElementById('xmasBanner').classList.remove('show'),3800);
   for(let i=0;i<220;i++)confetti.push({x:W/2,y:H*0.35,vx:(Math.random()-.5)*16,vy:-Math.random()*13-4,
     w:5+Math.random()*7,h:8+Math.random()*8,c:cols[i%5],rot:Math.random()*6.28,vr:(Math.random()-.5)*.3,life:1});
   for(let i=0;i<18;i++)setTimeout(()=>spawnHeart(innerWidth*(.15+Math.random()*.7),innerHeight*.85),i*140);
 };
 function spawnHeart(x,y){const h=document.createElement('div');h.className='xmas-heart';
   h.textContent=['❤️','💖','🎄','✨','🌙'][Math.floor(Math.random()*5)];
   h.style.left=x+'px';h.style.top=y+'px';document.body.appendChild(h);setTimeout(()=>h.remove(),2700);}
 addEventListener('pointerdown',e=>spawnHeart(e.clientX,e.clientY));
 (function draw(){requestAnimationFrame(draw);ctx.clearRect(0,0,W,H);
   ctx.fillStyle='rgba(125,211,252,.85)';
   flakes.forEach(f=>{f.y+=f.s;f.ph+=.01;f.x+=Math.sin(f.ph)*.6;if(f.y>H){f.y=-5;f.x=Math.random()*W;}
     ctx.beginPath();ctx.arc(f.x,f.y,f.r,0,6.29);ctx.fill();});
   confetti=confetti.filter(p=>p.life>0&&p.y<H+30);
   confetti.forEach(p=>{p.x+=p.vx;p.y+=p.vy;p.vy+=.28;p.vx*=.99;p.rot+=p.vr;p.life-=.004;
     ctx.save();ctx.translate(p.x,p.y);ctx.rotate(p.rot);ctx.globalAlpha=Math.max(p.life,0);
     ctx.fillStyle=p.c;ctx.fillRect(-p.w/2,-p.h/2,p.w,p.h);ctx.restore();});
 })();
 // 一打開就驚喜 (視覺), 按下禮物後自動選月亮代表我的心並示範彈奏 (瀏覽器規定聲音需點擊)
 setTimeout(()=>window.xmasBurst(),450);
 (function(){const m=document.getElementById('welcomeGuideModal');if(!m)return;
  const btn=document.getElementById('startPlayModalBtn');const box=m.firstElementChild;
  box.innerHTML=`<div style="font-size:54px;line-height:1">🎄❤️🎄</div>
   <div style="font-weight:900;color:#be123c;font-size:clamp(38px,10vw,60px);line-height:1.15;margin-top:10px">Winny<br>聖誕快樂！</div>
   <div style="font-weight:900;color:#15803d;font-size:clamp(34px,9vw,54px);line-height:1.2;margin-top:8px">我愛你 ❤️</div>
   <p style="font-size:clamp(17px,4.5vw,21px);font-weight:700;margin:16px 0 4px">這是我 12/25 送妳的小禮物</p>
   <p style="font-size:15px;color:#475569;margin:0 0 14px">🔊 記得開聲音（iPhone 請關靜音）</p>
   <div style="text-align:left;background:#fffbeb;border:2px solid #fcd34d;border-radius:16px;padding:14px 18px;margin:0 0 20px;font-size:clamp(19px,5.2vw,25px);font-weight:900;line-height:1.7">
    1️⃣ 點下面按鈕，聽聖誕歌 🎁<br>
    2️⃣ 選琴譜，按 ▶ 自動示範 🎼<br>
    3️⃣ 開亮燈，照亮的琴鍵彈 💡<br>
    4️⃣ 也能直接用手指彈 🎹
   </div>`;
  if(btn)box.appendChild(btn);})();
 document.addEventListener('DOMContentLoaded',()=>{
   document.getElementById('startPlayModalBtn')?.addEventListener('click',()=>{
     window.xmasBurst();
     setTimeout(()=>{
       const sel=document.getElementById('songSelector');
       const idx=[...sel.options].findIndex(o=>o.textContent.includes('聖誕歌'));
       if(idx>=0){sel.value=idx;sel.dispatchEvent(new Event('change',{bubbles:true}));
         setTimeout(()=>document.getElementById('demoPlayBtn')?.click(),500);}
     },700);
   });
 });
})();
</script>
"""
html = html.replace("phrases: ['叮叮噹叮叮噹鈴聲多響亮你看他不避風霜面容多麼慈祥','叮叮噹叮叮噹鈴聲多響亮他給我們帶來幸福大家喜洋洋']",
"phrases: ['叮叮噹叮叮噹','鈴聲多響亮','你看他不避風霜','面容多麼慈祥','叮叮噹叮叮噹','鈴聲多響亮','他給我們帶來幸福','大家喜洋洋']")
html = html.replace("noteCharEntries.push({ index: idx, char: item.l });",
                    "[...item.l].forEach(ch=>noteCharEntries.push({ index: idx, char: ch }));")
if "xmasSnow" not in html:
    html = html.replace("</body>", effect + "\n</body>", 1)

dst.write_text(html, encoding="utf-8")
print(f"完成: {src} -> {dst} ({len(html)} chars)")
