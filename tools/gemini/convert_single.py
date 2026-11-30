from PIL import Image, ImageDraw
import numpy as np, json
from scipy import ndimage
import sys
# usage: python3 convert_single.py <image> -> writes <image>_sizes.png and _sizes.json at 32/48/64 px tall
SRC=sys.argv[1] if len(sys.argv)>1 else 'wynn_redo.jpg'
im=Image.open(SRC).convert('RGB'); A=np.array(im).astype(float)
bg=np.median(np.concatenate([A[0],A[-1],A[:,0],A[:,-1]]),0)
def kmeans(X,k,it=25):
    C=[X[np.argmin(np.abs(X-X.mean(0)).sum(1))]]
    for _ in range(min(k,len(X))-1):
        d=np.min([((X-c)**2).sum(1) for c in C],axis=0); C.append(X[d.argmax()])
    C=np.array(C,float)
    for _ in range(it):
        d=((X[:,None]-C[None])**2).sum(2); L=d.argmin(1)
        for j in range(len(C)):
            if (L==j).any(): C[j]=X[L==j].mean(0)
    return C,((X[:,None]-C[None])**2).sum(2).argmin(1)
def make(H,k=20):
    m=np.abs(A-bg).sum(2)>40
    bgl,nb=ndimage.label(~m); edge=set(np.r_[bgl[0],bgl[-1],bgl[:,0],bgl[:,-1]].tolist())-{0}
    m=~np.isin(bgl,list(edge))
    ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    crop=A[y0:y1,x0:x1]; mk=m[y0:y1,x0:x1].astype(float)
    s=H/(y1-y0); W=max(1,round((x1-x0)*s))
    # area-average colours using only character pixels, majority alpha
    ci=Image.fromarray((crop*mk[...,None]).astype(np.uint8)).resize((W,H),Image.BOX)
    mi=Image.fromarray((mk*255).astype(np.uint8)).resize((W,H),Image.BOX)
    col=np.array(ci).astype(float); al=np.array(mi).astype(float)/255
    a=al>0.45; col[a]=col[a]/np.maximum(al[a][:,None],1e-3)
    C,L=kmeans(col[a],k); idx=np.full((H,W),-1); idx[a]=L
    return idx,C
def render(idx,C,S):
    H,W=idx.shape; img=Image.new('RGB',(W*S,H*S),(214,170,110)); dr=ImageDraw.Draw(img)
    for y in range(H):
        for x in range(W):
            if idx[y,x]>=0: dr.rectangle([x*S,y*S,x*S+S-1,y*S+S-1],fill=tuple(int(v) for v in C[idx[y,x]]))
    return img
res={}
for H in (32,48,64):
    idx,C=make(H); res[H]=(idx,C)
# sheet: row1 = at in-game size (~62px wide box at 3x device scale -> show each fitted into 186px, integer scale), row2 = close-up
sheet=Image.new('RGB',(3*300+40,620),(30,30,40))
for j,H in enumerate((32,48,64)):
    idx,C=res[H]; S=max(1,186//max(idx.shape)); a=render(idx,C,S); sheet.paste(a,(j*310+10,10))
    b=render(idx,C,max(1,280//max(idx.shape))); sheet.paste(b,(j*310+10,220))
ImageDraw.Draw(sheet).text((10,600),'32px              48px              64px     (top: game size on a phone, bottom: close-up)',fill=(255,255,255))
sheet.save(SRC.rsplit('.',1)[0]+'_sizes.png')
json.dump({str(H):{'idx':res[H][0].tolist(),'C':res[H][1].tolist()} for H in res},open(SRC.rsplit('.',1)[0]+'_sizes.json','w'))
