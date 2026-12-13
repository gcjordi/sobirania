'use strict';
const $=id=>document.getElementById(id);let modul='ciutadania';
function node(tag,text){const n=document.createElement(tag);n.textContent=text;return n;}
function link(f){const a=node('a',f.titol);a.href=f.url;a.target='_blank';a.rel='noopener noreferrer';const av=node('span',' (s’obre en una pestanya nova)');av.className='nom-accessible';a.append(av);return a;}
async function api(path,data){const r=await fetch(path,data===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});const out=await r.json();if(!r.ok)throw Error(out.error||'No s’ha pogut completar la petició.');return out;}
function select(id,titol){modul=id;for(const b of $('moduls').children)b.setAttribute('aria-pressed',String(b.dataset.id===id));$('consulta').hidden=id==='laboratori';$('laboratori').hidden=id!=='laboratori';$('titol').textContent=titol;$('resultat').replaceChildren();}
async function init(){try{const s=await api('/api/estat');$('generatiu').disabled=!s.generatiu_habilitat;$('estat-generatiu').textContent=s.generatiu_habilitat?'Motor configurat per a proves; disponibilitat encara no verificada.':'Motor generatiu no habilitat. Consulta documental disponible.';for(const [id,titol] of Object.entries(s.moduls)){const b=node('button',titol);b.dataset.id=id;b.type='button';b.addEventListener('click',()=>select(id,titol));$('moduls').append(b);}select(modul,s.moduls[modul]);const f=await api('/api/fonts');for(const item of f){const li=node('li','');li.append(link(item));$('fonts').append(li);}}catch(e){$('resultat').textContent='No s’ha pogut connectar amb el nucli local.';}}
$('formulari').addEventListener('submit',async e=>{e.preventDefault();const out=$('resultat');const current=modul;out.textContent='Consultant el directori...';try{const r=await api($('generatiu').checked?'/api/genera':'/api/consulta',{modul:current,pregunta:$('pregunta').value});if(modul!==current)return;out.replaceChildren(node('p',r.tipus),node('p',r.resposta));for(const f of r.fonts){const box=node('article','');box.className='result';const h=node('h3','');h.append(link(f));box.append(h,node('p',f.text));out.append(box);}out.append(node('p',r.avis));}catch(e){if(modul===current)out.textContent=e.message;}});
$('sim').addEventListener('submit',async e=>{e.preventDefault();const out=$('simresultat');try{const r=await api('/api/pressupost',Object.fromEntries(['pib','ingressos','despeses'].map(k=>[k,$(k).valueAsNumber])));const fmt=new Intl.NumberFormat('ca-ES',{maximumFractionDigits:2});out.replaceChildren(node('h3',`Saldo: ${fmt.format(r.saldo)} M€`),node('p',`Saldo sobre el PIB: ${fmt.format(r.saldo_pib)} %`),node('p',r.avis));}catch(e){out.textContent=e.message;}});init();initCorpus();

async function initCorpus(){
    const out=$('estat-corpus');
    try{
        const c=await api('/api/corpus');
        for(const f of c.recursos){const li=node('li','');li.append(link(f));$('recursos-corpus').append(li);}
        const s=await api('/api/corpus/estat');
        const labels={no_configurat:'Magatzem local no configurat.',sense_captura:'Cap captura disponible.',captura_recent:'Captura local de menys de 24 hores.',captura_antiga:'Captura local anterior a 24 hores; no representa una consulta actual.',captures_invalides:'No hi ha cap captura íntegra.',error_magatzem:'No s’ha pogut verificar el magatzem.'};
        out.replaceChildren(node('p',labels[s.estat]||'Estat no disponible.'));
        if(s.darrera){out.append(node('p','Recuperació (UTC): '+s.darrera.recuperat_utc),node('p','SHA-256: '+s.darrera.sha256));}
        out.append(node('p','Dades estadístiques no publicades ni incorporades al motor generatiu.'));
    }catch(e){out.textContent='No s’ha pogut consultar el catàleg local.';}
}

