"""Decision policy: model agreement never guarantees safety."""
def fuse(rule_level, bayes, neural):
    labels={bayes["label"],neural["label"]}
    if rule_level=="high":
        return {"decision":"high_risk","review_recommended":True}
    if labels=={"fraud"}:
        return {"decision":"suspected_fraud","review_recommended":True}
    if rule_level=="medium" or labels!={"benign"}:
        return {"decision":"uncertain","review_recommended":True}
    return {"decision":"low_observed_risk","review_recommended":False}
