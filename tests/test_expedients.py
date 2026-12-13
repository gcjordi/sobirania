import json,unittest
from copy import deepcopy
from sobirania import expedients as e,laboratori,fiscal,demografia,integrat
from sobirania.registre import digest
from sobirania.guardian import decodifica

def peticio():
    return {"models":[{"id":"plurianual","peticio":laboratori.exemple()},
                      {"id":"fiscal","peticio":fiscal.exemple_fiscal()},
                      {"id":"demografia","peticio":demografia.exemple_demografia()},
                      {"id":"integrat","peticio":integrat.exemple_integrat()}],
            "preguntes":["acces-edat","dret-alcada-objecte"]}
def reempremta(x):
    x["sha256_expedient"]=digest({k:v for k,v in x.items() if k!="sha256_expedient"})
    return x

class TestExpedients(unittest.TestCase):
    def test_reproduccio(self):
        r=e.crea(peticio())
        # L'expedient compacte passa el mateix límit JSON que qualsevol petició.
        raw=json.dumps(r["expedient"],ensure_ascii=False,indent=2).encode()
        v=e.verifica_expedient(decodifica(raw))
        self.assertTrue(v["resultats_reproduits"])
        self.assertEqual(v["documentacio"],"coincident")
        self.assertEqual(v["resultats"],r["resultats"])
    def test_manipulacio(self):
        x=e.crea(peticio())["expedient"];x["models"][0]["sha256_resultat"]="0"*64
        with self.assertRaises(ValueError):e.verifica_expedient(x)
        v=e.verifica_expedient(reempremta(x))
        self.assertFalse(v["resultats_reproduits"])
        self.assertEqual(sum(not m["coincident"] for m in v["models"]),1)
    def test_edicio_historica(self):
        x=e.crea(peticio())["expedient"];x["documentacio"]["edicio"]=1
        v=e.verifica_expedient(reempremta(x))
        self.assertTrue(v["resultats_reproduits"])
        self.assertEqual(v["documentacio"],"edicio_diferent")
    def test_referencia_manipulada(self):
        x=e.crea(peticio())["expedient"];x["documentacio"]["preguntes"][0]["sha256_fitxa"]="0"*64
        self.assertEqual(e.verifica_expedient(reempremta(x))["documentacio"],"referencies_discrepants")
    def test_invalids(self):
        for p in ({"models":[],"preguntes":[]},{"models":[{"id":"root","peticio":{}}],"preguntes":[]},
                  {"models":[peticio()["models"][0]]*2,"preguntes":[]},
                  {"models":[peticio()["models"][0]],"preguntes":["inventada"]},
                  {"models":[peticio()["models"][0]],"preguntes":["acces-edat"]*2}):
            with self.subTest(p=p),self.assertRaises(ValueError):e.crea(p)
    def test_normalitzacio(self):
        p=peticio();p["models"][0]["peticio"]["base"]["pib"]=320000.0
        self.assertEqual(e.crea(p),e.crea(peticio()))
    def test_cap_ordre_arbitrari(self):
        x=e.crea(peticio())["expedient"];x["models"].reverse()
        with self.assertRaises(ValueError):e.verifica_expedient(reempremta(x))