function mostraEvidencies(out,ev){
    if(!ev)return;
    if(ev.estat==='sense_corpus_revisat'){
        out.append(node('p','Aquest perfil encara no té fitxes del corpus revisat.'));return;
    }
    out.append(node('h4','Corpus revisat · edició '+ev.edicio));
    if(!ev.fitxes.length){out.append(node('p','Sense coincidències al corpus revisat.'));return;}
    out.append(node('p','Documents relacionats, no una resposta a la consulta. Vigència no certificada.'));
    for(const f of ev.fitxes){
        const div=node('div','');div.className='result';
        div.append(node('h4',f.titol),node('p',f.text),link({titol:'Llei '+f.norma+' · article '+f.article,url:f.url}),node('p','Revisió: '+f.revisio));
        for(const p of ev.preguntes.filter(p=>p.fitxa===f.id)){
            const b=node('button','Obre la guia: '+p.pregunta);b.type='button';
            b.addEventListener('click',()=>{
                const select=$('pregunta-guia');
                if(!Array.from(select.options).some(o=>o.value===p.id)){
                    $('resultat-guia').textContent='Pregunta no disponible a la guia.';
                }else{select.value=p.id;$('resultat-guia').replaceChildren();}
                $('guia-cobertura').scrollIntoView();select.focus();
            });
            div.append(node('p',''),b);
        }
        out.append(div);
    }
}
function mostraItineraris(out,items){
    if(!items||!items.length)return;
    const destins={pressupost:'laboratori',plurianual:'laboratori-plurianual',fiscal:'laboratori-fiscal',demografia:'laboratori-demografia',integrat:'laboratori-integrat'};
    out.append(node('h4','Itineraris de simulació — no executats'),node('p','Tria un simulador i revisa manualment les hipòtesis fictícies. No s’han interpretat imports de la consulta ni carregat dades oficials.'));
    for(const i of items){
        if(!Object.hasOwn(destins,i.id)||destins[i.id]!==i.seccio||i.executat!==false||i.dades_oficials!==false)continue;
        const a=node('div','');a.className='result';
        a.append(node('h4',i.titol),node('p',i.resultat_esperat),node('p',i.limit));
        const ul=node('ul','');for(const entrada of i.entrades)ul.append(node('li',entrada));a.append(ul);
        const b=node('button','Obre el simulador: '+i.titol);b.type='button';
        b.addEventListener('click',()=>{
            if(i.id==='pressupost')$('moduls').querySelector('[data-id="laboratori"]').click();
            const dest=$(destins[i.id]);dest.scrollIntoView();
            const h=dest.querySelector('h2');h.tabIndex=-1;h.focus({preventScroll:true});
        });
        a.append(b);out.append(a);
    }
}
async function initAgents(){
    const out=$('resultat-agent');
    try{
        const perfils=await api('/api/agents');
        for(const p of perfils){const o=node('option',p.titol);o.value=p.id;$('agent').append(o);}
    }catch(e){out.textContent='No s’ha pogut carregar els perfils documentals.';}
}
$('form-agent').addEventListener('submit',async e=>{
    e.preventDefault();
    const out=$('resultat-agent');
    out.textContent='Consultant el perfil documental...';
    try{
        const r=await api('/api/agents/consulta',{agent:$('agent').value,pregunta:$('pregunta-agent').value});
        out.replaceChildren(node('h3',r.titol||r.tipus),node('p',r.resposta));
        if(r.limit)out.append(node('p',r.limit));
        for(const f of r.fonts){const a=node('article','');a.append(link(f),node('p',f.text));out.append(a);}
        mostraEvidencies(out,r.evidencies);
        mostraItineraris(out,r.itineraris);
        if(r.referencies.length){
            out.append(node('h3','Referències catalogades — sense ingestió'));
            const ul=node('ul','');
            for(const f of r.referencies){const li=node('li','');li.append(link(f));ul.append(li);}
            out.append(ul);
        }
        out.append(node('p',r.avis));
    }catch(e){out.textContent=e.message;}
});
initAgents();

let plaCoordinador=null;
const formCoord=$('form-coord'),outCoord=$('resultat-coord'),execCoord=$('executa-coord');
function invalidaPla(){plaCoordinador=null;execCoord.disabled=true;}
formCoord.addEventListener('input',invalidaPla);
function mostraCoord(r){
    outCoord.replaceChildren(node('h3',r.tipus),node('p',r.resposta));
    if(r.pla.length){
        const ol=node('ol','');
        for(const p of r.pla)ol.append(node('li',p.titol+' — '+p.criteri+(p.termes_coincidents.length?' ('+p.termes_coincidents.join(', ')+')':'')));
        outCoord.append(ol);
    }
    for(const p of r.resultats){
        const a=node('article','');a.className='result';
        a.append(node('h3',p.titol),node('p',p.resposta),node('p',p.limit));
        for(const f of p.fonts){const div=node('div','');div.append(link(f),node('p',f.text));a.append(div);}
        mostraEvidencies(a,p.evidencies);
        mostraItineraris(a,p.itineraris);
        if(p.referencies.length){
            a.append(node('h4','Referències catalogades — no ingerides'));
            const ul=node('ul','');
            for(const f of p.referencies){const li=node('li','');li.append(link(f));ul.append(li);}
            a.append(ul);
        }
        outCoord.append(a);
    }
    if(r.resultats.length)outCoord.append(node('p','Perfils amb fitxes: '+r.resum.amb_fitxes+'; amb corpus revisat: '+r.resum.amb_corpus_revisat+'; només directori: '+r.resum.nomes_directori+'; errors: '+r.resum.errors+'.'));
    outCoord.append(node('p',r.avis));
}
function dadesCoord(){
    const agents=Array.from($('perfils-coord').querySelectorAll('input:checked'),x=>x.value);
    return {pregunta:$('pregunta-coord').value,agents:agents.length?agents:null};
}
formCoord.addEventListener('submit',async e=>{
    e.preventDefault();invalidaPla();
    const dades=dadesCoord(),signatura=JSON.stringify(dades);
    $('prepara-coord').disabled=true;
    outCoord.textContent='Preparant el pla documental...';
    try{
        const r=await api('/api/coordinador/pla',dades);
        if(signatura!==JSON.stringify(dadesCoord()))return;
        mostraCoord(r);
        if(r.codi==='pla_preparat'){plaCoordinador={pregunta:dades.pregunta,agents:r.pla.map(p=>p.agent)};execCoord.disabled=false;}
    }catch(e){outCoord.textContent=e.message;}finally{$('prepara-coord').disabled=false;}
});
execCoord.addEventListener('click',async ()=>{
    if(!plaCoordinador)return;
    const dades=plaCoordinador,signatura=JSON.stringify(dadesCoord());invalidaPla();
    outCoord.textContent='Executant els perfils documentals...';
    try{const r=await api('/api/coordinador/consulta',dades);if(signatura===JSON.stringify(dadesCoord()))mostraCoord(r);}
    catch(e){outCoord.textContent=e.message;}
});
async function initCoord(){
    try{
        for(const p of await api('/api/agents')){
            const label=node('label',''),input=document.createElement('input');input.type='checkbox';input.value=p.id;
            label.append(input,document.createTextNode(' '+p.titol));$('perfils-coord').append(label);
        }
    }catch(e){outCoord.textContent='No s’han pogut carregar els perfils.';}
}
initCoord();

