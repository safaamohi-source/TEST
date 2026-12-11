import html, json, importlib.util, sys
spec=importlib.util.spec_from_file_location("b","build.py"); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
e=html.escape
secs=[("m%d"%i,t,l,None) for i,(t,l) in enumerate(b.main)]+[("s"+n,t,l,n) for n,t,l in b.sub]
import zlib
ITEMS=[]
def li(inner,t,lab="نسخ",k=None):
    k=k or "k%08x"%zlib.crc32(t.encode())
    ITEMS.append((k,inner,t,lab))
    return f'<li data-k="{k}" data-t="{e(t)}"><button type="button" class="cp">{lab}</button><span class="r">{inner}</span><div class="acts"><button type="button" class="mv" data-d="-1" title="لفوق">▲</button><button type="button" class="mv" data-d="1" title="لتحت">▼</button><button type="button" class="ed">تعديل</button><button type="button" class="rm">حذف</button></div></li>'
def row(x):
    if isinstance(x,dict):
        t="\n".join([x["title"]]+["- "+y for y in x["sub"]])
        return li('<b>'+e(x["title"])+'</b><br>'+"<br>".join("• "+e(y) for y in x["sub"]),t)
    if isinstance(x,list): return li('<br>'.join(e(y) for y in x),"\n".join(x))
    if isinstance(x,tuple): lab,txt=x; return li(f'<b>{e(lab)}:</b> {e(txt)}',txt)
    return li(e(x),x)
opts="".join(f'<option value="{i}">{e(t)}</option>' for i,t,l,n in secs)
nav="".join(f'<a href="#{i}">{(n+") " if n else "")}{e(t)}</a>' for i,t,l,n in secs)
COPY_ALL={"الضمان","شروط الدفع"}
def flat(l):
    lines=[]
    for x in l:
        if isinstance(x,dict):
            lines.append((0,x["title"],False)); lines+= [(1,y,False) for y in x["sub"]]
        elif x.endswith(":") and x is l[0] and len(l)>1 and not x.startswith(("المقدم","الباقي","طرق")):
            lines.append((0,x,True))
        else: lines.append((0,x,False))
    return lines
def row_all(l):
    ls=flat(l); text="\n".join(("   ◦ " if lv else ("" if h else "• "))+t for lv,t,h in ls)
    if ls and ls[0][2] and False: pass
    text="\n".join((("      " if lv else "")+("◦ " if lv else ("" if h else "• ")))+t for lv,t,h in ls)
    show="".join('<div'+(' class="ind"' if lv else '')+'>'+('<b>' if h else ('◦ ' if lv else '• '))+e(t)+('</b>' if h else '')+'</div>' for lv,t,h in ls)
    return li(show,text,'نسخ الكل')
body0="".join(row_all(l) if t in COPY_ALL else "".join(row(x) for x in l) for i,t,l,n in secs)
import json as _j
ST=_j.load(open("state.json",encoding="utf-8"))
byk={k:(inner,t,lab) for k,inner,t,lab in ITEMS}
for k,v in ST["e"].items():
    if k in byk: byk[k]=(e(v),v,byk[k][2])
