from siddah_ml import train, predict
from siddah_dataset import TRAIN, HOLDOUT
import json

def evaluate():
    assert not ({t for t,_ in TRAIN} & {t for t,_ in HOLDOUT})
    model = train(TRAIN)
    matrix = {k: {p:0 for p in ("fraud","benign","uncertain")} for k in ("fraud","benign")}
    for text, label in HOLDOUT:
        matrix[label][predict(model,text)["label"]] += 1
    tp=matrix["fraud"]["fraud"]
    fp=matrix["benign"]["fraud"]
    return {"training_examples":len(TRAIN),"test_examples":len(HOLDOUT),"matrix":matrix,"accuracy":(tp+matrix["benign"]["benign"])/len(HOLDOUT),"precision":tp/max(1,tp+fp),"recall":tp/sum(matrix["fraud"].values()),"false_positive_rate":fp/sum(matrix["benign"].values()),"uncertain_rate":sum(row["uncertain"] for row in matrix.values())/len(HOLDOUT),"fraud_low_risk_rate":matrix["fraud"]["benign"]/sum(matrix["fraud"].values()),"synthetic_only":True}
if __name__=="__main__":
    print(json.dumps(evaluate(),indent=2))
