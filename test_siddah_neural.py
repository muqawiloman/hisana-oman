import unittest
from siddah_neural import train,predict
from siddah_dataset import TRAIN,HOLDOUT
class NeuralTests(unittest.TestCase):
    def test_model(self):
        model=train(TRAIN)
        self.assertEqual(len(model[0]),12)
        outcomes=[(label,predict(model,text)["label"]) for text,label in HOLDOUT]
        print("Neural synthetic holdout:",outcomes)
        self.assertTrue(all(p in {"fraud","benign","uncertain"} for _,p in outcomes))
    def test_deterministic(self):
        self.assertEqual(train(TRAIN,epochs=1),train(TRAIN,epochs=1))
