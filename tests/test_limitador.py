import unittest
from unittest.mock import patch
from sobirania.guardian import Limitador,emmarcat_pilot

class TestLimitador(unittest.TestCase):
    def test_limit_i_recuperacio(self):
        t=[0]
        l=Limitador(ritme=4,capacitat=2,rellotge=lambda:t[0])
        self.assertTrue(l.admet());self.assertTrue(l.admet());self.assertFalse(l.admet())
        t[0]=0.24;self.assertFalse(l.admet())
        t[0]=0.25;self.assertTrue(l.admet())
        self.assertFalse(l.admet())
        t[0]=100;self.assertTrue(l.admet());self.assertTrue(l.admet());self.assertFalse(l.admet())
    def test_emmarcat_acotat(self):
        for valor,esperat in [("",False),("gcjordi/altre",False),("gcjordi/SobiranIA-PILOT",True)]:
            with patch.dict("os.environ",{"SPACE_ID":valor}):
                self.assertEqual(emmarcat_pilot(),esperat)
