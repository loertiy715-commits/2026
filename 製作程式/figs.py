from fontTools.ttLib import TTCollection
import os
for w in("Regular","Bold"):
    if not os.path.exists(f"tc{w}.otf"):
        for f in TTCollection(f"/usr/share/fonts/opentype/noto/NotoSansCJK-{w}.ttc").fonts:
            if f["name"].getDebugName(1).startswith("Noto Sans CJK TC"): f.save(f"tc{w}.otf")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.font_manager as fm
for w in("Regular","Bold"): fm.fontManager.addfont(f"tc{w}.otf")
plt.rcParams.update({"font.family":"Noto Sans CJK TC","font.size":10,"axes.spines.top":False,"axes.spines.right":False,"axes.spines.left":False,
 "axes.edgecolor":"#bbbbbb","axes.axisbelow":True,"xtick.color":"#444","ytick.color":"#666","xtick.major.size":0,"ytick.major.size":0,"axes.unicode_minus":False})
B,O,A,Y="#257de0","#f47230","#00b894","#f2a600"; T="#191919"; G="#e4e4e4"
def save(f,n): f.tight_layout(); f.savefig(n,dpi=200); plt.close(f)
# 1 bridge
f,a=plt.subplots(figsize=(6.7,3.0))
lab=["2025 年\n實際","增產影響","氣候與\n工時影響","措施節能","2026 年\n實際"]
bot=[0,1000,1080,960,0];h=[1000,80,10,130,960];c=[B,O,O,A,B];tx=["1,000,000","+80,000","+10,000","−130,000","960,000"]
a.bar(lab,h,bottom=bot,color=c,width=.45)
for i in range(5): a.text(i,bot[i]+h[i]+14,tx[i],ha="center",color=T)
a.axhline(950,color="#666",ls=(0,(6,4)),lw=1.5); a.text(4.95,905,"2026 年上限\n950,000",ha="left",va="center",color="#444",fontsize=9)
a.set_xlim(-.5,4.9);a.set_ylim(0,1250);a.set_yticks([0,250,500,750,1000]);a.set_yticklabels(["0","250,000","500,000","750,000","1,000,000"]);a.grid(axis="y",color=G,lw=.8);a.set_ylabel("kWh",color="#666")
save(f,"f1.png")
# 2 path
f,a=plt.subplots(figsize=(6.7,3.0))
tx=[2025,2027,2030,2035,2050];ty=[511.699,460.529,358.189,255.850,25.585]
a.plot(tx,ty,color=O,lw=2,marker="o",ms=7,mec="white",mew=1.5,label="核定目標路徑")
a.plot([2024,2025,2026],[533.495,511.699,489.353],color=B,lw=2,marker="o",ms=7,mec="white",mew=1.5,label="實際排放")
for x,y,s in((2027,460.5,"2027：460.5"),(2030,358.2,"2030：358.2"),(2035,255.8,"2035：255.8")): a.text(x+.6,y+8,s,color=T,fontsize=9)
a.text(2050.4,75,"2050：25.6",ha="right",color=T,fontsize=9)
a.text(2026.5,505,"2026 實際：489.4",color=T,fontsize=9)
a.set_ylim(0,600);a.set_xlim(2023,2051);a.set_xticks([2024,2027,2030,2035,2040,2045,2050]);a.grid(axis="y",color=G,lw=.8);a.set_ylabel(r"tCO$_2$e",color="#666");a.legend(frameon=False,loc="upper right")
save(f,"f2.png")
# 3 scope3 other
f,a=plt.subplots(figsize=(6.7,3.7))
n=["1 採購商品與服務","9 下游運輸配送","4 上游運輸配送","7 員工及派遣通勤","12 產品生命終結","3 燃料能源上游","2 資本財","10 產品後續加工","5 營運廢棄物與污水","6 商務差旅"]
v25=[3500,180,160,125,100,120,100,60,35,12];v26=[3360,180,150,120,112,110,80,60,30.5,10]
for i in range(10):
    a.barh(i-.2,v25[i],height=.34,color=O,label="2025 年" if i==0 else None);a.barh(i+.2,v26[i],height=.34,color=B,label="2026 年" if i==0 else None)
    a.text(v25[i]+30,i-.2,f"{v25[i]:,}",va="center",fontsize=8,color=T);a.text(v26[i]+30,i+.2,f"{v26[i]:,}",va="center",fontsize=8,color=T)
