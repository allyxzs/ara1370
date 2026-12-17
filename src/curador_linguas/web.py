"""Trilingual page for ARA 1370 (EN default, PT, ES): linguistic showcase shelves."""
import json

I18N = {
    "en": {
        "title": "Curator of Indigenous Languages",
        "subtitle": "A private showcase shelf for collection metadata you supply. It never invents words or facts about any language or people — labels stay exactly as provided by the community.",
        "ready": "Ready for public showcase", "on_hold": "On hold",
        "restricted": "Restricted / community-only — never public",
        "items": "Items", "avg": "Avg. metadata completeness",
        "shelf_ready": "Public showcase shelf", "shelf_hold": "On-hold shelf",
        "shelf_restricted": "Closed shelf (not for display)",
        "completeness": "metadata", "review_yes": "community review: yes",
        "review_no": "community review: no",
        "access_not_public": "access is not public",
        "authorization_not_documented": "authorization not documented",
        "community_review_missing": "community review missing",
        "metadata_below_70": "metadata completeness below 70%",
        "try": "Curate your collection metadata",
        "tryhint": "Paste JSON like the example ({\"items\":[...]}) with metadata only — no vocabulary needed — and curate locally.",
        "run": "Curate", "ok": "Shelves updated.", "err": "Invalid JSON or items.",
        "fictional": "Demo data: fictional collections only; no real language or people are represented.",
        "limits": "Honest limits: this tool does not replace the governance or consent of the holder communities. Authorization and access are declared by you and are not verified here. Restricted or community-only material must never be exposed publicly. When in doubt, do not publish — ask the community.",
    },
    "pt": {
        "title": "Curador de Línguas Originárias",
        "subtitle": "Uma vitrine privada para metadados de acervo fornecidos por você. Nunca inventa palavras ou fatos sobre nenhuma língua ou povo — os rótulos ficam exatamente como fornecidos pela comunidade.",
        "ready": "Pronto para vitrine pública", "on_hold": "Em espera",
        "restricted": "Restrito / só comunidade — nunca público",
        "items": "Itens", "avg": "Completude média de metadados",
        "shelf_ready": "Prateleira da vitrine pública", "shelf_hold": "Prateleira em espera",
        "shelf_restricted": "Prateleira fechada (sem exibição)",
        "completeness": "metadados", "review_yes": "revisão comunitária: sim",
        "review_no": "revisão comunitária: não",
        "access_not_public": "acesso não é público",
        "authorization_not_documented": "autorização não documentada",
        "community_review_missing": "revisão comunitária ausente",
        "metadata_below_70": "completude de metadados abaixo de 70%",
        "try": "Faça a curadoria dos metadados do seu acervo",
        "tryhint": "Cole JSON como o exemplo ({\"items\":[...]}) só com metadados — sem vocabulário — e faça a curadoria localmente.",
        "run": "Curadoria", "ok": "Prateleiras atualizadas.", "err": "JSON ou itens inválidos.",
        "fictional": "Dados da demo: coleções fictícias apenas; nenhuma língua ou povo real é representado.",
        "limits": "Limites honestos: esta ferramenta não substitui a governança nem o consentimento das comunidades detentoras. Autorização e acesso são declarados por você e não são verificados aqui. Material restrito ou só da comunidade nunca deve ser exposto publicamente. Em dúvida, não publique — consulte a comunidade.",
    },
    "es": {
        "title": "Curador de Lenguas Originarias",
        "subtitle": "Una vitrina privada para metadatos de colecciones que tú aportas. Nunca inventa palabras ni hechos sobre ninguna lengua o pueblo: las etiquetas quedan exactamente como las proporcionó la comunidad.",
        "ready": "Listo para vitrina pública", "on_hold": "En espera",
        "restricted": "Restringido / solo comunidad — nunca público",
        "items": "Elementos", "avg": "Completitud media de metadatos",
        "shelf_ready": "Estante de la vitrina pública", "shelf_hold": "Estante en espera",
        "shelf_restricted": "Estante cerrado (sin exhibición)",
        "completeness": "metadatos", "review_yes": "revisión comunitaria: sí",
        "review_no": "revisión comunitaria: no",
        "access_not_public": "el acceso no es público",
        "authorization_not_documented": "autorización no documentada",
        "community_review_missing": "falta la revisión comunitaria",
        "metadata_below_70": "completitud de metadatos por debajo del 70%",
        "try": "Curaduría de los metadatos de tu colección",
        "tryhint": "Pega JSON como el ejemplo ({\"items\":[...]}) solo con metadatos — sin vocabulario — y haz la curaduría localmente.",
        "run": "Hacer curaduría", "ok": "Estantes actualizados.", "err": "JSON o elementos no válidos.",
        "fictional": "Datos de la demo: solo colecciones ficticias; no se representa ninguna lengua ni pueblo real.",
        "limits": "Límites honestos: esta herramienta no sustituye la gobernanza ni el consentimiento de las comunidades titulares. La autorización y el acceso los declaras tú y no se verifican aquí. El material restringido o solo comunitario nunca debe exponerse públicamente. Ante la duda, no publiques: consulta a la comunidad.",
    },
}

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1370 — Curator of Indigenous Languages</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#14532d,transparent),radial-gradient(820px 520px at 112% 112%,#052e22,transparent),#03120a;color:#ecfdf5}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#d1fae5;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#a3e635,#34d399);color:#052e16}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#a7d7c0;max-width:780px;line-height:1.55}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin:22px 0}
.kpi{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:22px;padding:18px;backdrop-filter:blur(14px)}
.kpi b{font-size:36px;display:block}.kpi span{color:#a7d7c0;font-size:12px;text-transform:uppercase;letter-spacing:.07em}
.kpi.ready b{color:#a3e635}.kpi.hold b{color:#fbbf24}.kpi.closed b{color:#f87171}
.shelf{margin-top:18px;background:linear-gradient(180deg,rgba(255,255,255,.08),rgba(255,255,255,.03));border:1px solid rgba(255,255,255,.15);border-radius:26px;padding:20px 20px 14px;backdrop-filter:blur(14px)}
.shelf h2{margin:0 0 14px;font-size:20px;display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.dot{width:12px;height:12px;border-radius:50%;display:inline-block}
.boxes{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}
.box{background:rgba(3,25,15,.72);border:1px solid rgba(255,255,255,.13);border-radius:18px;padding:16px;box-shadow:inset 0 1px 0 rgba(255,255,255,.12)}
.box strong{display:block;font-size:17px;margin-bottom:6px;overflow-wrap:anywhere}
.box small{color:#a7d7c0;line-height:1.5;display:block;overflow-wrap:anywhere}
.bar{height:9px;border-radius:99px;background:rgba(255,255,255,.12);margin:12px 0 6px;overflow:hidden}
.bar i{display:block;height:100%;background:linear-gradient(90deg,#a3e635,#34d399)}
.reasons{color:#fcd34d;font-size:13px;line-height:1.5;margin-top:8px}
.plank{height:12px;border-radius:6px;margin-top:16px;background:linear-gradient(90deg,#3f2a16,#7c4a21,#3f2a16);box-shadow:0 10px 22px rgba(0,0,0,.45)}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#02100a;color:#ecfdf5;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#a3e635,#34d399);color:#052e16;cursor:pointer;margin-top:12px}
.note{color:#93c5ab;font-size:14px;line-height:1.6;margin-top:16px}
.card{margin-top:18px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1370 · 127.0.0.1:13700</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="kpis">
<div class="kpi"><span data-i18n="items"></span><b id="k-count">–</b></div>
<div class="kpi ready"><span data-i18n="ready"></span><b id="k-ready">–</b></div>
<div class="kpi hold"><span data-i18n="on_hold"></span><b id="k-hold">–</b></div>
<div class="kpi closed"><span data-i18n="restricted"></span><b id="k-closed">–</b></div>
<div class="kpi"><span data-i18n="avg"></span><b id="k-avg">–</b></div></div>
<p class="note" data-i18n="fictional"></p>
<section class="shelf"><h2><i class="dot" style="background:#a3e635"></i><span data-i18n="shelf_ready"></span></h2><div class="boxes" id="shelf-ready"></div><div class="plank"></div></section>
<section class="shelf"><h2><i class="dot" style="background:#fbbf24"></i><span data-i18n="shelf_hold"></span></h2><div class="boxes" id="shelf-hold"></div><div class="plank"></div></section>
<section class="shelf"><h2><i class="dot" style="background:#f87171"></i><span data-i18n="shelf_restricted"></span></h2><div class="boxes" id="shelf-closed"></div><div class="plank"></div></section>
<section class="card"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="run"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N=__I18N__;
let lang=localStorage.getItem("ara1370-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function box(it){const t=I18N[lang];
 return '<article class="box"><strong>'+esc(it.title)+'</strong><small>'+esc(it.language_label)+'</small>'
 +'<small>'+esc(it.format||"")+' · '+esc(it.access)+' · '+esc(it.authorization)+'</small>'
 +'<div class="bar"><i style="width:'+it.completeness_pct+'%"></i></div>'
 +'<small>'+t.completeness+' '+it.completeness_pct+'% · '+(it.community_review?t.review_yes:t.review_no)+'</small>'
 +(it.reasons.length?'<div class="reasons">'+it.reasons.map(r=>esc(t[r]||r)).join(" · ")+'</div>':"")+'</article>';}
function render(){if(!data)return;const d=data;
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-ready").textContent=d.by_state.ready;
 document.getElementById("k-hold").textContent=d.by_state.on_hold;
 document.getElementById("k-closed").textContent=d.by_state.restricted;
 document.getElementById("k-avg").textContent=d.average_completeness_pct+"%";
 document.getElementById("shelf-ready").innerHTML=d.items.filter(i=>i.state==="ready").map(box).join("");
 document.getElementById("shelf-hold").innerHTML=d.items.filter(i=>i.state==="on_hold").map(box).join("");
 document.getElementById("shelf-closed").innerHTML=d.items.filter(i=>i.state==="restricted").map(box).join("");}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 render();}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1370-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/curate",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
document.getElementById("input").value=JSON.stringify({items:[{id:"fic-x",title:"Fictional collection X",language_label:"language name as provided by the community (placeholder)",authorization:"documented",provenance:"Fictional provenance note X",access:"public",format:"audio (fictional)",metadata_fields_done:8,metadata_fields_total:10,community_review:true}]},null,2);
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
apply();
</script></body></html>
""".replace("__I18N__", json.dumps(I18N, ensure_ascii=False))
