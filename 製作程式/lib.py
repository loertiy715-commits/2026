import re,json,os
from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL, WD_LINE_SPACING as LS
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement as OE
PG=json.load(open("pages.json")) if os.path.exists("pages.json") else {}
F="Microsoft JhengHei"; NAVY="1F3A5F"; GREY="6B6B6B"; LINK="1757AC"
d=Document(); s=d.sections[0]
s.page_width,s.page_height=Cm(21),Cm(29.7); s.left_margin=s.right_margin=Cm(2); s.top_margin=Cm(2.2); s.bottom_margin=Cm(2)
s.header_distance=Cm(1);s.footer_distance=Cm(0.9)
def fnt(st,sz,b=False,c=None):
    st.font.name=F; st.font.size=Pt(sz); st.font.bold=b
    rf=st.element.get_or_add_rPr().get_or_add_rFonts()
    for a in("w:ascii","w:hAnsi","w:eastAsia","w:cs"): rf.set(qn(a),F)
    for a in("w:asciiTheme","w:hAnsiTheme","w:eastAsiaTheme","w:cstheme"):
        if rf.get(qn(a)): del rf.attrib[qn(a)]
    if c: st.font.color.rgb=RGBColor.from_string(c)
def pf(p,b,a,ln=None,kn=None):
    f=p.paragraph_format; f.space_before=Pt(b); f.space_after=Pt(a)
    if ln: f.line_spacing_rule=LS.EXACTLY; f.line_spacing=Pt(ln)
    if kn is not None: f.keep_with_next=kn
S=d.styles
fnt(S["Normal"],11); pf(S["Normal"],0,6,18)
for i,(sz,b,a,ln) in enumerate([(20,0,12,28),(14,14,6,21),(12,8,3,18)],1):
    st=S[f"Heading {i}"]; fnt(st,sz,True,NAVY); pf(st,b,a,ln,True)
S["Heading 1"].paragraph_format.page_break_before=True
S["Heading 1"].font.color.rgb=RGBColor(255,255,255)
_sh=OE("w:shd");_sh.set(qn("w:val"),"clear");_sh.set(qn("w:color"),"auto");_sh.set(qn("w:fill"),NAVY)
_pp=S["Heading 1"].element.get_or_add_pPr(); _pp.find(qn("w:spacing")).addprevious(_sh)
_bd=OE("w:pBdr")
for _k in("top","left","bottom","right"):
    _e=OE("w:"+_k);_e.set(qn("w:val"),"single");_e.set(qn("w:sz"),"48");_e.set(qn("w:space"),"0");_e.set(qn("w:color"),NAVY);_bd.append(_e)
_sh.addprevious(_bd)
fnt(S["List Bullet"],11); pf(S["List Bullet"],0,3,18)
d.core_properties.title="星禾電子股份有限公司 2026 年永續報告書（模擬）"; d.core_properties.author="課堂練習"; d.core_properties.comments=""
z=d.settings.element.find(qn("w:zoom"))
if z is not None: z.set(qn("w:percent"),"100")
_id=[100]; BM=set()
def bm(p,name):
    assert name not in BM,name
    BM.add(name); _id[0]+=1
    a=OE("w:bookmarkStart");a.set(qn("w:id"),str(_id[0]));a.set(qn("w:name"),name)
    e=OE("w:bookmarkEnd");e.set(qn("w:id"),str(_id[0]))
    pp=p._p.pPr
    if pp is not None: pp.addnext(a)
    else: p._p.insert(0,a)
    a.addnext(e)
def run(p,t,sz=None,b=None,c=None):
    r=p.add_run(t)
    if sz:r.font.size=Pt(sz)
    if b is not None:r.bold=b
    if c:r.font.color.rgb=RGBColor.from_string(c)
    return r
def link(p,name,text=None,sz=None,page=False,c=LINK):
    h=OE("w:hyperlink");h.set(qn("w:anchor"),name);h.set(qn("w:history"),"1"); LINKS.add(name)
    n=len(p.runs); rs=[]
    if page:
        for k in("begin","i","separate","t","end"):
            r=run(p,"",sz,c=c)
            if k=="t": r.text=str(PG.get(name,"0"))
            elif k=="i":
                i=OE("w:instrText");i.set(qn("xml:space"),"preserve");i.text=f" PAGEREF {name} \\h ";r._r.append(i)
            else:
                f=OE("w:fldChar");f.set(qn("w:fldCharType"),k);r._r.append(f)
            rs.append(r)
    else: rs=[run(p,text,sz,c=c)]
    p._p.append(h)
    for r in rs:h.append(r._r)