for k,v in ST["a"].items(): byk[k]=(e(v["t"]),v["t"],"نسخ")
_o=ST["o"].get("all",[])
order=[k for k in _o if k in byk]+[k for k,*_r in ITEMS if k not in _o]
order=[k for k in order if not ST["d"].get(k)]
final=[(k,)+byk[k] for k in order]
body='<section id="all"><ul>'+"".join(li(inner,t,lab,k) for k,inner,t,lab in final)+'</ul></section>'
page=f'''<title>ردود Mega Furniture</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600;700&display=swap">
<style>
/* single column of reply rows, each with its own copy button */
:root{{--bg:#fbfaf8;--fg:#17140f;--mut:#5d564c;--card:#fff;--line:#e4ded4;--acc:#c2410c;--accfg:#fff;--ok:#15803d;--bad:#b91c1c;font-family:"IBM Plex Sans Arabic",system-ui,sans-serif}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#16130f;--fg:#f3efe8;--mut:#b3aa9c;--card:#201c16;--line:#3a342b;--acc:#fb923c;--accfg:#1a1208;--ok:#4ade80;--bad:#f87171;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#16130f;--fg:#f3efe8;--mut:#b3aa9c;--card:#201c16;--line:#3a342b;--acc:#fb923c;--accfg:#1a1208;--ok:#4ade80;--bad:#f87171;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);padding-inline:16px;padding-block:20px 60px;font-size:17px;line-height:1.8}}
main{{max-width:760px;margin-inline:auto}}
h1{{font-size:1.7rem;margin:0;text-wrap:balance}}
.sub{{color:var(--mut);margin:4px 0 16px}}
#q{{width:100%;box-sizing:border-box;font:inherit;padding:10px 14px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--fg)}}
nav{{display:flex;flex-wrap:wrap;gap:8px;margin-block:16px 8px}}
nav a{{font-size:.85rem;font-weight:600;color:var(--fg);text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:2px 12px}}
nav a:hover{{border-color:var(--acc);color:var(--acc)}}
section{{margin-top:28px;scroll-margin-top:12px}}
h2{{font-size:1.3rem;font-weight:700;margin:0 0 10px;padding-bottom:4px;border-bottom:2px solid var(--acc);display:flex;gap:10px;align-items:baseline}}
h2 span{{color:var(--acc)}}
ul{{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:12px}}
li{{display:flex;gap:12px;align-items:center;justify-content:space-between;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:8px 14px}}
.r{{min-width:0;font-weight:600;user-select:text}}
.r b{{color:var(--acc)}}
.ind{{padding-right:22px}}
button{{flex:none;font:inherit;font-size:.85rem;font-weight:700;cursor:pointer;border:1px solid var(--acc);background:transparent;color:var(--acc);border-radius:6px;padding:2px 14px}}
button:hover,button:focus-visible{{background:var(--acc);color:var(--accfg);outline:none}}
button.done{{background:var(--ok);border-color:var(--ok);color:var(--accfg)}}
li[hidden],section[hidden],li.del{{display:none!important}}
li{{display:grid;grid-template-columns:auto 1fr;grid-template-areas:"r r" "cp acts";gap:10px 12px;align-items:center}}
li>.r{{grid-area:r}}li>.cp{{grid-area:cp}}li>.acts{{grid-area:acts;justify-self:end}}
.r{{white-space:pre-line;flex:1}}
.acts{{display:flex;gap:6px;flex:none;flex-wrap:wrap}}
button.ed{{border-color:var(--mut);color:var(--mut)}}button.rm,button.restore{{border-color:var(--bad);color:var(--bad)}}
button.ed:hover,button.ed:focus-visible{{background:var(--mut);color:var(--card)}}button.rm:hover,button.rm:focus-visible{{background:var(--bad);color:#fff}}
button.restore{{border-color:var(--ok);color:var(--ok)}}button.restore:hover{{background:var(--ok);color:var(--accfg)}}
button.mv{{padding:2px 8px;border-color:var(--line);color:var(--mut)}}button.addbtn{{margin-top:10px;padding:4px 16px}}
#top{{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-top:12px}}#top .edbox{{flex-basis:100%}}#ts{{font:inherit;padding:4px 8px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--fg);max-width:60%}}#top button.addbtn{{margin-top:0}}#bx,#bi{{border-color:var(--mut);color:var(--mut)}}#xbox textarea{{min-height:90px;direction:ltr;font-size:.8rem}}
li.editing>.r,li.editing>.acts,li.editing>.cp{{display:none}}
.edbox{{grid-column:1/-1;display:flex;flex-direction:column;gap:8px}}
.edbox textarea{{width:100%;box-sizing:border-box;min-height:110px;font:inherit;line-height:1.7;padding:10px;border:1px solid var(--acc);border-radius:8px;background:var(--bg);color:var(--fg)}}
#stat{{color:var(--mut);font-size:.85rem;margin:6px 0 0}}
#bin{{margin-top:32px;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:8px 14px}}
#bin summary{{cursor:pointer;font-weight:700}}
#bin div.it{{display:flex;gap:10px;justify-content:space-between;align-items:center;padding:6px 0;border-top:1px solid var(--line)}}

</style>
<main dir="rtl" lang="ar">
<h1>مكتبة ردود جاهزة للرسائل - Mega Furniture</h1>
<p class="sub">اضغط "نسخ" جنب أي رد وهيتنسخ بالعربي صح، جاهز للصق.</p>
<input id="q" type="search" placeholder="دوّر على رد..." aria-label="بحث في الردود">
<div id="top"><button type="button" class="addbtn" id="tb" data-s="all">＋ إضافة رد</button><button type="button" id="bx">تصدير التعديلات</button><button type="button" id="bi">استيراد التعديلات</button><div id="xbox" class="edbox" hidden></div></div>
<p id="stat"></p>

{body}
<details id="bin" hidden><summary>الجمل المحذوفة (<span id="bn">0</span>)</summary><div id="bl"></div></details>
</main>
<script>
(function(){{
var KEY='mf_state_v2',st={{d:{{}},e:{{}},a:{{}},o:{{}}}},ref=null,busy=Promise.resolve(),orig={{}},ST=document.getElementById('stat'),Q=document.getElementById('q');
function all(){{return [].slice.call(document.querySelectorAll('li[data-k]'))}}
var proto=document.querySelector('li[data-k]').cloneNode(true);
all().forEach(function(li){{orig[li.dataset.k]={{h:li.querySelector('.r').innerHTML,t:li.dataset.t,l:li.querySelector('.cp').textContent}}}});
function norm(s){{s=s&&typeof s==='object'?s:{{}};return {{d:s.d||{{}},e:s.e||{{}},a:s.a||{{}},o:s.o||{{}}}}}}
try{{st=norm(JSON.parse(localStorage.getItem(KEY)||localStorage.getItem('mf_state_v1')))}}catch(x){{}}
function local(){{try{{localStorage.setItem(KEY,JSON.stringify(st))}}catch(x){{}}}}
function save(){{local();
 if(!ref){{ST.textContent='التعديلات محفوظة على الجهاز ده بس';return}}
 var snap=JSON.parse(JSON.stringify(st));
 busy=busy.then(function(){{return ref.set(snap)}}).then(function(){{ST.textContent='✓ التعديلات محفوظة على حسابك'}},function(){{ST.textContent='التعديلات محفوظة على الجهاز ده بس'}})}}
function fallback(t){{var s=document.createElement('textarea');s.value=t;s.style.position='fixed';s.style.opacity='0';document.body.appendChild(s);s.select();var ok=false;try{{ok=document.execCommand('copy')}}catch(e){{}}document.body.removeChild(s);return ok}}
function filter(){{var v=Q.value.trim();
 document.querySelectorAll('section').forEach(function(s){{var any=false;
  s.querySelectorAll('li').forEach(function(li){{var m=!v||li.querySelector('.r').textContent.indexOf(v)>-1;li.hidden=!m;if(m&&!li.classList.contains('del'))any=true}});
  s.hidden=!any}})}}
function panel(){{var bl=document.getElementById('bl'),n=0;bl.textContent='';
 all().forEach(function(li){{var k=li.dataset.k;if(!st.d[k])return;n++;
  var d=document.createElement('div');d.className='it';var sp=document.createElement('span');var t=li.dataset.t;sp.textContent=t.length>90?t.slice(0,90)+'…':t;
  var b=document.createElement('button');b.type='button';b.className='restore';b.dataset.k=k;b.textContent='استرجاع';d.appendChild(sp);d.appendChild(b);bl.appendChild(d)}});
 document.getElementById('bn').textContent=n;document.getElementById('bin').hidden=!n}}
function ulOf(id){{var s=document.getElementById('all');return s&&s.querySelector('ul')}}
function render(){{
 Object.keys(st.a).forEach(function(k){{
  if(document.querySelector('li[data-k="'+k+'"]'))return;
  var ul=ulOf(st.a[k].s);if(!ul)return;
  var li=proto.cloneNode(true);li.dataset.k=k;li.classList.remove('del','editing');ul.appendChild(li);
  orig[k]={{h:'',t:st.a[k].t,l:'نسخ'}}}});
 all().forEach(function(li){{var k=li.dataset.k,r=li.querySelector('.r'),o=orig[k];
  if(st.a[k]){{var t=st.a[k].t;r.textContent=t;li.dataset.t=t;o.t=t}}
  else if(st.e[k]!=null){{r.textContent=st.e[k];li.dataset.t=st.e[k]}}else{{r.innerHTML=o.h;li.dataset.t=o.t}}
  li.classList.toggle('del',!!st.d[k])}});
 Object.keys(st.o).forEach(function(s){{var ul=ulOf(s);if(!ul||s!=='all')return;
  var rest=[].slice.call(ul.children).filter(function(x){{return st.o[s].indexOf(x.dataset.k)<0}});st.o[s].forEach(function(k){{var li=ul.querySelector('li[data-k="'+k+'"]');if(li)ul.appendChild(li)}});rest.forEach(function(x){{ul.appendChild(x)}})}});
 filter();panel()}}
function openEd(li){{var k=li.dataset.k;li.classList.add('editing');
 var box=document.createElement('div');box.className='edbox';
 var ta=document.createElement('textarea');ta.dir='rtl';ta.value=li.dataset.t;ta.rows=Math.min(12,li.dataset.t.split('\\n').length+2);
 var bar=document.createElement('div');bar.className='acts';
 function mk(c,t){{var b=document.createElement('button');b.type='button';b.textContent=t;b.dataset.a=c;bar.appendChild(b);return b}}
 function close(){{li.classList.remove('editing');box.remove()}}
 mk('s','حفظ').onclick=function(){{var v=ta.value.replace(/\\s+$/,'');if(!v.trim())return;
  if(st.a[k]){{st.a[k].t=v}}else if(v===orig[k].t)delete st.e[k];else st.e[k]=v;close();save();render()}};
 mk('c','إلغاء').onclick=close;
 if(st.e[k]!=null)mk('o','رجوع للأصل').onclick=function(){{delete st.e[k];close();save();render()}};
 box.appendChild(ta);box.appendChild(bar);li.appendChild(box);ta.focus()}}
function openAdd(btn){{var sec=btn.dataset.s;btn.hidden=true;
 var box=document.createElement('div');box.className='edbox';
 var ta=document.createElement('textarea');ta.dir='rtl';ta.placeholder='اكتب الرد الجديد هنا...';
 var bar=document.createElement('div');bar.className='acts';
 function mk(t){{var b=document.createElement('button');b.type='button';b.textContent=t;bar.appendChild(b);return b}}
 function close(){{box.remove();btn.hidden=false}}
 mk('إضافة').onclick=function(){{var v=ta.value.replace(/\\s+$/,'');if(!v.trim())return;
  var k='a'+Date.now().toString(36);st.a[k]={{s:sec,t:v}};close();render();var u=ulOf();st.o.all=[k].concat([].slice.call(u.children).map(function(x){{return x.dataset.k}}).filter(function(x){{return x!==k}}));save();render();var n=document.querySelector('li[data-k="'+k+'"]');if(n)n.scrollIntoView({{block:'center'}})}};
 mk('إلغاء').onclick=close;
 box.appendChild(ta);box.appendChild(bar);btn.parentNode.insertBefore(box,btn);ta.focus()}}
function move(li,dir){{var ul=li.parentNode,sib=li;
 do{{sib=dir<0?sib.previousElementSibling:sib.nextElementSibling}}while(sib&&(sib.tagName!=='LI'||sib.classList.contains('del')));
 if(!sib)return;
 if(dir<0)ul.insertBefore(li,sib);else ul.insertBefore(sib,li);
 st.o[ul.parentNode.id]=[].slice.call(ul.children).map(function(x){{return x.dataset.k}});
 save();render();li.scrollIntoView({{block:'nearest'}})}}
document.addEventListener('click',function(ev){{
 var b=ev.target.closest('button');if(!b)return;
 if(b.classList.contains('restore')){{delete st.d[b.dataset.k];save();render();return}}
 if(b.classList.contains('addbtn')){{openAdd(b);return}}
 var li=b.closest('li[data-k]');if(!li)return;var k=li.dataset.k;
 if(b.classList.contains('rm')){{st.d[k]=1;save();render();return}}
 if(b.classList.contains('mv')){{move(li,+b.dataset.d);return}}
 if(b.classList.contains('ed')){{if(!li.classList.contains('editing'))openEd(li);return}}
 if(b.classList.contains('cp')){{var t=li.dataset.t,l=orig[k].l;
  function mark(ok){{b.textContent=ok?'تم النسخ':'اتحدد النص، انسخه يدوي';b.classList.toggle('done',ok);setTimeout(function(){{b.textContent=l;b.classList.remove('done')}},1400)}}
  if(navigator.clipboard&&navigator.clipboard.writeText){{navigator.clipboard.writeText(t).then(function(){{mark(true)}},function(){{mark(fallback(t))}})}}else mark(fallback(t))}}
}});
function xopen(imp){{var x=document.getElementById('xbox');x.hidden=false;x.textContent='';
 var ta=document.createElement('textarea');ta.dir='ltr';ta.readOnly=!imp;
 var p=document.createElement('p');p.style.margin='0';p.textContent=imp?'الصق هنا الكود اللي اتصدّر من الجهاز التاني، وبعدين دوس "استيراد". ملحوظة: ده بيستبدل تعديلات الجهاز ده.':'انسخ الكود ده وابعته لنفسك، وبعدين الصقه في "استيراد التعديلات" على الجهاز التاني.';
 var bar=document.createElement('div');bar.className='acts';
 function mk(t){{var b=document.createElement('button');b.type='button';b.textContent=t;bar.appendChild(b);return b}}
 function close(){{x.hidden=true;x.textContent=''}}
 if(imp){{ta.placeholder='الصق الكود هنا';mk('استيراد').onclick=function(){{try{{var o=JSON.parse(ta.value.trim());if(!o||typeof o!=='object')throw 0;st=norm(o);save();render();close();ST.textContent='✓ تم الاستيراد'}}catch(e){{p.textContent='الكود مش صحيح، اتأكد إنك نسخته كامل.'}}}}}}
 else{{ta.value=JSON.stringify(st);mk('نسخ الكود').onclick=function(e){{var t=ta.value,b=e.target;ta.select();var ok=fallback(t);if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){{b.textContent='تم النسخ'}},function(){{b.textContent=ok?'تم النسخ':'انسخه يدوي'}});else b.textContent=ok?'تم النسخ':'انسخه يدوي'}}}}
 mk('إغلاق').onclick=close;x.appendChild(p);x.appendChild(ta);x.appendChild(bar);ta.focus();if(!imp)ta.select()}}
document.getElementById('bx').onclick=function(){{xopen(false)}};document.getElementById('bi').onclick=function(){{xopen(true)}};
Q.addEventListener('input',filter);
render();
(async function(){{try{{
 var d=await claude.use('db'),u=await claude.use('user');if(!d||!u)return;
 var id=await u.id();if(!id)return;
 var r=d.doc('data/users/'+id+'/overrides');
 var snap=await Promise.race([r.get(),new Promise(function(_,j){{setTimeout(j,10000)}})]);
 ref=r;
 if(snap.exists){{var rm=norm(snap.data());['d','e','a','o'].forEach(function(f){{st[f]=Object.assign({{}},rm[f],st[f])}});local();render();ST.textContent='✓ التعديلات محفوظة على حسابك'}}
 else if(Object.keys(st.d).length+Object.keys(st.e).length+Object.keys(st.a).length+Object.keys(st.o).length)save();
}}catch(x){{ref=null}}}})();
}})();

</script>'''
page='<!DOCTYPE html><html lang="ar"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0}img{max-width:100%}</style>'+page+"</html>"
open("copy_page.html","w",encoding="utf-8").write(page)
txt="\n\n".join(t for k,inner,t,lab in final)
open("Mega_Furniture_Replies.txt","w",encoding="utf-8").write(txt+"\n")