let darrerPluri=null;
const pluriOut=$('resultat-pluri'),exportaPluri=$('exporta-pluri');
const campsBase=[['pib','PIB inicial (M€)',1,10000000],['poblacio','Població inicial (habitants)',1000,100000000],['ingressos','Ingressos inicials (M€)',0,10000000],['despeses','Despeses inicials (M€)',0,10000000]];
const campsHip=[['creixement_pib','Creixement nominal anual del PIB (%)',-20,20],['creixement_poblacio','Creixement anual de població (%)',-10,10],['pressio_ingressos','Ingressos sobre el PIB (%)',0,100],['creixement_despeses','Creixement nominal anual de despesa (%)',-20,20]];
const catsPluri=[['salut','Salut'],['educacio','Educació'],['proteccio_social','Protecció social'],['infraestructures','Infraestructures'],['altres','Altres']];
function campPluri(id,t,v,min,max,step=.01){
    const l=node('label',t),i=document.createElement('input');
    i.id=id;i.type='number';i.value=v;i.min=min;i.max=max;i.step=step;i.required=true;l.append(i);return l;
}
async function initPluri(){
    try{
        const x=await api('/api/laboratori/exemple'),div=$('camps-pluri'),base=node('fieldset','');
        base.append(node('legend','Punt de partida comú — fictici'));
        for(const [k,t,min,max] of campsBase)base.append(campPluri('pluri-base-'+k,t,x.base[k],min,max,k==='poblacio'?1:.01));
        base.append(campPluri('pluri-anys','Horitzó (anys)',x.anys,1,15,1));div.append(base);
        const cols=node('div','');cols.className='escenaris-pluri';
        for(const a of ['a','b']){
            const f=node('fieldset','');f.append(node('legend','Escenari '+a.toUpperCase()));
            for(const [k,t,min,max] of campsHip)f.append(campPluri('pluri-'+a+'-'+k,t,x.escenaris[a][k],min,max));
            f.append(node('p','Distribució de despesa (%) — suma 100'));
            for(const [k,t] of catsPluri)f.append(campPluri('pluri-'+a+'-'+k,t,x.escenaris[a].repartiment[k],0,100));
            cols.append(f);
        }
        div.append(cols);$('calcula-pluri').disabled=false;
    }catch(e){pluriOut.textContent='No s’ha pogut preparar la simulació.';}
}
function llegeixPluri(){
    const val=id=>$(id).valueAsNumber,base=Object.fromEntries(campsBase.map(([k])=>[k,val('pluri-base-'+k)])),escenaris={};
    for(const a of ['a','b']){
        escenaris[a]=Object.fromEntries(campsHip.map(([k])=>[k,val('pluri-'+a+'-'+k)]));
        escenaris[a].repartiment=Object.fromEntries(catsPluri.map(([k])=>[k,val('pluri-'+a+'-'+k)]));
    }
    return {base,anys:val('pluri-anys'),escenaris};
}
function taulaPluri(nom,caps,files){
    const wrap=node('div','');wrap.className='taula-pluri';wrap.tabIndex=0;wrap.setAttribute('role','region');wrap.setAttribute('aria-label',nom+' — taula desplaçable');
    const table=node('table',''),head=node('thead',''),tr=node('tr','');
    const caption=node('caption',nom);caption.className='nom-accessible';table.append(caption);
    for(const c of caps){const th=node('th',c);th.scope='col';tr.append(th);}
    head.append(tr);table.append(head);
    const body=node('tbody','');for(const f of files){const row=node('tr','');for(const [i,c] of f.entries()){const cell=node(i===0?'th':'td',c);if(i===0)cell.scope='row';row.append(cell);}body.append(row);}
    table.append(body);wrap.append(table);return wrap;
}
function mostraPluri(r){
    const fmt=new Intl.NumberFormat('ca-ES',{maximumFractionDigits:2}),f=v=>fmt.format(Number(v));
    pluriOut.replaceChildren(node('h3','Resultat fictici'),node('p',r.avis));
    const a=r.resultats.a,b=r.resultats.b,af=a[a.length-1],bf=b[b.length-1],d=r.diferencia_final_b_menys_a;
    const met=[['pib_meur','PIB (M€)'],['poblacio','Població'],['ingressos_meur','Ingressos (M€)'],['despeses_meur','Despeses (M€)'],['saldo_meur','Saldo (M€)'],['saldo_pib_pct','Saldo / PIB (%) — diferència en punts'],['saldo_acumulat_meur','Saldo acumulat (M€)'],['pib_per_habitant_eur','PIB per habitant (€)'],['despesa_per_habitant_eur','Despesa per habitant (€)']];
    pluriOut.append(node('h4','Comparació al final de l’horitzó'),taulaPluri('Comparació al final de l’horitzó',['Indicador','A','B','B − A'],met.map(([k,t])=>[t,f(af[k]),f(bf[k]),f(d[k])])),node('h4','Evolució del saldo anual (M€)'),taulaPluri('Evolució del saldo anual (M€)',['Any','A','B'],a.map((x,i)=>[x.any,f(x.saldo_meur),f(b[i].saldo_meur)])),node('h4','Assignació final de la despesa (M€)'),taulaPluri('Assignació final de la despesa (M€)',['Àmbit','A','B'],catsPluri.map(([k,t])=>[t,f(af.assignacio_meur[k]),f(bf.assignacio_meur[k])])),node('p','SHA-256 de les hipòtesis i el mètode: '+r.sha256_hipotesis));
}
$('form-pluri').addEventListener('input',()=>{darrerPluri=null;exportaPluri.disabled=true;});
$('form-pluri').addEventListener('submit',async e=>{
    e.preventDefault();darrerPluri=null;exportaPluri.disabled=true;$('calcula-pluri').disabled=true;
    const x=llegeixPluri(),sig=JSON.stringify(x);pluriOut.textContent='Calculant els escenaris...';
    try{const r=await api('/api/laboratori/simula',x);if(sig!==JSON.stringify(llegeixPluri())){pluriOut.textContent='Hipòtesis modificades; torna a calcular.';return;}mostraPluri(r);darrerPluri=r;exportaPluri.disabled=false;}
    catch(e){pluriOut.textContent=e.message;}finally{$('calcula-pluri').disabled=false;}
});
exportaPluri.addEventListener('click',()=>{
    if(!darrerPluri)return;
    const url=URL.createObjectURL(new Blob([JSON.stringify(darrerPluri,null,2)],{type:'application/json'}));
    const a=document.createElement('a');a.href=url;a.download='sobirania-escenaris-ficticis.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
});
initPluri();

