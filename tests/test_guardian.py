import unittest
from email.message import Message
from unittest.mock import patch
from sobirania.guardian import decodifica,mida_cos,valida_contracte,control_llengua,LOCK_LLENGUA

class TestGuardian(unittest.TestCase):
    def test_json_correcte(self):
        self.assertEqual(decodifica(b'{"x":[1,2]}'),{"x":[1,2]})
    def test_json_invalid(self):
        for raw in (b'{"x":1,"x":2}',b'{"x":{"a":1,"a":2}}',b'{"x":NaN}',b'{"x":1e999}',b'[]',b'{"x":"\xff"}',b'{"x":"\\ud800"}',b'{"x":"\\u202e"}',b'{"x":"\\u0000"}',b'{"x":'+b'['*30+b'0'+b']'*30+b'}'):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):decodifica(raw)
    def test_nodes(self):
        with self.assertRaises(ValueError):decodifica(b'{"x":['+b'0,'*1024+b'0]}')
    def test_longitud(self):
        h=Message();h["Content-Length"]="12"
        self.assertEqual(mida_cos(h),12)
        h["Content-Length"]="12"
        with self.assertRaises(ValueError):mida_cos(h)
    def test_transport(self):
        for k in ("Transfer-Encoding","Expect"):
            h=Message();h["Content-Length"]="12";h[k]="chunked"
            with self.assertRaises(ValueError):mida_cos(h)
    def test_contracte(self):
        with self.assertRaises(ValueError):valida_contracte("/api/consulta",{"modul":[],"pregunta":"normativa"})
        with self.assertRaises(ValueError):valida_contracte("/api/consulta",{"modul":"dret","pregunta":"normativa","eina":"root"})
    def test_llengua(self):
        with patch.dict("os.environ",{"SOBIRANIA_CATALA_ESTRICTE":"1"}):
            with patch("sobirania.guardian.catala",return_value=True):
                self.assertIsNone(control_llengua("/api/consulta",{"pregunta":"Consulta en català de prova"}))
            with patch("sobirania.guardian.catala",return_value=False):
                self.assertEqual(control_llengua("/api/coordinador/pla",{"pregunta":"prova"})[0],422)
            with patch("sobirania.guardian.catala",side_effect=ImportError):
                self.assertEqual(control_llengua("/api/agents/consulta",{"pregunta":"prova"})[0],503)
    def test_ocupat(self):
        with patch.dict("os.environ",{"SOBIRANIA_CATALA_ESTRICTE":"1"}):
            LOCK_LLENGUA.acquire()
            try:self.assertEqual(control_llengua("/api/consulta",{"pregunta":"prova"})[0],503)
            finally:LOCK_LLENGUA.release()
    def test_simulacions_sense_detector(self):
        with patch.dict("os.environ",{"SOBIRANIA_CATALA_ESTRICTE":"1"}),patch("sobirania.guardian.catala",side_effect=AssertionError):
            self.assertIsNone(control_llengua("/api/laboratori/integrat/simula",{}))

    def test_emmarcat_dos_entorns(self):
        from sobirania.guardian import emmarcat_pilot
        for space in ("gcjordi/SobiranIA-PILOT","gcjordi/SobiranIA"):
            with self.subTest(space=space),patch.dict("os.environ",{"SPACE_ID":space}):
                self.assertTrue(emmarcat_pilot())
    def test_emmarcat_rebuig(self):
        from sobirania.guardian import emmarcat_pilot
        for space in (None,"","altre/SobiranIA","gcjordi/SobiranIA-malicios","gcjordi/sobirania","gcjordi/SobiranIA/","gcjordi/SobiranIA ","*"):
            with self.subTest(space=space),patch.dict("os.environ",{} if space is None else {"SPACE_ID":space},clear=True):
                self.assertFalse(emmarcat_pilot())
