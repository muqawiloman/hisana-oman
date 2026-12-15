import json
from time import perf_counter
from siddah_engine import infer
from siddah_fusion import fuse
from siddah_corpus import split, TEST_FAMILIES, corpus
from siddah_ml import train, predict
from siddah_neural import train as nt, predict as np
def evaluate():
    training, testing=split()
    assert not ({t for t,_ in training}&{t for t,_ in testing})
    results={}
    for name,model,fn in [("bayes",train(training),predict),("neural",nt(training,epochs=15),np)]:
        matrix={y:{p:0 for p in ("fraud","benign","uncertain")} for y in ("fraud","benign")}
        for t,y in testing:
            matrix[y][fn(model,t)["label"]]+=1
        tp=matrix["fraud"]["fraud"]
        fp=matrix["benign"]["fraud"]
        results[name]={"matrix":matrix,"recall":tp/sum(matrix["fraud"].values()),"false_positive_rate":fp/sum(matrix["benign"].values()),"accuracy":(tp+matrix["benign"]["benign"])/len(testing)}
    b,n=train(training),nt(training,epochs=15)
    matrix={y:{p:0 for p in ("high_risk","suspected_fraud","uncertain","low_observed_risk")} for y in ("fraud","benign")}
    times=[]
    by_language={}
    by_family={}
    family_lookup={t:f for t,y,f in corpus() if f in TEST_FAMILIES}
    assert len(family_lookup)==len(testing), "duplicate held-out text"
    for t,y in testing:
        start=perf_counter()
        language="ar" if any("\u0600" <= c <= "\u06ff" for c in t) else "en"
        decision=fuse(infer(t,language)["level"],predict(b,t),np(n,t))["decision"]
        times.append(perf_counter()-start)
        matrix[y][decision]+=1
        group=by_language.setdefault(language,{label:{p:0 for p in matrix[label]} for label in matrix})
        group[y][decision]+=1
        family_group=by_family.setdefault(family_lookup[t],{label:{p:0 for p in matrix[label]} for label in matrix})
        family_group[y][decision]+=1
    recall=sum(matrix["fraud"][k] for k in ("high_risk","suspected_fraud"))/sum(matrix["fraud"].values())
    fp=sum(matrix["benign"][k] for k in ("high_risk","suspected_fraud"))/sum(matrix["benign"].values())
    p95=sorted(times)[int(.95*(len(times)-1))]
    results["fusion"]={"matrix":matrix,"recall":recall,"false_positive_rate":fp,"p95_seconds":p95,"review_rate":sum(sum(v for k,v in row.items() if k!="low_observed_risk") for row in matrix.values())/len(testing),"synthetic_targets_met":recall>=.95 and fp<.02 and p95<1,"production_ready":False}
    for language,group in by_language.items():
        fraud=sum(group["fraud"].values())
        benign=sum(group["benign"].values())
        alerts=("high_risk","suspected_fraud")
        by_language[language]={"matrix":group,"recall":sum(group["fraud"][k] for k in alerts)/fraud if fraud else None,"false_positive_rate":sum(group["benign"][k] for k in alerts)/benign if benign else None}
    results["fusion"]["by_language"]=by_language
    results["fusion"]["by_family"]={family:{"matrix":group,"samples":sum(sum(row.values()) for row in group.values()),"recall":sum(group["fraud"][k] for k in ("high_risk","suspected_fraud"))/sum(group["fraud"].values()) if sum(group["fraud"].values()) else None,"false_positive_rate":sum(group["benign"][k] for k in ("high_risk","suspected_fraud"))/sum(group["benign"].values()) if sum(group["benign"].values()) else None} for family,group in sorted(by_family.items())}
    assert sum(g["samples"] for g in results["fusion"]["by_family"].values())==len(testing)
    return {"synthetic_only":True,"training":len(training),"testing":len(testing),"held_out_families":sorted(TEST_FAMILIES),"results":results}
if __name__=="__main__":
    print(json.dumps(evaluate(),indent=2))