LINKS=set()
SRC={};SEC=[""]
def _va():
    v=OE("w:vertAlign");v.set(qn("w:val"),"superscript");return v
MARKS={};YEL="FFE66D";PNK="F9C6C9"
def rshade(r,col):
    q=OE("w:shd");q.set(qn("w:val"),"clear");q.set(qn("w:color"),"auto");q.set(qn("w:fill"),col);r._r.get_or_add_rPr().append(q)
def mark(p,q,t,sz=None,ref=True):
    """假設值：黃底＋【假設】＋Q 編號；Q22 為待核對，粉紅底"""
    todo=q=="Q22";col=PNK if todo else YEL
    k=MARKS.setdefault(q,[]);nm=f"a{q}x{len(k)+1}";k.append(nm);BM.add(nm);_id[0]+=1
    a=OE("w:bookmarkStart");a.set(qn("w:id"),str(_id[0]));a.set(qn("w:name"),nm);p._p.append(a)
    r=run(p,"【待核對】" if todo else "【假設】",sz,True,"B3261E");rshade(r,col)
    e=OE("w:bookmarkEnd");e.set(qn("w:id"),str(_id[0]));p._p.append(e)
    r=run(p,t,sz);rshade(r,col)
    if ref: rich(p,f"[[{q}]]",sz)
def rich(p,t,sz=None,b=None):
    for x in re.split(r"(\{\{Q\d\d\|.+?\}\}|\*\*.+?\*\*|\[\[Q\d\d\]\]|\{D[^}]+\})",t):
        if not x: continue
        if x[:2]=="{{": mark(p,x[2:5],x[6:-2],sz)
        elif x[:2]=="**": run(p,x[2:-2],sz,True)
        elif x[:2]=="[[":
            link(p,x[2:-2],x[2:-2],11,c=LINK)
            p._p.findall(qn("w:hyperlink"))[-1].find(qn("w:r")).get_or_add_rPr().append(_va())
        elif x[:2]=="{D": SRC.setdefault(SEC[0],[]).extend(re.split("、",x[1:-1]))
        else: run(p,x,sz,b)
    return p
def P(t,**k):
    p=rich(d.add_paragraph(),t); 
    if k.get("kn"): p.paragraph_format.keep_with_next=True
    return p
def Bl(*ts):
    for t in ts: rich(d.add_paragraph(style="List Bullet"),t)
TOC=[];_n=[0];CUR=[None];ENDS={}
def endsec():
    if CUR[0] and d.paragraphs:
        p=d.paragraphs[-1]; nm=f"end{_n[0]}"; bm(p,nm)
        a=[x for x in p._p.findall(qn("w:bookmarkStart")) if x.get(qn("w:name"))==nm][0]; e=a.getnext(); p._p.append(e); k=[x for x in p._p if x.tag in(qn("w:r"),qn("w:hyperlink"))]
        if k: k[-1].addprevious(a)
        for c in CUR[0]: ENDS["g"+c.replace("-","x")]=nm
    CUR[0]=None
def H(l,t,*codes):
    if l<3: endsec()
    p=d.add_heading("",l); run(p,t)
    if codes: run(p,"　GRI "+"、".join(codes),8.5,False,GREY)
    if l<3: SEC[0]=t
    if l<3: _n[0]+=1; nm=f"toc{_n[0]}"; bm(p,nm); TOC.append((l,t,nm))
    for c in codes: bm(p,"g"+c.replace("-","x"))
    if l<3: CUR[0]=codes or None
    return p
def shade(c,col):
    q=OE("w:shd");q.set(qn("w:val"),"clear");q.set(qn("w:color"),"auto");q.set(qn("w:fill"),col);c._tc.get_or_add_tcPr().append(q)
