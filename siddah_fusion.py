"""Conservative fusion: lexical model agreement is not independent proof."""
def fuse(rule_level, bayes, neural):
    labels={bayes["label"],neural["label"]}
    if rule_level=="high":
        return {"decision":"high_risk","review_recommended":True}
    if rule_level=="medium" and labels=={"fraud"}:
        return {"decision":"suspected_fraud","review_recommended":True}
    if rule_level=="medium" or labels!={"benign"}:
        return {"decision":"uncertain","review_recommended":True}
    return {"decision":"low_observed_risk","review_recommended":False}
