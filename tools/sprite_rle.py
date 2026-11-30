import re,json
def rle(s):
    out=''
    for n,c in re.findall(r'(\d*)(\S)',s): out+=c*(int(n) if n else 1)
    return out
def row(s):
    if s.startswith('M|'):
        h=rle(s[2:])
        if len(h)!=16: print('BAD',s,len(h)); h=(h+'.'*16)[:16]
        return h+h[::-1]
    r=rle(s)
    if len(r)!=32: print('BAD',s,len(r)); r=(r+'.'*32)[:32]
    return r
def build(rows,patches=(),bottom=1,tex=()):
    g=[list(row(r)) for r in rows]
    for x,y,c in patches: g[y][x]=c
    for base,t,fn in tex:
        for y in range(1,len(g)-1):
            for x in range(1,31):
                if g[y][x]==base and all(g[y+a][x+b]==base for a,b in((1,0),(-1,0),(0,1),(0,-1))) and fn(x,y): g[y][x]=t
    pad=32-len(g)-bottom; assert pad>=0,len(g)
    g=[['.']*32 for _ in range(pad)]+g+[['.']*32 for _ in range(bottom)]
    return [''.join(r) for r in g]