let darrerFiscal=null;
const fiscalOut=$('resultat-fiscal'),fiscalExport=$('exporta-fiscal');
const fiscalBase=[['pib','PIB inicial (M€)',100,10000000],['despesa_primaria','Despesa primària inicial (M€)',0,10000000],['deute','Deute inicial (M€)',0,10000000],['reserves','Reserves inicials (M€)',0,10000000]];
const fiscalHip=[['creixement_real','Creixement anual real del PIB (%)',-20,20],['inflacio','Inflació anual (deflactor simplificat, %)',-5,20],['creixement_despesa_real','Creixement real de despesa primària (%)',-20,20],['ingressos_pib','Ingressos / PIB nominal (%)',0,100],['interes','Tipus anual sobre el deute inicial (%)',0,25]];
async function initFiscal(){
    try{
        const x=await api('/api/laboratori/fiscal/exemple'),div=$('camps-fiscal'),b=node('fieldset','');
        b.append(node('legend','Punt de partida fictici'));
        for(const [k,t,min,max] of fiscalBase)b.append(campPluri('fiscal-base-'+k,t,x.base[k],min,max));
        b.append(campPluri('fiscal-anys','Horitzó (anys)',x.anys,1,15,1));div.append(b);
        const cols=node('div','');cols.className='escenaris-pluri';
        for(const a of ['a','b']){
            const f=node('fieldset','');f.append(node('legend','Escenari '+a.toUpperCase()));
            for(const [k,t,min,max] of fiscalHip)f.append(campPluri('fiscal-'+a+'-'+k,t,x.escenaris[a][k],min,max));
            cols.append(f);
        }
        div.append(cols);$('calcula-fiscal').disabled=false;
    }catch(e){fiscalOut.textContent='No s’ha pogut preparar la simulació fiscal.';}
}
function llegeixFiscal(){
    const val=id=>$(id).valueAsNumber;
    return {base:Object.fromEntries(fiscalBase.map(([k])=>[k,val('fiscal-base-'+k)])),
        anys:val('fiscal-anys'),escenaris:Object.fromEntries(['a','b'].map(a=>[a,Object.fromEntries(fiscalHip.map(([k])=>[k,val('fiscal-'+a+'-'+k)]))]))};
}
function mostraFiscal(r){
    const fmt=new Intl.NumberFormat('ca-ES',{maximumFractionDigits:2}),f=v=>v===null?'—':fmt.format(Number(v));
    const a=r.resultats.a,b=r.resultats.b,af=a.at(-1),bf=b.at(-1),d=r.diferencia_final_b_menys_a;
    const m=[['pib_nominal_meur','PIB nominal (M€)'],['pib_real_meur','PIB real (M€ de l’any zero)'],['deute_meur','Deute (M€)'],['reserves_meur','Reserves (M€)'],['deute_pib_pct','Deute / PIB (%) — diferència en punts'],['interessos_meur','Interessos (M€)'],['saldo_primari_meur','Saldo primari (M€)'],['saldo_meur','Saldo total (M€)'],['despesa_primaria_real_meur','Despesa primària real (M€)']];
    fiscalOut.replaceChildren(node('h3','Resultat fictici'),node('p',r.avis),
        taulaPluri('Indicadors fiscals finals',['Indicador final','A','B','B − A'],m.map(([k,t])=>[t,f(af[k]),f(bf[k]),f(d[k])])),
        node('h4','Trajectòria del deute / PIB (%)'),taulaPluri('Trajectòria del deute / PIB (%)',['Any','A','B'],a.map((x,i)=>[x.any,f(x.deute_pib_pct),f(b[i].deute_pib_pct)])));
    for(const k of ['a','b']){
        fiscalOut.append(node('h4','Sensibilitat — escenari '+k.toUpperCase()),node('p','Canvi d’un sol paràmetre en ±1 punt percentual. Diferències respecte del cas central, no probabilitats.'),
            taulaPluri('Sensibilitat fiscal — escenari '+k.toUpperCase(),['Paràmetre','Canvi (pp)','Deute (M€)','Deute/PIB (pp)','Saldo (M€)'],r.sensibilitat[k].map(t=>[fiscalHip.find(p=>p[0]===t.parametre)[1],f(t.canvi_pp),...(t.diferencies?[f(t.diferencies.deute_meur),f(t.diferencies.deute_pib_pct),f(t.diferencies.saldo_meur)]:['Fora de rang','—','—'])])));
    }
    fiscalOut.append(node('p','SHA-256 del mètode i les hipòtesis: '+r.sha256_hipotesis));
}
$('form-fiscal').addEventListener('input',()=>{darrerFiscal=null;fiscalExport.disabled=true;});
$('form-fiscal').addEventListener('submit',async e=>{
    e.preventDefault();darrerFiscal=null;fiscalExport.disabled=true;$('calcula-fiscal').disabled=true;
    const x=llegeixFiscal(),sig=JSON.stringify(x);fiscalOut.textContent='Calculant els escenaris...';
    try{const r=await api('/api/laboratori/fiscal/simula',x);if(sig!==JSON.stringify(llegeixFiscal())){fiscalOut.textContent='Hipòtesis modificades; torna a calcular.';return;}mostraFiscal(r);darrerFiscal=r;fiscalExport.disabled=false;}
    catch(e){fiscalOut.textContent=e.message;}finally{$('calcula-fiscal').disabled=false;}
});
fiscalExport.addEventListener('click',()=>{
    if(!darrerFiscal)return;
    const url=URL.createObjectURL(new Blob([JSON.stringify(darrerFiscal,null,2)],{type:'application/json'}));
    const a=document.createElement('a');a.href=url;a.download='sobirania-fiscal-fictici.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
});
initFiscal();

