"""Build an offline presentation from the original embedded artwork. Python 3.9+."""
import re, sys
from pathlib import Path
source = Path(sys.argv[1] if len(sys.argv)>1 else 'index.html')
dest = Path(sys.argv[2] if len(sys.argv)>2 else 'talk.html')
if source.resolve()==dest.resolve(): raise ValueError('Keep the original file')
s=source.read_text(encoding='utf8')
def part(a,b):
    start=s.index(a)
    return s[start:s.index(b,start)]
head=re.sub('<title>.*?</title>','<title>我正在如何认识自己？ · 魏子奇</title>',s[:s.index('</head>')])
poster=part('<button class="poster"', '</button>')+'</button>'
poster=poster.replace('打开校园相册','自我介绍').replace('按一下快门','按快门，认识我')
memory=part('<section id="memory"', '</section>')+'</section>'
memory=memory.replace('进入 AI 评测','继续分享')
sd=part('const deskEl=',"$('#proceed').onclick").replace('if(here===6)',"if(current()===2)")
out=head+'''
<style>
:root{scroll-padding-top:0}body{--bar:64px}header{background:var(--paper)}
#top{position:relative;height:100svh;min-height:0}#top h1{font-size:min(6.7vw,12vh);line-height:1.17}
#top .intro p{font-size:clamp(16px,1.55vw,30px)}
#top .base{bottom:4vh}.down{cursor:pointer}
#friends,.sheet{min-height:calc(100svh - var(--bar));padding:5vh 7%;display:flex;flex-direction:column;justify-content:center}
#friends .spread{margin:0 0 2vh;align-items:center}#friends h2,.sheet h2{font-size:min(4vw,7vh);line-height:1.3}
#friends .lineup{width:min(75vw,105vh);padding-top:min(32.25vw,45.15vh);margin:0 auto;background-size:100% auto}
#friends .person{padding:0;position:static;transform:none}
.person strong{font-size:clamp(15px,1.4vw,30px);margin:0}
.lineup:not(.selected):after{opacity:0}
#fans{display:block;width:min(75vw,105vh);height:15vh;margin:0 auto;overflow:visible}
#fans path{fill:none;stroke:#c14727;stroke-width:2;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.05s cubic-bezier(.25,.55,.25,1)}
#fans.draw path{stroke-dashoffset:0}
#bubble{position:absolute;z-index:8;bottom:89%;width:min(29vw,47vh);background:white;color:#242620;box-shadow:0 10px 34px #24262022;border-radius:18px;padding:1vw 2.7vw 1vw 1.3vw;transform-origin:var(--tail) 100%}
#bubble:after{content:'';position:absolute;top:99%;left:var(--tail);border:12px solid transparent;border-top:16px solid white;transform:translateX(-50%)}
#bubble h3{font-size:clamp(18px,1.6vw,34px);margin:0 0 .5em}
#bubble p{font-size:clamp(15px,1.22vw,28px);line-height:1.6;margin:0}
#dismiss{position:absolute;top:6px;right:7px;font-size:21px;padding:5px 10px}
#read{font-weight:bold;margin-top:.8em;color:#a33316}
#friends .after{margin:3vh 0 0 auto;font-weight:600}
.sheet small{margin-bottom:4vh;color:#a33316}.sheet h2{margin-bottom:5vh}
.sheet p{font-size:clamp(19px,2.25vw,48px);margin:1vh 0;line-height:1.65}
.sheet p b{display:inline-block;min-width:13vw}
#work,#skills{display:flex;padding:7%;background:#21241f;color:#f6f4eb}
#work small,#skills small{color:#ffc09f}
.sheet button{align-self:flex-start;margin-top:5vh;border-bottom:2px solid var(--red);padding:10px 0}
@media(max-width:800px),(max-aspect-ratio:1/1){
#top{height:auto;min-height:100svh;display:block;padding:95px 6% 30px}#top h1{font-size:11vw}
#top .poster{position:relative;inset:auto;transform:none;margin:36px auto 50px;width:min(72vw,370px)}
#friends{padding:6vh 3%}#friends .lineup{width:94vw;padding-top:41vw}#fans{width:94vw;height:15vh}
#friends h2,.sheet h2{font-size:7vw}.person strong{padding:5px 1px;font-size:13px}
#bubble{top:auto;bottom:99%;width:min(76vw,350px);padding:14px 34px 14px 16px}
.sheet p b{display:block}#memory{min-height:calc(100svh - var(--bar))}
}
@media(prefers-reduced-motion:reduce){#fans path{transition:none}html{scroll-behavior:auto}}
</style></head>
<body><header><a href="#top" class="brand"><span class="mark">✳︎</span> ZIQI WEI</a><nav><a href="#friends">同学</a><a href="#memory">记忆卡</a><a href="#work">经历</a><a href="#skills">能力</a></nav><button id="full" class="play">全屏 ↗</button></header>
<main><section id="top"><div class="intro"><small>XIANGJIANG　 /　 2024</small><h1>我正在如何<br><span>认识自己？</span></h1><p>关于个人认知与能力体系的一些思考<br>魏子奇　 ·　 湘江卓越工程师学院</p></div>
'''+poster+'''
<div class="base spread"><button class="down" id="start">◎　自我介绍</button><small>CHANGSHA　 /　 HUNAN</small></div></section>
<section id="friends"><div class="spread"><h2>同一个学院，各自的方向。</h2><small>点选人物，展开介绍</small></div>
<svg id="fans" viewBox="0 0 1000 120" preserveAspectRatio="none" aria-hidden="true"></svg>
<div class="lineup"><div id="bubble" hidden aria-live="polite"><button id="dismiss" aria-label="关闭介绍">×</button><h3></h3><p></p><button id="read">打开我的记忆卡 →</button></div></div>
<button class="after">魏子奇的记忆卡　→</button></section>
'''+memory+'''
<section class="sheet" id="work"><small>01　 /　 中山</small><h2>工业设计学习</h2><p>Rhino 建模　·　KeyShot 渲染</p><button>康通电子 →</button></section>
<section class="sheet" id="kt"><small>02　 /　 康通电子</small><h2>从文总身上学到的事</h2><p>温和而坚定的管理方式</p><p>项目管理与风险应对</p><button>万兴科技 →</button></section>
<section class="sheet" id="ws"><small>03　 /　 万兴科技</small><h2>AI 美学评测</h2><p>图像生成　·　图像编辑　·　视频评测</p><button>回到最初的问题 →</button></section>
<section class="sheet" id="skills"><small>我的思考　 /　 仍在修正</small><h2>个人认知与能力体系</h2><p><b>认知能力</b>我如何理解世界、行业与自己？</p><p><b>底层能力</b>哪些能力能够支撑我持续学习和成长？</p><p><b>应用层能力</b>我如何将已有的能力应用到具体问题中？</p><button>继续 →</button></section>
<section class="sheet" id="closing"><small>魏子奇　 /　 湘江卓越工程师学院</small><h2>我正在如何认识自己？</h2><p>今天所分享的这些认知，也许在一年后、两年后，<br>我自己都会推翻其中的一部分。</p><p>但我想，这也是学习和成长本身的一部分。</p><button>回到开头 ↗</button></section></main>
<script>
const $=q=>document.querySelector(q),all=q=>[...document.querySelectorAll(q)],reduced=matchMedia('(prefers-reduced-motion:reduce)').matches;
const pages=all('main>section'),current=()=>pages.reduce((a,p,i)=>p.getBoundingClientRect().top<innerHeight*.5?i:a,0)
const height=()=>$('header').offsetHeight
function fit(){document.body.style.setProperty('--bar',height()+'px')}
fit();addEventListener('resize',fit)
function go(i){closeBio();const el=pages[i];if(!el)return;scrollTo({top:scrollY+el.getBoundingClientRect().top-height(),behavior:reduced?'instant':'smooth'})}
all('header a').forEach(a=>a.onclick=e=>{e.preventDefault();go(pages.indexOf($(a.hash)))})
$('#full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen?.()
let step=0;
const captions=[
 ['你好，我是<br><span>魏子奇。</span>','湖南农业大学 · 湘江卓越工程师学院<br>2024 级　 /　 摄影、设计与 AI 美学评测'],
 ['关于这次<br><span>分享</span>','我没有必要把自己包装成一个优秀学生的典型。'],
 ['关于这次<br><span>分享</span>','我没有必要把自己包装成一个优秀学生的典型。<br>更没有必要总结一套自己都还没有验证过的成功方法论。'],
 ['我想分享的<br>是<span>什么？</span>','我想聊聊自己是如何逐渐认识这个世界，<br>以及认识自己的。']
]
const initial=[$('h1').innerHTML,$('.intro p').innerHTML]
function intro(i){
 step=i;let data=i?captions[i-1]:initial;
 $('h1').innerHTML=data[0];$('.intro p').innerHTML=data[1]
 $('#start').textContent=['◎　自我介绍','关于这次分享 →','继续 →','继续 →','认识我的同学 →'][i]
 $('.hint').textContent=i?'下一步 →':'按快门，认识我'
 $('.poster').setAttribute('aria-label',$('#start').textContent)
 if(!reduced){if(i===1)$('#finder').animate([{opacity:0,scale:2},{opacity:1,scale:1},{opacity:0}],460)
 $('.intro').animate([{opacity:.1,translate:'0 8px'},{opacity:1,translate:'0 0'}],{duration:380,delay:i===1?200:0,fill:'backwards'})}
}
function advance(){step<4?intro(step+1):go(1)}
$('.poster').onclick=$('#start').onclick=advance
$('.poster').onpointermove=e=>{if(reduced||e.pointerType!='mouse')return;let r=e.currentTarget.getBoundingClientRect();for(let [k,v] of [['x',(e.clientX-r.left)/r.width],['y',(e.clientY-r.top)/r.height]])e.currentTarget.style.setProperty('--'+k,(v-.5)*25+'px')}
const people=[['困困','参与 AI 黑客松，和伙伴做产品原型，后来开始创业。'],['罗宇伦','玩乐队、弹吉他，也做过超声波定向扬声器。'],['鹏鹏','在优必选实习。'],['夏伟成','参与机器人战队硬件工作，也参与过智能泡茶机设计。'],['魏子奇','喜欢摄影和剪辑，目前在万兴科技做 AI 美学评测。']]
const group=$('.lineup'),bubble=$('#bubble');let selected=-1
function closeBio(){selected=-1;bubble.hidden=true;group.classList.remove('selected');all('.person').forEach(b=>b.setAttribute('aria-expanded','false'))}
function position(){
 if(selected<0)return
 let center=group.clientWidth*(selected+.5)/5,left=Math.max(0,Math.min(group.clientWidth-bubble.offsetWidth,center-bubble.offsetWidth/2))
 bubble.style.left=left+'px';bubble.style.setProperty('--tail',center-left+'px')
}
function choose(i){
 if(selected===i)return closeBio()
 closeBio();selected=i;bubble.hidden=false;group.classList.add('selected');group.style.setProperty('--person',i)
 all('.person')[i].setAttribute('aria-expanded','true')
 $('#bubble h3').textContent=people[i][0];$('#bubble p').textContent=people[i][1];$('#read').hidden=i!==4;position()
 if(!reduced)bubble.animate([{opacity:0,transform:'translateY(9px) scale(.94)'},{opacity:1,transform:'none'}],240)
}
people.forEach(([name],i)=>{
 let x=100+200*i
 $('#fans').insertAdjacentHTML('beforeend','<path pathLength="1" d="M500 0 V25 C500 75 '+x+' 48 '+x+' 118"/>')
 let b=document.createElement('button');b.className='person';b.style.setProperty('--n',i);b.innerHTML='<strong>'+name+'</strong>';b.setAttribute('aria-controls','bubble');b.onclick=()=>choose(i);group.append(b)
})
closeBio();addEventListener('resize',position)
new IntersectionObserver(es=>$('#fans').classList.toggle('draw',es[0].isIntersecting)).observe($('#fans'))
document.addEventListener('click',e=>{if(!e.target.closest('.lineup'))closeBio()})
$('#dismiss').onclick=closeBio
$('#read').onclick=$('.after').onclick=()=>go(2)
'''+sd+'''
$('#proceed').onclick=()=>go(3)
all('.sheet button').forEach((b,i)=>b.onclick=()=>{if(i===4){intro(0);resetSD()}go((4+i)%pages.length)})
addEventListener('keydown',e=>{
 if(e.altKey||e.ctrlKey||e.metaKey)return
 let k=current(),key=e.key;
 if(key==='Escape'){if(selected>=0)closeBio();else if(k===2)resetSD();return}
 if(k===1&&/^[1-5]$/.test(key)){choose(Number(key)-1);return}
 let dir=['ArrowRight','PageDown'].includes(key)?1:['ArrowLeft','PageUp'].includes(key)?-1:0
 if(!dir)return;e.preventDefault()
 if(k===0){if(dir===1)advance();else intro(Math.max(0,step-1));return}
 if(k===2){if(dir===1&&!reading)return loadSD();if(dir===-1&&reading)return resetSD()}
 go(k+dir)
})
</script></body></html>'''
dest.write_text(out,encoding='utf8')
