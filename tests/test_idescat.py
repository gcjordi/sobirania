import tempfile,unittest
from datetime import datetime,timezone,timedelta
from pathlib import Path
from unittest.mock import Mock
from sobirania.idescat import valida_xml,captura,verifica_directori,MAX_BYTES

# Dades completament fictícies; no representen estadístiques oficials.
def mostra():
    nodes="".join(f'<i id="{i}"><c>Indicador fictici</c><r>2020</r><d>Descripció de prova</d><v>12.30</v><s>Font fictícia</s><u>%</u><l>https://www.idescat.cat/</l><dc:date>2020-01-01T00:00:00+00:00</dc:date></i>' for i in ("0005","0701"))
    return ('<indicadors xmlns:dc="http://purl.org/dc/elements/1.1/" version="1.00" lang="ca" o="dades" n="2">'+nodes+'</indicadors>').encode("utf-8")

class TestIdescat(unittest.TestCase):
    def test_contracte(self):
        self.assertEqual([x["id"] for x in valida_xml(mostra())],["0005","0701"])
    def test_idioma(self):
        with self.assertRaises(ValueError): valida_xml(mostra().replace(b'lang="ca"',b'lang="es"'))
    def test_parcial(self):
        with self.assertRaises(ValueError): valida_xml(mostra().replace(b'n="2"',b'n="1"'))
    def test_entitats(self):
        with self.assertRaises(ValueError): valida_xml(b'<!DOCTYPE x>'+mostra())
    def test_mida(self):
        with self.assertRaises(ValueError): valida_xml(b"x"*(MAX_BYTES+1))
    def test_valor_absent(self):
        with self.assertRaises(ValueError): valida_xml(mostra().replace(b"12.30",b"_"))
    def test_enllac_extern(self):
        with self.assertRaises(ValueError): valida_xml(mostra().replace(b"www.idescat.cat",b"www.idescat.cat.example.org"))
    def test_data_absent(self):
        with self.assertRaises(ValueError): valida_xml(mostra().replace(b"2020-01-01T00:00:00+00:00",b""))
    def test_captura_i_cache(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"captura"
            obte=Mock(return_value=mostra())
            ara=datetime.now(timezone.utc)
            m=captura(p,obte=obte,ara=ara)
            self.assertEqual((p/"original.xml").read_bytes(),mostra())
            self.assertEqual(m,verifica_directori(p))
            self.assertEqual(m,captura(p,obte=obte,ara=ara+timedelta(hours=1)))
            obte.assert_called_once()
            self.assertNotIn("12.30",str(m))
            with self.assertRaises(ValueError): captura(p,obte=obte,ara=ara+timedelta(days=2))
    def test_alteracio(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"captura"
            captura(p,obte=mostra)
            (p/"original.xml").write_bytes(mostra().replace(b"12.30",b"99.99"))
            with self.assertRaises(ValueError): verifica_directori(p)
