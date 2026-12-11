import importlib.util, html, pathlib
def load(n):
    sp=importlib.util.spec_from_file_location(n,n+".py"); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
b=load("build"); c=load("build_copy")
e=html.escape
body="".join('<div class="item">'+"<br>".join(e(x) for x in t.split("\n"))+'</div>' for k,inner,t,lab in c.final)
doc=b.doc.split("</header>")[0]+"</header>"+body+"</body></html>"
pathlib.Path("scripts_final.html").write_text(doc,encoding="utf-8")
