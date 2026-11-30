from PIL import Image
import numpy as np, json
from scipy import ndimage
import sys
# usage: python3 convert_sheet.py <gemini_sheet image> <output.json>
im=Image.open(sys.argv[1] if len(sys.argv)>1 else 'gemini_sheet.webp').convert('RGB'); A=np.array(im).astype(float)
cols=[(18,298),(310,567),(579,829),(841,1098),(1110,1390)]
rows=[(7,190),(200,377),(388,567),(579,768)]
names=['wynn','moss','ember','mukluk','doze','chester','glim','hush','flit','lune','rattle','grubb','tock','hoot','velvet','marina','griz','nimbus','you']
CH='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
def grid1d(sig):
    best=None
    for P in np.arange(2.9,3.1,0.005):
        ph=(np.arange(len(sig))%P)/P; bins=np.zeros(30); np.add.at(bins,np.minimum((ph*30).astype(int),29),sig)
        sc=bins.max()-bins.mean()
        if best is None or sc>best[0]: best=(sc,P,(np.argmax(bins)+0.5)/30*P)
    return best[1],best[2]
def kmeans(X,k,it=25):
    # farthest-point start so rare accent colours (eyes, highlights) get their own entry
    C=[X[np.argmin(np.abs(X-X.mean(0)).sum(1))]]
    for _ in range(min(k,len(X))-1):
        d=np.min([((X-c)**2).sum(1) for c in C],axis=0); C.append(X[d.argmax()])
    C=np.array(C,dtype=float)
    for _ in range(it):
        d=((X[:,None,:]-C[None])**2).sum(2); L=d.argmin(1)
        for j in range(len(C)):
            if (L==j).any(): C[j]=X[L==j].mean(0)
    d=((X[:,None,:]-C[None])**2).sum(2); return C,d.argmin(1)
out={}
for i,n in enumerate(names):
    r,c=divmod(i,5); x0,x1=cols[c]; y0,y1=rows[r]
    sub=A[y0+2:y1-40,x0+2:x1-2]; H,W,_=sub.shape
    gx=np.abs(np.diff(sub,axis=1)).sum(2).sum(0); gy=np.abs(np.diff(sub,axis=0)).sum(2).sum(1)
    Px,ox=grid1d(gx); Py,oy=grid1d(gy)
    # edges sit between pixel j and j+1 at diff index -> boundary position ox+1 (approx); centre = boundary + P/2
    bd=np.concatenate([sub[0],sub[-1],sub[:,0],sub[:,-1]]); bg=np.median(bd,0)
    xs=np.arange(ox+1+Px/2,W-1,Px); ys=np.arange(oy+1+Py/2,H-1,Py)
    g=np.zeros((len(ys),len(xs),3)); a=np.zeros((len(ys),len(xs)),bool)
    for yy,cy in enumerate(ys):
        for xx,cx in enumerate(xs):
            iy,ix=int(round(cy-0.5)),int(round(cx-0.5))
            iy=min(max(iy,0),H-1); ix=min(max(ix,0),W-1)
            pts=[sub[iy,ix]]
            for dy,dx in ((0,1),(1,0),(0,-1),(-1,0)):
                Y,X=iy+dy,ix+dx
                if 0<=Y<H and 0<=X<W and abs(Y+0.5-cy)<1.2 and abs(X+0.5-cx)<1.2: pts.append(sub[Y,X])
            v=np.median(np.array(pts),0); g[yy,xx]=v; dv=np.abs(v-bg).sum(); a[yy,xx]=dv>45 or (dv>22 and (v.max()-v.min())-(bg.max()-bg.min())>14)
    # background = only the light area connected to the card edges; enclosed light areas stay opaque
    bgl,nb=ndimage.label(~a); edge=set(bgl[0].tolist()+bgl[-1].tolist()+bgl[:,0].tolist()+bgl[:,-1].tolist())-{0}
    tiny=[j for j in range(1,nb+1) if j not in edge and (bgl==j).sum()<=40]
    a=a|np.isin(bgl,tiny)
    lab,nl=ndimage.label(a); sizes=ndimage.sum(a,lab,range(1,nl+1))
    a=np.isin(lab,[j+1 for j,s in enumerate(sizes) if s>=3])
    ys_,xs_=np.where(a); g=g[ys_.min():ys_.max()+1,xs_.min():xs_.max()+1]; a=a[ys_.min():ys_.max()+1,xs_.min():xs_.max()+1]
    X=g[a]; C,L=kmeans(X.copy(),22)
    # merge near-identical palette entries
    order=list(range(len(C))); remap={}
    for p in range(len(C)):
        for q in range(p):
            if q in remap: continue
            if np.abs(C[p]-C[q]).sum()<30 and p not in remap: remap[p]=q
    L=np.array([remap.get(l,l) for l in L])
    idx=np.full(a.shape,-1); idx[a]=L
    # despeckle: a lone pixel surrounded by one other colour takes that colour
    h,w=idx.shape
    for _ in range(2):
        new=idx.copy()
        for y in range(h):
            for x in range(w):
                if idx[y,x]<0: continue
                nb=[idx[y+dy,x+dx] for dy,dx in((0,1),(1,0),(0,-1),(-1,0)) if 0<=y+dy<h and 0<=x+dx<w]
                if len(nb)==4 and all(v>=0 for v in nb) and idx[y,x] not in nb:
                    vals,cnt=np.unique(nb,return_counts=True); best=vals[cnt.argmax()]
                    if cnt.max()>=3 and np.abs(C[best]-C[idx[y,x]]).sum()<55: new[y,x]=best
        idx=new
    used=sorted(set(idx[idx>=0].tolist()))
    P={CH[k]:'#%02x%02x%02x'%tuple(int(round(v)) for v in np.clip(C[u],0,255)) for k,u in enumerate(used)}
    m={u:CH[k] for k,u in enumerate(used)}
    rowsS=[''.join(m[v] if v>=0 else '.' for v in row) for row in idx]
    N=max(h,w); padl=(N-w)//2
    rowsS=['.'*padl+r+'.'*(N-w-padl) for r in rowsS]; rowsS=['.'*N]*(N-h)+rowsS
    out[n]={'p':P,'m':rowsS}
    print(n,w,h,len(used),round(Px,3),round(Py,3))
json.dump(out,open(sys.argv[2] if len(sys.argv)>2 else 'converted_set.json','w'))
