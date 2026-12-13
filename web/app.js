'use strict';
const $=id=>document.getElementById(id);let modul='ciutadania';
function node(tag,text){const n=document.createElement(tag);n.textContent=text;return n;}
function link(f){const a=node('a',f.titol);a.href=f.url;a.target='_blank';a.rel='noopener noreferrer';return a;}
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
        if(p.referencies.length){
            a.append(node('h4','Referències catalogades — no ingerides'));
            const ul=node('ul','');
            for(const f of p.referencies){const li=node('li','');li.append(link(f));ul.append(li);}
            a.append(ul);
        }
        outCoord.append(a);
    }
    if(r.resultats.length)outCoord.append(node('p','Perfils amb fitxes: '+r.resum.amb_fitxes+'; només directori: '+r.resum.nomes_directori+'; errors: '+r.resum.errors+'.'));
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
