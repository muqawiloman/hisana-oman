import json
from siddah_corpus import split, TEST_FAMILIES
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
    return {"synthetic_only":True,"training":len(training),"testing":len(testing),"held_out_families":sorted(TEST_FAMILIES),"results":results}
if __name__=="__main__":
    print(json.dumps(evaluate(),indent=2))