let darrerDemo=null;
const demoOut=$('resultat-demo'),demoExport=$('exporta-demo');
const grupsDemo=[['0_14','0–14 anys'],['15_64','15–64 anys'],['65_79','65–79 anys'],['80_mes','80 anys o més']];
async function initDemo(){
    try{
        const x=await api('/api/laboratori/demografia/exemple'),div=$('camps-demo'),b=node('fieldset','');
        b.append(node('legend','Població inicial fictícia'));
        for(const [k,t] of grupsDemo)b.append(campPluri('demo-base-'+k,t,x.base[k],0,100000000,1));
        b.append(campPluri('demo-anys','Horitzó (anys)',x.anys,1,30,1));div.append(b);
        const cols=node('div','');cols.className='escenaris-pluri';
        for(const a of ['a','b']){
            const f=node('fieldset',''),h=x.escenaris[a];
            f.append(node('legend','Escenari '+a.toUpperCase()),campPluri('demo-'+a+'-natalitat','Natalitat bruta (‰ de població)',h.natalitat_mil,0,100));
            f.append(node('h4','Mortalitat anual (‰ del grup)'));
            for(const [k,t] of grupsDemo)f.append(campPluri('demo-'+a+'-morts-'+k,t,h.mortalitat_mil[k],0,1000));
            f.append(node('h4','Migració neta anual (persones)'));
            for(const [k,t] of grupsDemo)f.append(campPluri('demo-'+a+'-migracio-'+k,t,h.migracio_neta[k],-1000000,1000000,1));
            cols.append(f);
        }
        div.append(cols);$('calcula-demo').disabled=false;
    }catch(e){demoOut.textContent='No s’ha pogut preparar la simulació demogràfica.';}
}
function llegeixDemo(){
    const val=id=>$(id).valueAsNumber,escenaris={};
    for(const a of ['a','b'])escenaris[a]={
        natalitat_mil:val('demo-'+a+'-natalitat'),
        mortalitat_mil:Object.fromEntries(grupsDemo.map(([k])=>[k,val('demo-'+a+'-morts-'+k)])),
        migracio_neta:Object.fromEntries(grupsDemo.map(([k])=>[k,val('demo-'+a+'-migracio-'+k)]))};
    return {base:Object.fromEntries(grupsDemo.map(([k])=>[k,val('demo-base-'+k)])),anys:val('demo-anys'),escenaris};
}
function mostraDemo(r){
    const fmt=new Intl.NumberFormat('ca-ES',{maximumFractionDigits:2}),f=v=>v===null?'No definida':fmt.format(Number(v));
    const a=r.resultats.a,b=r.resultats.b,af=a.at(-1),bf=b.at(-1),d=r.diferencia_final_b_menys_a;
    const m=[['poblacio_total','Població total'],['percentatge_65_mes','Població de 65+ (%)'],['percentatge_80_mes','Població de 80+ (%)'],['dependencia_jove','Dependència jove (per 100 de 15–64)'],['dependencia_gran','Dependència gran (per 100 de 15–64)'],['dependencia_total','Dependència total (per 100 de 15–64)']];
    demoOut.replaceChildren(node('h3','Resultat fictici'),node('p',r.avis),
        taulaPluri('Indicadors demogràfics finals',['Indicador final','A','B','B − A'],m.map(([k,t])=>[t,f(af[k]),f(bf[k]),f(d[k])])),
        node('h4','Estructura final per edats'),taulaPluri('Estructura final per edats',['Grup','A','B','B − A'],grupsDemo.map(([k,t])=>[t,f(af.grups[k]),f(bf.grups[k]),f(d.grups[k])])),
        node('h4','Trajectòria de població'),taulaPluri('Trajectòria de població',['Any','A','B'],a.map((x,i)=>[x.any,f(x.poblacio_total),f(b[i].poblacio_total)])));
    for(const k of ['a','b'])demoOut.append(node('h4','Moviment anual — escenari '+k.toUpperCase()),taulaPluri('Moviment anual — escenari '+k.toUpperCase(),['Any','Naixements','Defuncions','Migració neta','Canvi total'],r.resultats[k].slice(1).map(x=>[x.any,f(x.nascuts),f(x.defuncions),f(x.migracio_neta),f(x.canvi_total)])));
    demoOut.append(node('p','Diferències de percentatges i ràtios en punts. SHA-256 del mètode i les hipòtesis: '+r.sha256_hipotesis));
}
$('form-demo').addEventListener('input',()=>{darrerDemo=null;demoExport.disabled=true;});
$('form-demo').addEventListener('submit',async e=>{
    e.preventDefault();darrerDemo=null;demoExport.disabled=true;$('calcula-demo').disabled=true;
    const x=llegeixDemo(),sig=JSON.stringify(x);demoOut.textContent='Calculant els escenaris...';
    try{const r=await api('/api/laboratori/demografia/simula',x);if(sig!==JSON.stringify(llegeixDemo())){demoOut.textContent='Hipòtesis modificades; torna a calcular.';return;}mostraDemo(r);darrerDemo=r;demoExport.disabled=false;}
    catch(e){demoOut.textContent=e.message;}finally{$('calcula-demo').disabled=false;}
});
demoExport.addEventListener('click',()=>{
    if(!darrerDemo)return;
    const url=URL.createObjectURL(new Blob([JSON.stringify(darrerDemo,null,2)],{type:'application/json'}));
    const a=document.createElement('a');a.href=url;a.download='sobirania-demografia-ficticia.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
});
initDemo();

