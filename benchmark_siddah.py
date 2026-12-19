import json
from time import perf_counter
from siddah_engine import infer
from siddah_fusion import fuse
from siddah_corpus import calibration_split, TEST_FAMILIES, corpus, CALIBRATION_FAMILIES
from siddah_ml import train, predict
from siddah_neural import train as nt, predict as np
def evaluate():
    training, calibration, testing=calibration_split()
    # Explicit split audit: family identifiers and text must be disjoint.
    rows=corpus()
    train_families={f for _,_,f in rows if f not in TEST_FAMILIES}
    test_families={f for _,_,f in rows if f in TEST_FAMILIES}
    calibration_families=set(CALIBRATION_FAMILIES)
    family_sets=[train_families,calibration_families,test_families]
    text_sets=[{t for t,_ in part} for part in (training,calibration,testing)]
    for i in range(3):
        for j in range(i+1,3):
            if family_sets[i] & family_sets[j] or text_sets[i] & text_sets[j]:
                raise ValueError("Scenario family or text leakage between splits")
    if any(len(texts)!=len(part) for texts,part in zip(text_sets,(training,calibration,testing))):
        raise ValueError("Duplicate text within split")
    results={}
    for name,model,fn in [("bayes",train(training),predict),("neural",nt(training,epochs=15),np)]:
        matrix={y:{p:0 for p in ("fraud","benign","uncertain")} for y in ("fraud","benign")}
        for t,y in testing:
            matrix[y][fn(model,t)["label"]]+=1
        tp=matrix["fraud"]["fraud"]
        fp=matrix["benign"]["fraud"]
        results[name]={"matrix":matrix,"recall":tp/sum(matrix["fraud"].values()),"false_positive_rate":fp/sum(matrix["benign"].values()),"accuracy":(tp+matrix["benign"]["benign"])/len(testing)}
    # Compare fixed configurations on calibration only; never tune on legacy test.
    trials=[]
    for epochs,rate,decay in [(15,.08,0.0),(30,.08,.03),(30,.15,.05)]:
        for seed in (42,43,44):
            candidate=nt(training,epochs=epochs,learning_rate=rate,decay=decay,seed=seed)
            scores=[(np(candidate,t)["raw_output"],y) for t,y in calibration]
            positives=sum(y=="fraud" for _,y in scores)
            negatives=sum(y=="benign" for _,y in scores)
            assert positives and negatives
            trials.append({"epochs":epochs,"learning_rate":rate,"decay":decay,"seed":seed,
                "recall":sum(p>=.65 and y=="fraud" for p,y in scores)/positives,
                "false_positive_rate":sum(p>=.65 and y=="benign" for p,y in scores)/negatives,
                "fraud_as_benign_rate":sum(p<=.35 and y=="fraud" for p,y in scores)/positives,
                "uncertain_rate":sum(.35<p<.65 for p,_ in scores)/len(scores)})
    results["neural_training_experiment"]={"trials":trials,"runtime_changed":False,
        "split":"synthetic calibration only","limitation":"Exploratory comparison; no independent final holdout or population inference."}
    b,n=train(training),nt(training,epochs=15)
    # Shadow fusion experiment: compare alert policies on calibration only.
    # Never change runtime decisions or select using the historical test.
    policies = {"baseline": [], "dual_model_agreement": []}
    for t,y in calibration:
        language="ar" if any("\u0600" <= c <= "\u06ff" for c in t) else "en"
        rule=infer(t,language)["level"]
        bp,nn=predict(b,t),np(n,t)
        baseline=fuse(rule,bp,nn)["decision"]
        candidate=("suspected_fraud" if baseline=="uncertain" and
                   bp["label"]==nn["label"]=="fraud" else baseline)
        policies["baseline"].append((y,baseline))
        policies["dual_model_agreement"].append((y,candidate))
    def shadow_metrics(rows):
        alerts=("high_risk","suspected_fraud")
        pos=sum(y=="fraud" for y,_ in rows)
        neg=sum(y=="benign" for y,_ in rows)
        assert pos and neg
        return {"fraud_samples":pos,"benign_samples":neg,
                "recall":sum(y=="fraud" and d in alerts for y,d in rows)/pos,
                "false_positive_rate":sum(y=="benign" and d in alerts for y,d in rows)/neg,
                "fraud_as_low_risk_rate":sum(y=="fraud" and d=="low_observed_risk" for y,d in rows)/pos,
                "uncertain_rate":sum(d=="uncertain" for _,d in rows)/len(rows)}
    results["fusion_shadow_experiment"]={"policies":{k:shadow_metrics(v) for k,v in policies.items()},
        "runtime_changed":False,"split":"synthetic calibration only",
        "limitation":"Correlated lexical models; small calibration set; no independent final holdout."}

    scores=[(np(n,t)["raw_output"],y) for t,y in calibration]
    negatives=sum(y=="benign" for _,y in scores)
    positives=sum(y=="fraud" for _,y in scores)
    assert negatives and positives
    candidates=sorted({.65,1.0001}|{p for p,_ in scores if p>.35})
    def counts(threshold):
        return (sum(p>=threshold and y=="fraud" for p,y in scores),
                sum(p>=threshold and y=="benign" for p,y in scores))
    eligible=[t for t in candidates if counts(t)[1]/negatives<=.05]
    threshold=max(eligible,key=lambda t:(counts(t)[0],-counts(t)[1],t))
    tp,fp=counts(threshold)
    cm={y:{p:0 for p in ("fraud","benign","uncertain")} for y in ("fraud","benign")}
    for t,y in testing:
        p=np(n,t)["raw_output"]
        cm[y]["fraud" if p>=threshold else "benign" if p<=.35 else "uncertain"]+=1
    results["neural_threshold_experiment"]={"threshold":threshold,"calibration_recall":tp/positives,
        "calibration_false_positive_rate":fp/negatives,"calibration_benign_samples":negatives,
        "calibration_fraud_samples":positives,"legacy_regression_matrix":cm,
        "recall":cm["fraud"]["fraud"]/sum(cm["fraud"].values()),
        "false_positive_rate":cm["benign"]["fraud"]/sum(cm["benign"].values()),
        "runtime_changed":False,"probability_calibrated":False,
        "limitation":"Synthetic calibration; historical test already inspected; no population inference."}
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
    return {"synthetic_only":True,"split_audit":{"family_overlap":False,"exact_text_overlap":False,"training_families":sorted(train_families),"historical_test_only":True,"limitation":"Family IDs and exact text do not establish semantic independence."},"training":len(training),"testing":len(testing),"calibration":len(calibration),"calibration_families":sorted(CALIBRATION_FAMILIES),"held_out_families":sorted(TEST_FAMILIES),"results":results}
if __name__=="__main__":
    print(json.dumps(evaluate(),indent=2))