a.set_yticks(range(10));a.set_yticklabels(n,color="#333");a.invert_yaxis();a.set_xlim(0,3900);a.set_xticks([0,1000,2000,3000]);a.set_xticklabels(["0","1,000","2,000","3,000"]);a.grid(axis="x",color=G,lw=.8);a.set_xlabel(r"tCO$_2$e",color="#666");a.legend(frameon=False,loc="lower right")
save(f,"f3.png")
# 4 waste
f,a=plt.subplots(figsize=(6.7,2.25))
n=["包裝","電子廢料","一般垃圾","廢溶劑（有害）","焊渣（有害）"]
S=[("回收",B,[30,8,0,0,2]),("焚化（有能源回收）",O,[0,0,5,0,0]),("焚化（無能源回收）",A,[4,0,0,3,0]),("掩埋",Y,[0,2,3,0,0])]
left=[0]*5
for l,c,v in S:
    a.barh(range(5),v,left=left,color=c,height=.5,label=l,edgecolor="white",linewidth=1.5); left=[x+y for x,y in zip(left,v)]
for i,t in enumerate(left): a.text(t+.4,i,f"{t}",va="center",color=T)
a.set_yticks(range(5));a.set_yticklabels(n,color="#333");a.invert_yaxis();a.set_xlim(0,37);a.grid(axis="x",color=G,lw=.8);a.set_xlabel("公噸",color="#666");a.legend(frameon=False,loc="lower right",fontsize=9)
save(f,"f4.png")

# 5 age by category
f,a=plt.subplots(figsize=(6.7,2.5))
n=["管理","技術","作業","行政","全體員工"];D=[(0,23,7),(30,54,6),(60,79,11),(10,14,6),(100,170,30)]
L=[0]*5
for j,(l,c) in enumerate((("未滿 30 歲",B),("30–50 歲",O),("超過 50 歲",A))):
    v=[x[j]/sum(x)*100 for x in D]; a.barh(range(5),v,left=L,color=c,height=.5,label=l,edgecolor="white",linewidth=1.5)
    for i in range(5):
        if v[i]>5: a.text(L[i]+v[i]/2,i,f"{v[i]:.0f}%",ha="center",va="center",color="white" if j==0 else T,fontsize=9)
    L=[x+y for x,y in zip(L,v)]
a.set_yticks(range(5));a.set_yticklabels(n,color="#333");a.invert_yaxis();a.set_xlim(0,100);a.set_xticks([]);a.spines["bottom"].set_visible(False)
a.legend(frameon=False,loc="upper center",bbox_to_anchor=(.5,-.02),ncol=3,fontsize=9)
save(f,"f5.png")
# cover art
import numpy as np
f=plt.figure(figsize=(8.27,6.2));a=f.add_axes([0,0,1,1]);a.axis("off");a.set_xlim(0,10);a.set_ylim(0,7.5)
g=np.linspace(0,1,256).reshape(-1,1);from matplotlib.colors import LinearSegmentedColormap as LC
a.imshow(g,extent=(0,10,0,7.5),origin="lower",aspect="auto",cmap=LC.from_list("x",["#2f7fc4","#14325a","#0c1f3d"]))
r=np.random.default_rng(7)
a.scatter(r.uniform(0,10,90),r.uniform(3.6,7.4,90),s=r.uniform(1,16,90),color="white",alpha=.75,lw=0)
from matplotlib.patches import Ellipse
for k,x0 in enumerate(np.linspace(.4,9.6,15)):
    h=2.6+1.5*np.sin(k*1.7)*.6+r.uniform(0,.8);t=np.linspace(0,1,50);bend=.9*(1 if k%3 else -.6)
    X=x0+bend*t**2.4;Y=h*t-.1;a.plot(X,Y,color="#f2c14e",lw=1.6,alpha=.9)
    for m in range(9):
        u=.58+.42*m/8;j=int(u*49);dx=X[j]-X[j-1];dy=Y[j]-Y[j-1];an=np.degrees(np.arctan2(dy,dx));sd=1 if m%2 else -1
        a.add_patch(Ellipse((X[j]+.09*sd*np.sin(np.radians(an)),Y[j]-.09*sd*np.cos(np.radians(an))),.27,.11,angle=an+22*sd,color="#f7d67a",alpha=.95,lw=0))
f.savefig("cover.png",dpi=170);plt.close(f)
