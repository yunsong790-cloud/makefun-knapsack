import sys,glob,os

# built by the agent, then revised after reading it back

def rd():
    fs=glob.glob('/input/*')
    return open(fs[0],encoding='utf-8').read() if fs else sys.stdin.read()

def wr(s):
    os.makedirs('/output',exist_ok=True)
    fs=glob.glob('/input/*')
    name=os.path.basename(fs[0])[:-3]+'.out' if fs else 'out'
    open('/output/'+name,'w',encoding='utf-8').write(s)

def knap(n,W,items):
    base=sum(v for w,v in items if w==0 and v>0)
    items=[(w,v) for w,v in items if 0<w<=W and v>0]
    if not items: return base
    W=int(W)
    if W>=sum(w for w,v in items): return base+sum(v for w,v in items)
    items.sort(key=lambda x:x[1]/x[0],reverse=True)
    best=base
    # greedy incumbent
    cap=W; val=base
    for w,v in items:
        if w<=cap: cap-=w; val+=v
    best=val
    m=len(items)
    # suffix sums for bound
    sw=[0]*(m+1); sv=[0]*(m+1)
    for i in range(m-1,-1,-1):
        sw[i]=sw[i+1]+items[i][0]; sv[i]=sv[i+1]+items[i][1]
    def bound(i,cap,val):
        # fractional bound over remaining sorted items
        b=val; c=cap
        j=i
        while j<m:
            w,v=items[j]
            if w<=c: c-=w; b+=v; j+=1
            else: b+=v*c/w; break
        return b
    stack=[(0,W,base)]
    while stack:
        i,cap,val=stack.pop()
        if val>best: best=val
        if i>=m: continue
        if int(bound(i,cap,val))<=best: continue
        w,v=items[i]
        # try taking first
        j=i+1
        if w<=cap:
            stack.append((j,cap-w,val+v))
        stack.append((j,cap,val))
        # depth-first take ordering: push skip after take (take popped first)
        # adjust: we pushed take then skip; LIFO pops skip first -> swap
        if w<=cap:
            st=stack[-2]; stack[-2]=stack[-1]; stack[-1]=st
    return best

def main():
    d=list(map(int,rd().split()))
    t=d[0]; i=1; out=[]
    for _ in range(t):
        n=d[i]; W=d[i+1]; i+=2
        items=[(d[i+2*j],d[i+2*j+1]) for j in range(n)]
        i+=2*n
        out.append(str(knap(n,W,items)))
    wr('\n'.join(out))

main()
