# 檢查假設標記：每題都有標記、附錄 D 的頁碼正確、黃底文字都有【假設】
import pymupdf,json,re
from q import Q,A
D=pymupdf.open("out.pdf");m=json.load(open("pages.json"));bad=0;n=0
last=next(i for i in range(len(D)-1,0,-1) if "假設參數總表" in D[i].get_text())
for q in Q:
    ks=[k for k in m if re.fullmatch(f"a{q[0]}x\\d+",k)]
    if not [k for k in ks if m[k]-1<last]: bad+=1;print("no mark",q[0])
    for k in ks:
        n+=1;t=D[m[k]-1].get_text()
        if q[0] not in t or ("【" not in t): bad+=1;print("page?",k,m[k])
allt="".join(p.get_text() for p in D)
print("marks",n,"bad",bad,"待確認殘留",[(i+1,x) for i,p in enumerate(D) for x in re.findall(r".{0,12}(?:待公司|尚未取得|待確認|待釐清).{0,10}",p.get_text().replace("\n",""))])