let darrerIntegrat=null;
const intOut=$('resultat-integrat'),intExport=$('exporta-integrat'),intCalc=$('calcula-integrat');
async function initIntegrat(){
    try{
        const x=await api('/api/laboratori/integrat/exemple'),div=$('camps-integrat');
        div.append(campPluri('int-anys','Horitzó comú (anys)',x.fiscal.anys,1,15,1));
        const f=node('fieldset','');f.append(node('legend','Costos reals anuals hipotètics (€ per persona)'));
        for(const [k,t] of grupsDemo)f.append(campPluri('int-salut-'+k,'Salut: '+t,x.serveis.salut_eur_per_grup[k],0,100000));
        f.append(campPluri('int-educacio','Educació: 0–14 anys',x.serveis.educacio_eur_per_jove,0,100000),
                 campPluri('int-proteccio','Protecció social: 65 anys o més',x.serveis.proteccio_eur_per_gran,0,100000));
        div.append(f);intCalc.disabled=false;
    }catch(e){intOut.textContent='No s’ha pogut preparar el model integrat.';}
}
function llegeixIntegrat(){
    const val=id=>$(id).valueAsNumber,anys=val('int-anys'),demografia=llegeixDemo(),fiscal=llegeixFiscal();
    demografia.anys=anys;fiscal.anys=anys;
    return {demografia,fiscal,serveis:{salut_eur_per_grup:Object.fromEntries(grupsDemo.map(([k])=>[k,val('int-salut-'+k)])),
        educacio_eur_per_jove:val('int-educacio'),proteccio_eur_per_gran:val('int-proteccio')}};
}
function mostraIntegrat(r){
    const fmt=new Intl.NumberFormat('ca-ES',{maximumFractionDigits:2}),f=v=>v===null?'No definida':fmt.format(Number(v));
    const a=r.resultats.a,b=r.resultats.b,af=a.at(-1),bf=b.at(-1);
    const val=(t,x,y)=>[t,f(x),f(y),x===null||y===null?'—':f(Number(y)-Number(x))];
    intOut.replaceChildren(node('h3','Resultat fictici'),node('p',r.avis),
        node('p','Altres despeses primàries inicials: '+f(r.altres_despeses_inicials_meur)+' M€'),
        taulaPluri('Indicadors finals del model integrat',['Indicador final','A','B','B − A'],[
            val('Població',af.demografia.poblacio_total,bf.demografia.poblacio_total),
            ...[['salut','Salut'],['educacio','Educació'],['proteccio_social','Protecció social']].map(([k,t])=>val(t+' (M€ reals)',af.serveis.costos_serveis_reals_meur[k],bf.serveis.costos_serveis_reals_meur[k])),
            val('Altres despeses (M€ reals)',af.serveis.altres_despeses_reals_meur,bf.serveis.altres_despeses_reals_meur),
            ...[['despesa_primaria_real_meur','Despesa primària (M€ reals)'],['saldo_meur','Saldo (M€ nominals)'],['deute_meur','Deute (M€ nominals)'],['deute_pib_pct','Deute/PIB (%) — diferència en punts']].map(([k,t])=>val(t,af.fiscal[k],bf.fiscal[k]))]),
        node('h4','Trajectòria anual de despesa primària real (M€)'),
        taulaPluri('Trajectòria anual de despesa primària real (M€)',['Any','A','B'],a.map((x,i)=>[x.any,f(x.fiscal.despesa_primaria_real_meur),f(b[i].fiscal.despesa_primaria_real_meur)])),
        node('p','SHA-256 del mètode i les hipòtesis: '+r.sha256_hipotesis));
}
function invalidaIntegrat(){darrerIntegrat=null;intExport.disabled=true;}
for(const id of ['form-fiscal','form-demo','form-integrat'])$(id).addEventListener('input',invalidaIntegrat);
$('form-integrat').addEventListener('submit',async e=>{
    e.preventDefault();invalidaIntegrat();intCalc.disabled=true;
    try{
        if(!document.getElementById('demo-anys')||!document.getElementById('fiscal-anys'))throw Error('Cal carregar els formularis fiscal i demogràfic.');
        const x=llegeixIntegrat(),sig=JSON.stringify(x);intOut.textContent='Calculant els escenaris integrats...';
        const r=await api('/api/laboratori/integrat/simula',x);
        if(sig!==JSON.stringify(llegeixIntegrat())){intOut.textContent='Hipòtesis modificades; torna a calcular.';return;}
        mostraIntegrat(r);darrerIntegrat=r;intExport.disabled=false;
    }catch(e){intOut.textContent=e.message;}finally{intCalc.disabled=false;}
});
intExport.addEventListener('click',()=>{
    if(!darrerIntegrat)return;
    const url=URL.createObjectURL(new Blob([JSON.stringify(darrerIntegrat,null,2)],{type:'application/json'}));
    const a=document.createElement('a');a.href=url;a.download='sobirania-integrat-fictici.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
});
initIntegrat();

