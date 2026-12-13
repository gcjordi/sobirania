import tempfile,unittest
from datetime import datetime,timezone,timedelta
from pathlib import Path
from unittest.mock import Mock,patch
from urllib.error import HTTPError
from test_idescat import mostra
from sobirania.magatzem import actualitza,estat_local

class TestMagatzem(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)/"magatzem"
        self.t=datetime(2026,1,1,tzinfo=timezone.utc)
        self.obte=Mock(return_value=mostra())
    def test_sense_configuracio(self):
        with patch.dict("os.environ",{"SOBIRANIA_MAGATZEM":""}):
            self.assertEqual(estat_local()["estat"],"no_configurat")
    def test_sense_captura(self):
        self.assertEqual(estat_local(self.root,ara=self.t)["estat"],"sense_captura")
    def test_actualitza_i_reutilitza(self):
        r=actualitza(self.root,obte=self.obte,ara=self.t)
        self.assertEqual(r["resultat"],"correcte")
        self.assertEqual(r["estat_local"]["estat"],"captura_recent")
        self.assertFalse(r["estat_local"]["publicacio"])
        self.assertNotIn("12.30",str(r))
        self.assertEqual(actualitza(self.root,obte=self.obte,ara=self.t+timedelta(hours=1))["resultat"],"reutilitzada")
        self.obte.assert_called_once()
    def test_503_preserva_i_limita(self):
        actualitza(self.root,obte=self.obte,ara=self.t)
        anterior=estat_local(self.root,ara=self.t)["darrera"]["sha256"]
        self.obte.side_effect=HTTPError("https://api.idescat.cat/",503,"indisponible",{},None)
        r=actualitza(self.root,obte=self.obte,ara=self.t+timedelta(days=2))
        self.assertEqual(r["resultat"],"servei_no_disponible")
        self.assertEqual(r["estat_local"]["estat"],"captura_antiga")
        self.assertEqual(r["estat_local"]["darrera"]["sha256"],anterior)
        r=actualitza(self.root,obte=self.obte,ara=self.t+timedelta(days=2,hours=1))
        self.assertEqual(r["resultat"],"interval_minim")
        self.assertEqual(self.obte.call_count,2)
    def test_503_sense_captura(self):
        self.obte.side_effect=HTTPError("https://api.idescat.cat/",503,"indisponible",{},None)
        r=actualitza(self.root,obte=self.obte,ara=self.t)
        self.assertEqual(r["estat_local"]["estat"],"sense_captura")
        self.assertIsNone(r["estat_local"]["darrera"])
        self.assertEqual(actualitza(self.root,obte=self.obte,ara=self.t+timedelta(hours=2))["resultat"],"interval_minim")
        self.obte.assert_called_once()
    def test_alteracio(self):
        actualitza(self.root,obte=self.obte,ara=self.t)
        p=next(self.root.glob("idescat-*"))/"original.xml"
        p.write_bytes(mostra().replace(b"12.30",b"99.99"))
        self.assertEqual(estat_local(self.root,ara=self.t)["estat"],"captures_invalides")
    def test_lectura_sense_xarxa(self):
        actualitza(self.root,obte=self.obte,ara=self.t)
        with patch("sobirania.magatzem.descarrega",side_effect=AssertionError):
            self.assertEqual(estat_local(self.root,ara=self.t)["captures_valides"],1)
    def test_bloqueig(self):
        self.root.mkdir()
        (self.root/".actualitzacio.lock").touch()
        self.assertEqual(actualitza(self.root,obte=self.obte,ara=self.t)["resultat"],"ocupat")
        self.obte.assert_not_called()
    def test_manifest_corromput(self):
        actualitza(self.root,obte=self.obte,ara=self.t)
        (next(self.root.glob("idescat-*"))/"manifest.json").write_text("{}",encoding="utf-8")
        self.assertEqual(estat_local(self.root,ara=self.t)["captures_invalides"],1)
