import unittest
from lab.resum_auditoria import resumeix
class TestAuditoria(unittest.TestCase):
    def dades(self):
        return [{"Results":[{"Class":"os-pkgs","Target":"debian"},{"Class":"lang-pkgs","Target":"python"}]},
                {"bomFormat":"CycloneDX","components":[{"name":"exemple"}]},
                [{"name":"lingua-language-detector","version":"2.2.0"}],"exemple\t1\n"]
    def test_net(self):
        self.assertTrue(resumeix(*self.dades())["porta_altes_critiques"])
    def test_troballa(self):
        d=self.dades()
        d[0]["Results"][0]["Vulnerabilities"]=[{"Severity":"HIGH","VulnerabilityID":"CVE-SINTETIC","PkgName":"exemple"}]
        r=resumeix(*d)
        self.assertFalse(r["porta_altes_critiques"])
        self.assertEqual(r["troballes_per_severitat"]["HIGH"],1)
        self.assertIsNone(r["altes_i_critiques"][0]["corregida"])
    def test_cobertura(self):
        d=self.dades();d[0]["Results"].pop()
        with self.assertRaises(ValueError):resumeix(*d)
    def test_absencia(self):
        d=self.dades();d[1]["components"]=[]
        with self.assertRaises(ValueError):resumeix(*d)