(async ()=>{
    const out=$('estat-guardian');
    try{
        const s=await api('/api/guardian/estat');
        out.textContent=s.catala_estricte_configurat?'Control lingüístic estricte configurat: escriu almenys quatre paraules en català. Si no es pot verificar la llengua, no s’executa la consulta.':'Mode local: el control lingüístic estricte documental no està activat.';
    }catch(e){out.textContent='No s’ha pogut comprovar el control lingüístic.';}
})();

(async ()=>{
    try{const x=await api('/api/coneixement/estat');$('estat-revisat').textContent=x.fitxes_revisades+' fitxes revisades. '+x.avis;}
    catch(e){$('estat-revisat').textContent='No s’ha pogut verificar el corpus revisat.';}
})();
$('form-revisat').addEventListener('submit',async e=>{
    e.preventDefault();
    const out=$('resultat-revisat');out.textContent='Consultant les fitxes revisades...';
    try{
        const r=await api('/api/coneixement/cerca',{pregunta:$('pregunta-revisat').value,modul:$('modul-revisat').value});
        out.replaceChildren(node('p',r.resposta));
        for(const f of r.fitxes){
            const a=node('article','');a.className='result';
            a.append(node('h3',f.titol),node('p',f.text),link({titol:'Llei '+f.norma+' · article '+f.article,url:f.url}),node('p','Revisió: '+f.revisio+' · Vigència no certificada'));
            out.append(a);
        }
        out.append(node('p',r.avis));
    }catch(e){out.textContent=e.message;}
});

