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
