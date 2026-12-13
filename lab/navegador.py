"""Acceptació E2E local en Chromium. Només dades fictícies, sense accés a tercers."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

URL="http://127.0.0.1:17860"
SORTIDA=Path("resultats-navegador")
PREGUNTA="On puc consultar la normativa vigent de Catalunya?"

def comprova(browser,amplada,alcada):
    errors=[]
    externes=[]
    context=browser.new_context(viewport={"width":amplada,"height":alcada},accept_downloads=True)
    page=context.new_page()
    page.set_default_timeout(20000)
    def ruta(r):
        if r.request.url.startswith(URL+"/"): r.continue_()
        else:
            externes.append(r.request.url)
            r.abort()
    context.route("**/*",ruta)
    page.on("pageerror",lambda e: errors.append(str(e)))
    page.on("console",lambda m: errors.append(m.text) if m.type=="error" and "422" not in m.text else None)
    f=lambda id:page.locator("#"+id)
    def simula(boto,resultat,exporta):
        expect(f(boto)).to_be_enabled()
        f(boto).click()
        expect(f(resultat).get_by_role("heading",name="Resultat fictici",exact=True)).to_be_visible()
        expect(f(exporta)).to_be_enabled()
        with page.expect_download() as info:
            f(exporta).click()
        d=info.value
        x=json.loads(Path(d.path()).read_text(encoding="utf-8"))
        assert x["dades_oficials"] is False
        assert x["inferencies_llm"]==0 and len(x["sha256_hipotesis"])==64
        assert len(x["resultats"]["a"])==len(x["resultats"]["b"])
        return x
    try:
        resposta=page.goto(URL+"/?__theme=dark&embed=true",wait_until="domcontentloaded")
        assert resposta.status==200
        assert "text/html" in resposta.headers["content-type"]
        expect(page.locator("html")).to_have_attribute("lang","ca")
        # Teclat: primer control, enllaç de salt i destinació amb focus.
        page.keyboard.press("Tab")
        salt=page.get_by_role("link",name="Salta al contingut principal")
        expect(salt).to_be_focused()
        page.keyboard.press("Enter")
        expect(f("contingut")).to_be_focused()
        nav=page.get_by_role("navigation",name="Navegació ràpida per seccions")
        expect(nav.get_by_role("link")).to_have_count(13)
        nav.get_by_role("link",name="Expedients",exact=True).focus()
        page.keyboard.press("Enter")
        expect(f("expedients")).to_be_focused()
        # Totes les destinacions de l'índex existeixen i són visibles.
        assert nav.locator("a").evaluate_all("(xs)=>xs.every(a=>{const e=document.getElementById(a.hash.slice(1));return e&&!e.hidden})")
        expect(f("moduls").locator("button")).to_have_count(10)
        expect(f("fonts").locator("li")).to_have_count(12)
        expect(f("recursos-corpus").locator("li")).to_have_count(11)
        expect(f("estat-guardian")).to_contain_text("Control lingüístic estricte configurat")
        expect(f("generatiu")).to_be_disabled()
        f("moduls").locator('[data-id="dret"]').click()
        f("pregunta").fill(PREGUNTA)
        f("formulari").get_by_role("button").click()
        expect(f("resultat").locator("article")).not_to_have_count(0)
        f("pregunta").fill("Where can I find the current legal regulations?")
        f("formulari").get_by_role("button").click()
        expect(f("resultat")).to_contain_text("íntegrament en català")
        expect(f("resultat").locator("article")).to_have_count(0)
        expect(f("agent").locator("option")).to_have_count(6)
        f("agent").select_option("dret")
        f("pregunta-agent").fill(PREGUNTA)
        f("form-agent").get_by_role("button").click()
        expect(f("resultat-agent")).to_contain_text("Agent jurídic")
        expect(f("resultat-agent")).to_contain_text("sense ingestió")
        f("agent").select_option("govern")
        f("pregunta-agent").fill("Com puc exercir el dret d’accés a informació pública?")
        f("form-agent").get_by_role("button").click()
        expect(f("resultat-agent")).to_contain_text("Corpus revisat · edició 2")
        expect(f("pregunta-guia").locator("option")).to_have_count(20)
        f("resultat-agent").get_by_role("button",name="Obre la guia: A partir de quina edat es pot exercir el dret d'accés?",exact=True).click()
        expect(f("pregunta-guia")).to_have_value("acces-edat")
        f("boto-guia").click()
        expect(f("resultat-guia")).to_contain_text("setze anys")
        expect(f("perfils-coord").locator("input")).to_have_count(5)
        f("pregunta-coord").fill("On puc consultar normativa, estadístiques i cartografia?")
        f("prepara-coord").click()
        expect(f("executa-coord")).to_be_enabled()
        expect(f("resultat-coord").locator("ol li")).to_have_count(3)
        f("executa-coord").click()
        expect(f("resultat-coord").locator("article")).to_have_count(3)
        f("pregunta-coord").fill(PREGUNTA)
        expect(f("executa-coord")).to_be_disabled()
        f("moduls").locator('[data-id="laboratori"]').click()
        f("sim").get_by_role("button").click()
        expect(f("simresultat")).to_contain_text("Saldo:")
        simula("calcula-pluri","resultat-pluri","exporta-pluri")
        simula("calcula-fiscal","resultat-fiscal","exporta-fiscal")
        simula("calcula-demo","resultat-demo","exporta-demo")
        x=simula("calcula-integrat","resultat-integrat","exporta-integrat")
        assert x["altres_despeses_inicials_meur"]=="45900.00"
        f("int-educacio").fill("5500")
        expect(f("exporta-integrat")).to_be_disabled()
        expect(f("estat-revisat")).to_contain_text("16 fitxes revisades")
        expect(f("estat-edicio")).to_contain_text("Integritat interna verificada")
        f("pregunta-revisat").fill("Com puc exercir el dret d’accés a informació pública?")
        f("form-revisat").get_by_role("button").click()
        expect(f("resultat-revisat")).to_contain_text("Llei 19/2014")
        expect(f("pregunta-guia").locator("option")).to_have_count(20)
        f("pregunta-guia").select_option("acces-edat")
        f("boto-guia").click()
        expect(f("resultat-guia")).to_contain_text("setze anys")
        expect(f("resultat-guia")).to_contain_text("Llei 19/2014")
        f("pregunta-guia").select_option("acces-termini-resolucio")
        f("boto-guia").click()
        expect(f("resultat-guia")).to_contain_text("un mes")
        f("agent").select_option("auto")
        f("pregunta-agent").fill("Quin recurs d’alçada es pot presentar davant del superior jeràrquic?")
        f("form-agent").get_by_role("button").click()
        expect(f("resultat-agent")).to_contain_text("Agent jurídic")
        expect(f("resultat-agent")).to_contain_text("Recurs d'alçada")
        expect(f("resultat-agent")).to_contain_text("article 121")
        expect(f("resultat-agent")).to_contain_text("fitxes orientatives originals")
        expect(f("resultat-agent")).not_to_contain_text("No he trobat una fitxa prou relacionada")
        f("agent").select_option("dret")
        f("form-agent").get_by_role("button").click()
        expect(f("resultat-agent")).to_contain_text("Recurs d'alçada")
        f("agent").select_option("economia")
        f("pregunta-agent").fill("Voldria comparar el deute, els interessos i la inflació.")
        f("form-agent").get_by_role("button").click()
        expect(f("resultat-agent")).to_contain_text("Itineraris de simulació — no executats")
        abans=f("fiscal-base-deute").input_value() if f("fiscal-base-deute").count() else None
        f("resultat-agent").get_by_role("button",name="Obre el simulador: Deute, interessos i inflació",exact=True).click()
        expect(f("laboratori-fiscal").get_by_role("heading",name="Deute, interessos i inflació",exact=True)).to_be_focused()
        if abans is not None:assert f("fiscal-base-deute").input_value()==abans
        expect(f("exp-pregunta").locator("option")).to_have_count(20)
        f("exp-pregunta").select_option("acces-edat")
        f("crea-expedient").click()
        expect(f("resultat-expedient")).to_contain_text("Expedient calculat")
        with page.expect_download() as info:
            f("exporta-expedient").click()
        fitxer=info.value.path()
        f("fitxer-expedient").set_input_files(str(fitxer))
        f("verifica-expedient").click()
        expect(f("resultat-expedient")).to_contain_text("Resultats reproduïts")
        expect(f("resultat-expedient")).to_contain_text("Referències documentals coincidents")
        # Semàntica de les taules generades i accés amb teclat al desplaçament.
        taules=page.locator(".taula-pluri")
        assert taules.count()>=12
        assert taules.evaluate_all("(xs)=>xs.every(w=>w.tabIndex===0 && w.getAttribute('role')==='region' && w.getAttribute('aria-label') && w.querySelector('caption').textContent.trim() && Array.from(w.querySelectorAll('thead th')).every(h=>h.scope==='col') && Array.from(w.querySelectorAll('tbody tr')).every(r=>r.firstElementChild.tagName==='TH' && r.firstElementChild.scope==='row'))")
        taules.first.focus()
        expect(taules.first).to_be_focused()
        assert taules.first.evaluate("(e)=>getComputedStyle(e).outlineStyle !== 'none' && parseFloat(getComputedStyle(e).outlineWidth)>=3")
        assert page.locator("input:not([type=hidden]),textarea,select").evaluate_all("(xs)=>xs.filter(e=>e.getClientRects().length&&!e.disabled).every(e=>e.labels&&Array.from(e.labels).some(l=>l.textContent.trim()))")
        # Privacitat pròpia: comprovació del navegador, no del proveïdor.
        expect(f("privacitat")).to_contain_text("No hi introdueixis dades personals")
        expect(f("privacitat")).to_contain_text("no controla ni acredita la seva retenció")
        assert not context.cookies()
        assert page.evaluate("localStorage.length===0 && sessionStorage.length===0")
        assert "set-cookie" not in resposta.headers
        assert not errors,errors
        assert not externes,externes
        # Només comprovació d'amplada: les taules poden desplaçar-se internament.
        amplada_real=page.evaluate("document.documentElement.scrollWidth")
        if amplada_real>amplada+2:
            print(page.evaluate("Array.from(document.querySelectorAll('body *')).filter(e => e.getBoundingClientRect().right > innerWidth + 2 && !e.closest('.taula-pluri')).slice(0,20).map(e => ({tag:e.tagName,id:e.id,width:e.getBoundingClientRect().width}))"))
            page.screenshot(path=str(SORTIDA/f"desbordament-{amplada}.png"))
        assert amplada_real<=amplada+2,(amplada,amplada_real)
        assert f("pregunta-guia").bounding_box()["width"]<=amplada
        page.evaluate("window.scrollTo(0,0)")
        page.screenshot(path=str(SORTIDA/f"inici-{amplada}.png"))
        f("laboratori-integrat").scroll_into_view_if_needed()
        page.screenshot(path=str(SORTIDA/f"integrat-{amplada}.png"))
        print(f"Amplada {amplada}: navegació, català/anglès, agents, coordinador, 5 simuladors, 4 exportacions, cap error JS o petició externa.")
    finally:
        context.close()

def main():
    SORTIDA.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser=p.chromium.launch()
        try:
            comprova(browser,1440,1000)
            comprova(browser,390,844)
        finally:
            browser.close()

if __name__=="__main__":
    main()