def T(hd,rows,w,sz=9.5,right=(),cap=None,bold_last=False,split=False,bmk=None,flow=False):
    if cap:
        p=d.add_paragraph();run(p,cap,10,True,NAVY)
        if bmk: bm(p,bmk)
        pf(p,6,3,15,True)
    t=d.add_table(rows=0,cols=len(w)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    tp=t._tbl.tblPr
    b=OE("w:tblBorders")
    for k,z,col in(("top",8,NAVY),("bottom",8,NAVY),("insideH",4,"D0D5DB")):
        e=OE("w:"+k);e.set(qn("w:val"),"single");e.set(qn("w:sz"),str(z));e.set(qn("w:space"),"0");e.set(qn("w:color"),col);b.append(e)
    lay=tp.find(qn('w:tblLayout')); lay.addprevious(b)
    m=OE("w:tblCellMar")
    for k,v in(("top",40),("left",70),("bottom",40),("right",70)):
        e=OE("w:"+k);e.set(qn("w:w"),str(v));e.set(qn("w:type"),"dxa");m.append(e)
    lay.addnext(m)
    for gi,g in enumerate(t._tbl.tblGrid.findall(qn("w:gridCol"))): g.set(qn("w:w"),str(int(w[gi]*567)))
    al=([hd] if hd else [])+rows
    for ri,r in enumerate(al):
        ro=t.add_row(); tr=ro._tr.get_or_add_trPr(); head=hd and ri==0
        assert len(r)==len(w),r
        if not split or head: tr.append(OE("w:cantSplit"))
        if head: tr.append(OE("w:tblHeader"))
        for ci,x in enumerate(r):
            c=ro.cells[ci]; c.width=Cm(w[ci])
            if head: shade(c,"E6ECF3")
            parts=x if isinstance(x,list) else [x]
            for pi,y in enumerate(parts):
                p=c.paragraphs[0] if pi==0 else c.add_paragraph(); pf(p,0,0,14)
                if callable(y): y(p)
                else: rich(p,str(y),sz,True if head or (bold_last and ri==len(al)-1) else None)
                if ci in right: p.alignment=AL.RIGHT
                if head or (len(al)<=9 and ri<len(al)-1 and not flow): p.paragraph_format.keep_with_next=True
    p=d.add_paragraph(); pf(p,0,0,8)
    return t
def Fig(f,cap,alt,note=None,w=16.2):
    p=d.add_paragraph();run(p,cap,10,True,NAVY);pf(p,6,2,15,True)
    p=d.add_paragraph();p.paragraph_format.line_spacing_rule=LS.SINGLE;p.paragraph_format.space_after=Pt(2);p.alignment=AL.CENTER
    p.add_run().add_picture(f,width=Cm(w)); d.inline_shapes[-1]._inline.docPr.set("descr",alt)
    if note:
        p.paragraph_format.keep_with_next=True
        p=d.add_paragraph();rich(p,note,9);pf(p,0,8,13)
def M(tp,items):
    for code,lead,t in items:
        p=d.add_paragraph(); bm(p,f"m{tp}x{code[0]}") if f"m{tp}x{code[0]}" not in BM else None
        run(p,f"3-3-{code}　{lead}：",11,True,NAVY); rich(p,t)
def fld(p,ins):
    for k in("begin","i","separate","t","end"):
        r=run(p,"",9,c=GREY)
        if k=="t": r.text="1"
        elif k=="i": i=OE("w:instrText");i.set(qn("xml:space"),"preserve");i.text=ins;r._r.append(i)
        else: f=OE("w:fldChar");f.set(qn("w:fldCharType"),k);r._r.append(f)
hp=s.header.paragraphs[0];run(hp,"星禾電子 2026 年永續報告書｜模擬企業・模擬報告・非真實公開聲明",9,c=GREY)
fp=s.footer.paragraphs[0];fp.alignment=AL.CENTER;run(fp,"模擬企業・模擬報告・非真實公開聲明　｜　",8,c=GREY);rshade(run(fp,"【假設】",8,True,"B3261E"),"FFE66D");run(fp," 黃底為編製者假設，非公司資料　　",8,c=GREY);fld(fp," PAGE ")

def Tiles(items):
    n=len(items);w=17/n
    t=d.add_table(rows=1,cols=n);t.autofit=False;t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for g_ in t._tbl.tblGrid.findall(qn("w:gridCol")): g_.set(qn("w:w"),str(int(w*567)))
    lay=t._tbl.tblPr.find(qn("w:tblLayout"));b=OE("w:tblBorders")
    e=OE("w:insideV")
    for k,v in(("val","single"),("sz","36"),("space","0"),("color","FFFFFF")): e.set(qn("w:"+k),v)
    b.append(e);lay.addprevious(b)
    for i,(big,lab) in enumerate(items):
        c=t.rows[0].cells[i];c.width=Cm(w);shade(c,"EAF2FB")
        p=c.paragraphs[0];run(p,big,18,True,"1757AC");pf(p,8,0,26);p.alignment=AL.CENTER
        p=c.add_paragraph();run(p,lab,9,c="333333");pf(p,0,8,13);p.alignment=AL.CENTER
    p=d.add_paragraph();pf(p,0,2,8)
def Lead(t):
    p=d.add_paragraph();run(p,t,12,c="1757AC");pf(p,4,8,20);return p
def MG(tp,rows,cap):
    """管理方針表; rows: (letters, label, [texts])"""
    def lab(l,letters):
        def f(p):
            for x in letters: bm(p,f"m{tp}x{x}")
            run(p,l,9.5,True,NAVY); 
        return f
    T(["項目","說明"],[[[lab(l,ls),(lambda p,ls=ls: run(p,"3-3-"+"、".join(ls),8,c=GREY))],tx] for ls,l,tx in rows],[3,14],cap=cap,split=True,flow=tp=="P")

def anchor(p):
    """turn the inline picture into one fixed at the page's top-left corner, behind text"""
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls
    il=p._p.find(".//"+qn("wp:inline"));e=il.find(qn("wp:extent"))
    a=parse_xml('<wp:anchor %s distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="0" behindDoc="1" locked="0" layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionH><wp:positionV relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionV><wp:extent cx="%s" cy="%s"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/></wp:anchor>'%(nsdecls("wp","a","pic","r"),e.get("cx"),e.get("cy")))
    for t in("wp:docPr","wp:cNvGraphicFramePr","a:graphic"):
        x=il.find(qn(t))
        if x is not None: a.append(x)
    il.getparent().replace(il,a)

# ---- 第三版新增 ----
from docx.oxml import OxmlElement
GREEN="1B7F5C"; RED="B3261E"
NAVS=[("亮點","navH"),("關於","nav1"),("永續經營","nav2"),("重大主題","nav3"),("治理與供應鏈","nav4"),("人才與職場","nav5"),("環境","nav6"),("改善","nav7"),("附錄","navA")]
def navhdr(sec,cur):
    sec.header.is_linked_to_previous=False
    p=sec.header.paragraphs[0]
    for r in list(p._p)[:]:
        if r.tag!=qn("w:pPr"): p._p.remove(r)
    for i,(t,b) in enumerate(NAVS):
        if i: run(p,"　",8.5,c=GREY)
        link(p,b,t,8.5,c=NAVY if b==cur else "8A8A8A")
        if b==cur:
            r=p._p.findall(qn("w:hyperlink"))[-1].find(qn("w:r")); rp=r.get_or_add_rPr()
            from docx.text.run import Run
            x=Run(r,p); x.bold=True; x.underline=True
def Chapter(t,cur,mark=True):
    """新的一節：換頁、導覽列標示目前章節，再放一級標題"""
    d.add_section(); lastp=d.element.body.findall(qn("w:p"))[-1]
    sp=lastp.pPr.find(qn("w:sectPr")); prev=lastp.getprevious()
    assert prev.tag==qn("w:p"),prev.tag
    d.element.body.remove(lastp); prev.get_or_add_pPr(); prev.set_sectPr(sp)
    n=d.sections[-1]; n.different_first_page_header_footer=False
    navhdr(n,cur); p=H(1,t); p.paragraph_format.page_break_before=False
    if mark: bm(p,cur)
    return p
def Cols(cols):
    """三欄亮點：[(標題,色,底色,[(數字,說明)])]"""
    n=len(cols); w=17/n; t=d.add_table(rows=2,cols=n); t.autofit=False; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for g_ in t._tbl.tblGrid.findall(qn("w:gridCol")): g_.set(qn("w:w"),str(int(w*567)))
    lay=t._tbl.tblPr.find(qn("w:tblLayout"));b=OE("w:tblBorders");e=OE("w:insideV")
    for k,v in(("val","single"),("sz","48"),("space","0"),("color","FFFFFF")): e.set(qn("w:"+k),v)
    b.append(e);lay.addprevious(b)
    for i,(ti,col,bg,items) in enumerate(cols):
        c=t.rows[0].cells[i];c.width=Cm(w);shade(c,col);p=c.paragraphs[0];run(p,ti,12,True,"FFFFFF");pf(p,5,5,18,True);p.alignment=AL.CENTER
        c=t.rows[1].cells[i];c.width=Cm(w);shade(c,bg)
        for j,(big,lab) in enumerate(items):
            p=c.paragraphs[0] if j==0 else c.add_paragraph()
            run(p,big,17,True,col);pf(p,7,0,23,True);p.alignment=AL.CENTER
            p=c.add_paragraph();run(p,lab,9,c="333333");pf(p,0,3 if j<len(items)-1 else 8,13,j<len(items)-1);p.alignment=AL.CENTER
    p=d.add_paragraph();pf(p,0,2,8)
def Flow(items,cap=None,bg="EAF2FB",col="1757AC"):
    """步驟流程：[(標題,說明)]，以箭頭相連"""
    if cap: p=d.add_paragraph();run(p,cap,10,True,NAVY);pf(p,6,3,15,True)
    n=len(items);a=.55;w=(17-a*(n-1))/n;ws=[w if i%2==0 else a for i in range(2*n-1)]
    t=d.add_table(rows=1,cols=2*n-1);t.autofit=False;t.alignment=WD_TABLE_ALIGNMENT.CENTER
    m=OE("w:tblCellMar")
    for k in("left","right"):
        e=OE("w:"+k);e.set(qn("w:w"),"40");e.set(qn("w:type"),"dxa");m.append(e)
    t._tbl.tblPr.find(qn("w:tblLayout")).addnext(m)
    for g_,x in zip(t._tbl.tblGrid.findall(qn("w:gridCol")),ws): g_.set(qn("w:w"),str(int(x*567)))
    t.rows[0]._tr.get_or_add_trPr().append(OE("w:cantSplit"))
    for i,x in enumerate(ws):
        c=t.rows[0].cells[i];c.width=Cm(x);p=c.paragraphs[0];p.alignment=AL.CENTER
        if i%2: c.vertical_alignment=1;run(p,"▶",9,c=col);pf(p,0,0,14);continue
        shade(c,bg);c.vertical_alignment=1;ti,sub=items[i//2]
        run(p,ti,11,True,col);pf(p,6,1,16)
        p=c.add_paragraph();run(p,sub,8.5,c="333333");pf(p,0,6,12.5);p.alignment=AL.CENTER
    p=d.add_paragraph();pf(p,0,2,8)
def Case(title,rows):
    """案例專欄"""
    t=d.add_table(rows=0,cols=2);t.autofit=False;t.alignment=WD_TABLE_ALIGNMENT.CENTER
    ws=[2.7,14.3]
    for g_,x in zip(t._tbl.tblGrid.findall(qn("w:gridCol")),ws): g_.set(qn("w:w"),str(int(x*567)))
    b=OE("w:tblBorders")
    for k in("top","left","bottom","right"):
        e=OE("w:"+k);e.set(qn("w:val"),"single");e.set(qn("w:sz"),"8");e.set(qn("w:space"),"0");e.set(qn("w:color"),"C9762B");b.append(e)
    lay=t._tbl.tblPr.find(qn("w:tblLayout"));lay.addprevious(b)
    r=t.add_row();r._tr.get_or_add_trPr().append(OE("w:cantSplit"));c=r.cells[0].merge(r.cells[1]);shade(c,"C9762B")
    p=c.paragraphs[0];run(p,"案例｜"+title,11,True,"FFFFFF");pf(p,4,4,17,True)
    for i,(l,x) in enumerate(rows):
        r=t.add_row();r._tr.get_or_add_trPr().append(OE("w:cantSplit"))
        for j,y in enumerate((l,x)):
            c=r.cells[j];c.width=Cm(ws[j]);shade(c,"FDF5EE");p=c.paragraphs[0]
            if j==0: run(p,y,9.5,True,"8A4B14")
            else: rich(p,y,9.5)
            pf(p,3,3,14.5,i<len(rows)-1)
    p=d.add_paragraph();pf(p,0,2,8)
def ok(p): run(p,"✓ 達成",9,True,GREEN)
def no(p): run(p,"✕ 未達成",9,True,RED)
def to(b,t): return lambda p: link(p,b,t,9)

def TA_(q,hd,rows,w,cap,cols=range(9),skip=(),ref=True,**k):
    """含假設值的表：表名加標記，假設的儲存格黃底；skip 為公司原有資料"""
    p=d.add_paragraph();mark(p,q,cap,10) if ref else [rshade(run(p,"【假設】",10,True,"B3261E"),YEL),rshade(run(p,cap,10),YEL)];pf(p,6,3,15,True)
    if k.get("bmk"): bm(p,k.pop("bmk"))
    t=T(hd,rows,w,**k)
    for i,ro in enumerate(t.rows[1:]):
        for j,c in enumerate(ro.cells):
            if j in cols and (i,j) not in skip: shade(c,"FFF6C4")
    return t
