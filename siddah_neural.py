"""Small CPU neural classifier trained from scratch, without external models."""
import math
import random
import hashlib
from siddah_ml import features

def vector(text, size=256):
    x=[0.0]*size
    for token,count in features(text).items():
        i=int.from_bytes(hashlib.blake2s(token.encode(),digest_size=4).digest(),"big")%size
        x[i]+=math.log1p(count)
    norm=math.sqrt(sum(v*v for v in x)) or 1
    return [v/norm for v in x]

def sigmoid(x):
    return 1/(1+math.exp(-max(-40,min(40,x))))

def train(rows, epochs=40, size=256, hidden=12):
    rng=random.Random(42)
    w=[[rng.uniform(-.1,.1) for _ in range(size)] for _ in range(hidden)]
    out=[rng.uniform(-.1,.1) for _ in range(hidden)]
    data=[(vector(t,size),int(y=="fraud")) for t,y in rows]
    bias=0.0
    for _ in range(epochs):
        rng.shuffle(data)
        for x,y in data:
            h=[math.tanh(sum(a*b for a,b in zip(row,x))) for row in w]
            p=sigmoid(sum(a*b for a,b in zip(out,h))+bias)
            err=p-y
            for j in range(hidden):
                delta=err*out[j]*(1-h[j]*h[j])
                out[j]-=.08*err*h[j]
                for i,v in enumerate(x):
                    if v: w[j][i]-=.08*delta*v
            bias-=.08*err
    return w,out,bias

def predict(model,text):
    w,out,bias=model
    x=vector(text,len(w[0]))
    h=[math.tanh(sum(a*b for a,b in zip(row,x))) for row in w]
    p=sigmoid(sum(a*b for a,b in zip(out,h))+bias)
    return {"label":"fraud" if p>=.65 else "benign" if p<=.35 else "uncertain","raw_output":round(p,4),"calibrated":False}
