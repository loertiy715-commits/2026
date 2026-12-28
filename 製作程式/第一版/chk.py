import pymupdf,json,re
from docx import Document
from docx.oxml.ns import qn
D=pymupdf.open("out.pdf");m=json.load(open("pages.json"));bad=ok=0
for i,p in enumerate(D):
    for l in p.get_links():
        t=p.get_textbox(l["from"]).strip()
        if re.fullmatch(r"\d+",t):
            if int(t)==l["page"]+1: ok+=1
            else: bad+=1;print("BAD",i+1,t,l["page"]+1)
print("pdf links",ok,bad)
# disclosure heading really on page; docx cached values equal
import sys
miss=[]
for k,v in m.items():
    if k[0]=="g":
        c=k[1:].replace("x","-")
        if not re.search(re.escape(c)+r"(?!\d)",D[v-1].get_text()): miss.append((c,v))
print("codes",sum(k[0]=="g" for k in m),"not on page",miss)
x=Document("out.docx").element.body; b2=0;n=0
for h in x.iter(qn("w:hyperlink")):
    if h.findall(".//"+qn("w:instrText")):
        n+=1; v="".join(t.text or "" for t in h.iter(qn("w:t")))
        if v!=str(m.get(h.get(qn("w:anchor")))): b2+=1
print("docx pagerefs",n,"bad",b2)
for i,p in enumerate(D):
    if len(p.get_text())<450: print("short",i+1,len(p.get_text()))
ix="".join(D[i].get_text() for i in range(37,42)); print(re.findall(r"\n(\d+-\d+)[^\n]*\n[^\n]+\n(\d+–\d+)",ix), re.findall("403-9.{0,30}",ix,re.S)[:1])
