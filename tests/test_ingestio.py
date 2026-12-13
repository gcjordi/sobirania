import sqlite3,unittest
from datetime import datetime,timezone,timedelta
from sobirania import ingestio as i

ID="BOE-A-2015-470"
ARA=datetime(2026,12,13,tzinfo=timezone.utc)
def xml(id=ID,data="20261212120000",estat="finalizado"):
    return f"<response><status><code>200</code></status><data><metadatos><identificador>{id}</identificador><fecha_actualizacion>{data}</fecha_actualizacion><estado_consolidacion>{estat}</estado_consolidacion></metadatos></data></response>".encode()

class TestIngestio(unittest.TestCase):
    def setUp(self):
        self.c=i.obre(":memory:")
        self.addCleanup(self.c.close)
    def test_metadades(self):
        self.assertEqual(i.metadades(xml(),ID)["data_actualitzacio_original"],"20261212120000")
    def test_rebuig(self):
        for raw in (xml("BOE-A-2015-10565"),xml(data="20261301"),xml(estat="inventat"),b"<html/>",b"<!DOCTYPE x><x/>",b"x"*(i.MAX_BYTES+1),xml().replace(b"</identificador>",b"</identificador><identificador>x</identificador>")):
            with self.subTest(raw=raw[:90]),self.assertRaises((ValueError,UnicodeError)):i.metadades(raw,ID)
    def test_fonts_tancades(self):
        with self.assertRaises(ValueError):i.url_font("https://example.com")
    def test_duplicat(self):
        self.assertEqual(i.incorpora(self.c,ID,xml(),ARA),"quarantena")
        self.assertEqual(i.incorpora(self.c,ID,xml(),ARA),"duplicada")
        self.assertEqual(len(i.inventari(self.c)["captures"]),1)
    def test_canvi(self):
        i.incorpora(self.c,ID,xml(),ARA)
        i.incorpora(self.c,ID,xml(data="20261213"),ARA)
        x=i.inventari(self.c)
        self.assertFalse(x["publicacio"])
        self.assertEqual(len(x["captures"]),2)
        self.assertTrue(all(len(r["fitxes_a_revisar"])==6 and not r["publicada"] for r in x["captures"]))
    def test_integritat(self):
        i.incorpora(self.c,ID,xml(),ARA)
        self.c.execute("UPDATE captures SET original=?",(b"alterat",))
        with self.assertRaises(ValueError):i.inventari(self.c)
    def test_interval(self):
        self.assertEqual(i.actualitza(self.c,ID,obte=lambda _:xml(),ara=ARA)["resultat"],"quarantena")
        self.assertEqual(i.actualitza(self.c,ID,obte=lambda _:self.fail("Xarxa repetida"),ara=ARA+timedelta(hours=1))["resultat"],"interval_o_limit")
        self.assertEqual(i.actualitza(self.c,ID,obte=lambda _:xml(),ara=ARA+timedelta(hours=24))["resultat"],"duplicada")
    def test_error_reserva(self):
        self.assertEqual(i.actualitza(self.c,ID,obte=lambda _:b"<error/>",ara=ARA)["resultat"],"error_captura")
        self.assertEqual(i.actualitza(self.c,ID,obte=lambda _:self.fail("No es pot repetir"),ara=ARA)["resultat"],"interval_o_limit")
        self.assertEqual(i.inventari(self.c)["captures"],[])

    def test_diagnostic(self):
        from urllib.error import HTTPError
        def error_http(_):raise HTTPError(i.url_font(ID),503,"No disponible",{},None)
        r=i.actualitza(self.c,ID,obte=error_http,ara=ARA)
        self.assertEqual((r["fase"],r["estat_http"]),("http",503))
        r=i.actualitza(self.c,ID,obte=lambda _:b"<incomplet",ara=ARA+timedelta(days=1))
        self.assertEqual(r["fase"],"xml")
        r=i.actualitza(self.c,ID,obte=lambda _:b"<error/>",ara=ARA+timedelta(days=2))
        self.assertEqual(r["fase"],"validacio")