(async ()=>{
    const out=$('resultat-guia');
    try{
        const r=await api('/api/coneixement/guia');
        for(const p of r.preguntes){const o=node('option',p.pregunta);o.value=p.id;$('pregunta-guia').append(o);}
        $('boto-guia').disabled=false;
    }catch(e){out.textContent='No s’ha pogut verificar la guia documental.';}
})();
$('pregunta-guia').addEventListener('change',()=>{$('resultat-guia').replaceChildren();});
$('form-guia').addEventListener('submit',async e=>{
    e.preventDefault();
    const out=$('resultat-guia'),id=$('pregunta-guia').value;
    $('boto-guia').disabled=true;out.textContent='Consultant la guia...';
    try{
        const r=await api('/api/coneixement/guia/respon',{id});
        if(id!==$('pregunta-guia').value)return;
        if(r.codi==='fragment_revisat'){
            out.replaceChildren(node('h3',r.pregunta),node('p',r.resposta),link({titol:'Llei '+r.font.norma+' · article '+r.font.article,url:r.font.url}),node('p','Revisió: '+r.font.revisio+' · Vigència no certificada'));
        }else out.replaceChildren(node('p','No hi ha cobertura documental per a aquesta selecció.'));
        out.append(node('p',r.avis));
    }catch(e){out.textContent=e.message;}finally{$('boto-guia').disabled=false;}
});

(async ()=>{
    const out=$('estat-edicio');
    try{
        const r=await api('/api/coneixement/manifest');
        out.textContent='Edició documental '+r.edicio+' · Integritat interna verificada · '+r.fitxes+' fitxes i '+r.preguntes+' preguntes. SHA-256: '+r.sha256_manifest+'. '+r.avis;
    }catch(e){out.textContent='No s’ha pogut verificar l’edició documental.';}
})();

let darrerExpedient=null,darrersResultatsExp=null,ocupatExp=false;
const outExp=$('resultat-expedient'),fitxerExp=$('fitxer-expedient');
function estatExp(){
    $('exporta-expedient').disabled=ocupatExp||!darrerExpedient;
    $('exporta-resultats-exp').disabled=ocupatExp||!darrersResultatsExp;
    $('verifica-expedient').disabled=ocupatExp||!fitxerExp.files.length;
    $('crea-expedient').disabled=ocupatExp;
}
function iniciaExp(){ocupatExp=true;darrerExpedient=null;darrersResultatsExp=null;estatExp();}
function baixaExp(x,nom){
    const u=URL.createObjectURL(new Blob([JSON.stringify(x,null,2)],{type:'application/json'}));
    const a=document.createElement('a');a.href=u;a.download=nom;a.click();URL.revokeObjectURL(u);
}
$('exporta-expedient').addEventListener('click',()=>{if(darrerExpedient)baixaExp(darrerExpedient,'sobirania-expedient.json');});
$('exporta-resultats-exp').addEventListener('click',()=>{if(darrersResultatsExp)baixaExp(darrersResultatsExp,'sobirania-resultats-recalculats.json');});
fitxerExp.addEventListener('change',estatExp);
(async ()=>{
    try{
        for(const p of (await api('/api/coneixement/guia')).preguntes){
            const o=node('option',p.pregunta);o.value=p.id;$('exp-pregunta').append(o);
        }
    }catch(e){outExp.textContent='Referències documentals no disponibles.';}
    estatExp();
})();
$('form-expedient').addEventListener('submit',async e=>{
    e.preventDefault();if(ocupatExp)return;
    iniciaExp();outExp.textContent='Recalculant els models seleccionats...';
    try{
        const lectors={plurianual:llegeixPluri,fiscal:llegeixFiscal,demografia:llegeixDemo,integrat:llegeixIntegrat};
        const models=Array.from($('form-expedient').querySelectorAll('input:checked'),i=>({id:i.value,peticio:lectors[i.value]()}));
        const p=$('exp-pregunta').value;
        const r=await api('/api/expedients/crea',{models,preguntes:p?[p]:[]});
        darrerExpedient=r.expedient;darrersResultatsExp=r.resultats;
        outExp.replaceChildren(node('h3','Expedient calculat'),node('p',r.expedient.models.length+' models · Edició documental '+r.expedient.documentacio.edicio),node('p','SHA-256: '+r.expedient.sha256_expedient),node('p',r.avis));
    }catch(e){outExp.textContent='No s’ha pogut crear l’expedient. Revisa els formularis i la selecció.';}
    finally{ocupatExp=false;estatExp();}
});
$('verifica-expedient').addEventListener('click',async ()=>{
    if(ocupatExp||!fitxerExp.files.length)return;
    const f=fitxerExp.files[0];iniciaExp();outExp.textContent='Verificant l’expedient...';
    try{
        if(f.size<1||f.size>8192)throw Error('Mida incorrecta.');
        const resp=await fetch('/api/expedients/verifica',{method:'POST',headers:{'Content-Type':'application/json'},body:f});
        const r=await resp.json();if(!resp.ok)throw Error('Expedient no vàlid.');
        const labels={coincident:'Referències documentals coincidents',edicio_diferent:'Edició documental diferent; no es verifica la referència històrica',referencies_discrepants:'Referències documentals discrepants'};
        outExp.replaceChildren(node('h3',r.resultats_reproduits?'Resultats reproduïts':'Resultats discrepants'),node('p',labels[r.documentacio]||'Estat documental desconegut'));
        for(const m of r.models)outExp.append(node('p',m.id+' · '+(m.coincident?'Coincident':'Discrepant')));
        outExp.append(node('p',r.avis));darrersResultatsExp=r.resultats;
    }catch(e){outExp.textContent='Expedient no vàlid o no verificable.';}
    finally{ocupatExp=false;estatExp();}
});
