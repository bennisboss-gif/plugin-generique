# -*- coding: utf-8 -*-
"""build_artifact.py - Scaffolder d'artefacts web autonomes (greffe B6).

Reproduit la mecanique des skills Anthropic web-artifacts-builder (artefact HTML
riche, EMBEDDABLE et ouvrable) + theme-factory (palette/police appliquee) sous le
standard maison « Lignee des competences ».

PRINCIPE SOUVERAIN (herite de fabrique-de-document) : un artefact LIVRABLE est
AUTONOME = UN seul fichier .html, ouvrable d'un double-clic. Deux MOTEURS :

  --engine vanilla  (DEFAUT) : JS pur, ZERO dependance, ZERO CDN. Ouvrable PARTOUT,
                    meme HORS LIGNE, meme si un antivirus bloque les CDN. C'est le
                    moteur de livraison robuste (lecon du test : le Babel-in-browser
                    + 3 CDN = lourd et fragile ; un livrable ne doit pas en dependre).

  --engine react    (OPTION) : React + Tailwind + Babel via CDN (style claude.ai,
                    web-artifacts-builder). Riche, mais EXIGE le reseau a l'ouverture
                    et une transpilation JSX au runtime. A reserver a l'embed claude.ai.

Le theme (theme-factory) est INLINE en variables CSS :root dans les deux cas ;
aucun import relatif. C'est ce qui rend l'artefact portable (mail, claude.ai, navigateur nu).

Usage :
    py -3 build_artifact.py --kind dashboard --theme maison --title "Titre" --out x.html
    py -3 build_artifact.py --kind miniapp --theme minuit --engine vanilla --out x.html
    py -3 build_artifact.py --kind landing --theme corail --engine react --out x.html
    py -3 build_artifact.py --list-themes

Le scaffolder produit un SQUELETTE peuplable, FONCTIONNEL tel quel. Le CONTENU metier
(vraies donnees, vraie logique) reste a la charge de Claude qui edite le corps. Ce
script garantit la FORME : autonomie, theme, QA-ready, identite maison. Voir SKILL.md.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.dirname(HERE)
THEMES_PATH = os.path.join(SKILL_ROOT, "themes", "themes.json")

KINDS = ("dashboard", "miniapp", "landing")
ENGINES = ("vanilla", "react")


def load_themes():
    with open(THEMES_PATH, "r", encoding="utf-8") as f:
        return json.load(f)["themes"]


def theme_to_css_vars(theme):
    """Transcrit un theme (palette + polices) en bloc :root de variables CSS."""
    c = theme["colors"]
    fts = theme["fonts"]
    lines = [
        "    --bg: %s;" % c["bg"],
        "    --surface: %s;" % c["surface"],
        "    --surface2: %s;" % c["surface2"],
        "    --text: %s;" % c["text"],
        "    --text-dim: %s;" % c["textDim"],
        "    --accent: %s;" % c["accent"],
        "    --accent2: %s;" % c["accent2"],
        "    --border: %s;" % c["border"],
        "    --st-fait: %s;" % c["statutFait"],
        "    --st-encours: %s;" % c["statutEnCours"],
        "    --st-ouvert: %s;" % c["statutOuvert"],
        "    --st-attente: %s;" % c["statutEnAttente"],
        "    --st-bloque: %s;" % c["statutBloque"],
        "    --font-display: %s;" % fts["display"],
        "    --font-body: %s;" % fts["body"],
        "    --font-mono: %s;" % fts["mono"],
    ]
    return "\n".join(lines)


def base_css():
    """CSS commun (consomme les variables :root du theme). Sobre, maison-friendly."""
    return r"""
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { background: var(--bg); color: var(--text); font-family: var(--font-body);
           -webkit-font-smoothing: antialiased; line-height: 1.5; }
    .wrap { max-width: 960px; margin: 0 auto; padding: 32px 22px 48px; }
    .eyebrow { font-family: var(--font-mono); font-size: 11px; letter-spacing: .18em;
               color: var(--accent); margin-bottom: 6px; }
    h1 { font-family: var(--font-display); font-size: 28px; font-weight: 700; }
    .head { display: flex; justify-content: space-between; align-items: flex-end;
            gap: 16px; margin-bottom: 26px; flex-wrap: wrap; }
    .badge { font-family: var(--font-mono); font-size: 12px; color: var(--text-dim);
             border: 1px solid var(--border); border-radius: 999px; padding: 6px 12px; }
    .card { background: var(--surface); border: 1px solid var(--border);
            border-radius: 14px; box-shadow: 0 8px 28px rgba(0,0,0,.18); }
    .pad { padding: 20px; }
    .kpis { display: grid; grid-template-columns: repeat(4,1fr); gap: 14px; margin-bottom: 22px; }
    .kpi { padding: 16px; }
    .kpi-label { font-size: 12px; color: var(--text-dim); }
    .kpi-val { font-family: var(--font-display); font-size: 30px; font-weight: 700; margin: 4px 0; }
    .kpi-delta { font-family: var(--font-mono); font-size: 12px; color: var(--accent2); }
    .filtres { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 14px; }
    .f { background: var(--surface2); color: var(--text-dim); border: 1px solid var(--border);
         border-radius: 999px; padding: 6px 13px; font-size: 13px; cursor: pointer;
         display: inline-flex; align-items: center; gap: 7px; font-family: var(--font-body); }
    .f.on { color: var(--text); border-color: var(--accent); }
    .dot { width: 8px; height: 8px; border-radius: 50%; display: inline-block; }
    .table { overflow: hidden; }
    .trow { display: grid; grid-template-columns: 2fr 1.2fr 1.4fr; gap: 12px; align-items: center;
            padding: 13px 18px; border-top: 1px solid var(--border); }
    .thead { border-top: none; color: var(--text-dim); font-size: 12px;
             font-family: var(--font-mono); letter-spacing: .05em; }
    .mono { font-family: var(--font-mono); font-size: 13px; }
    .pill { display: inline-flex; align-items: center; gap: 7px; border: 1px solid;
            border-radius: 999px; padding: 3px 11px; font-size: 12px; }
    .prog { display: flex; align-items: center; gap: 9px; font-family: var(--font-mono); font-size: 12px; }
    .bar { flex: 1; height: 6px; background: var(--surface2); border-radius: 999px; overflow: hidden; }
    .fill { display: block; height: 100%; background: var(--accent); }
    .vide { padding: 18px; color: var(--text-dim); font-size: 14px; }
    .row-in { display: flex; gap: 10px; margin-bottom: 14px; }
    input[type=text], .row-in input { flex: 1; background: var(--surface2); color: var(--text);
            border: 1px solid var(--border); border-radius: 10px; padding: 10px 13px;
            font-family: var(--font-body); font-size: 14px; }
    input:focus { outline: 2px solid var(--accent); outline-offset: 1px; }
    .btn { background: var(--accent); color: #08110f; border: none; border-radius: 10px;
           padding: 10px 16px; font-weight: 600; cursor: pointer; font-family: var(--font-display); }
    .btn.ghost { background: transparent; color: var(--text); border: 1px solid var(--border); }
    .liste { list-style: none; display: flex; flex-direction: column; gap: 8px; }
    .liste li { display: flex; justify-content: space-between; align-items: center;
                background: var(--surface2); border: 1px solid var(--border);
                border-radius: 10px; padding: 10px 13px; }
    .liste li label { display: flex; align-items: center; gap: 10px; cursor: pointer; }
    .liste li.done span { text-decoration: line-through; color: var(--text-dim); }
    .x { background: none; border: none; color: var(--text-dim); cursor: pointer; font-size: 16px; }
    .hero { text-align: center; padding: 40px 0 30px; }
    .hero-h { font-size: 40px; margin: 8px 0 12px; }
    .hero-p { color: var(--text-dim); max-width: 520px; margin: 0 auto 22px; font-size: 16px; }
    .cta-row { display: flex; gap: 12px; justify-content: center; }
    .feats { display: grid; grid-template-columns: repeat(3,1fr); gap: 14px; }
    .feat { padding: 20px; }
    .feat-num { font-family: var(--font-mono); color: var(--accent); font-size: 13px; }
    .feat h3 { font-family: var(--font-display); margin: 8px 0 6px; font-size: 18px; }
    .feat p { color: var(--text-dim); font-size: 14px; }
    .foot { margin-top: 30px; text-align: center; color: var(--text-dim);
            font-family: var(--font-mono); font-size: 11px; }
    @media (max-width: 720px){
      .kpis, .feats { grid-template-columns: 1fr 1fr; }
      .trow { grid-template-columns: 1.6fr 1fr; }
      .trow > :last-child { display: none; }
    }
"""


# ============================================================================
# MOTEUR VANILLA (defaut) : JS pur, zero dependance, ouvrable hors ligne.
# Les corps construisent le DOM a la main. Le shell fournit el()/clear() utilitaires.
# ============================================================================

VANILLA_SHELL_PRE = r"""
  var TITRE = __TITRE__;
  // utilitaire de creation DOM (zero dependance)
  function el(tag, attrs, children){
    var n = document.createElement(tag);
    attrs = attrs || {};
    for (var k in attrs){
      if (k === 'style' && typeof attrs[k] === 'object'){ for (var s in attrs[k]) n.style[s] = attrs[k][s]; }
      else if (k === 'class') n.className = attrs[k];
      else if (k === 'text') n.textContent = attrs[k];
      else if (k.slice(0,2) === 'on') n.addEventListener(k.slice(2).toLowerCase(), attrs[k]);
      else n.setAttribute(k, attrs[k]);
    }
    children = children || [];
    for (var i=0;i<children.length;i++){ var c = children[i]; if (c==null) continue;
      n.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); }
    return n;
  }
  function clear(n){ while(n.firstChild) n.removeChild(n.firstChild); }
  var ROOT = document.getElementById('root');
"""

VANILLA_DASHBOARD = r"""
  var STATUTS = [
    {cle:'fait',label:'Fait',v:'var(--st-fait)'},
    {cle:'encours',label:'En cours',v:'var(--st-encours)'},
    {cle:'ouvert',label:'Ouvert',v:'var(--st-ouvert)'},
    {cle:'attente',label:'En attente',v:'var(--st-attente)'},
    {cle:'bloque',label:'Bloque',v:'var(--st-bloque)'}
  ];
  var KPIS = [
    {label:'Chantiers actifs',valeur:'7',delta:'+2'},
    {label:'Competences livrees',valeur:'51',delta:'+3'},
    {label:'Signals ouverts',valeur:'0',delta:'0'},
    {label:'Couverture QA',valeur:'100%',delta:'+4pts'}
  ];
  var LIGNES = [
    {nom:'greffe-web-artifacts',statut:'encours',av:70},
    {nom:'moteur-de-rigueur',statut:'encours',av:55},
    {nom:'essaim multi-modeles',statut:'fait',av:100},
    {nom:'archive-conversationnelle',statut:'ouvert',av:20},
    {nom:'refonte GP',statut:'attente',av:80}
  ];
  function sv(c){ for(var i=0;i<STATUTS.length;i++) if(STATUTS[i].cle===c) return STATUTS[i].v; return 'var(--st-ouvert)'; }
  function sl(c){ for(var i=0;i<STATUTS.length;i++) if(STATUTS[i].cle===c) return STATUTS[i].label; return c; }
  var filtre = 'tous';

  function render(){
    clear(ROOT);
    var wrap = el('div',{class:'wrap'});
    wrap.appendChild(el('header',{class:'head'},[
      el('div',{},[ el('div',{class:'eyebrow',text:'TABLEAU DE BORD'}), el('h1',{text:TITRE}) ]),
      el('span',{class:'badge',text:'Artefact autonome - identite maison'})
    ]));
    var kpis = el('section',{class:'kpis'});
    KPIS.forEach(function(k){ kpis.appendChild(el('div',{class:'card kpi'},[
      el('div',{class:'kpi-label',text:k.label}), el('div',{class:'kpi-val',text:k.valeur}),
      el('div',{class:'kpi-delta',text:k.delta}) ])); });
    wrap.appendChild(kpis);

    var filt = el('div',{class:'filtres'});
    filt.appendChild(el('button',{class:filtre==='tous'?'f on':'f',text:'Tous',
      onClick:function(){filtre='tous';render();}}));
    STATUTS.forEach(function(s){ filt.appendChild(el('button',{class:filtre===s.cle?'f on':'f',
      onClick:(function(c){return function(){filtre=c;render();};})(s.cle)},
      [ el('span',{class:'dot',style:{background:s.v}}), s.label ])); });
    wrap.appendChild(filt);

    var lignes = filtre==='tous' ? LIGNES : LIGNES.filter(function(l){return l.statut===filtre;});
    var tbl = el('section',{class:'card table'});
    tbl.appendChild(el('div',{class:'trow thead'},[
      el('span',{text:'Chantier'}), el('span',{text:'Statut'}), el('span',{text:'Avancement'}) ]));
    lignes.forEach(function(l){
      tbl.appendChild(el('div',{class:'trow'},[
        el('span',{class:'mono',text:l.nom}),
        el('span',{},[ el('span',{class:'pill',style:{borderColor:sv(l.statut),color:sv(l.statut)}},
          [ el('span',{class:'dot',style:{background:sv(l.statut)}}), sl(l.statut) ]) ]),
        el('span',{class:'prog'},[ el('span',{class:'bar'},
          [ el('span',{class:'fill',style:{width:l.av+'%'}}) ]), l.av+'%' ])
      ]));
    });
    if(lignes.length===0) tbl.appendChild(el('div',{class:'vide',text:'Aucune ligne pour ce filtre.'}));
    wrap.appendChild(tbl);
    wrap.appendChild(el('footer',{class:'foot',text:"Genere par la fabrique d'artefacts web (greffe B6)."}));
    ROOT.appendChild(wrap);
  }
  render();
"""

VANILLA_MINIAPP = r"""
  var items = [{id:1,txt:'Exemple de tache',fait:false}];
  function render(){
    clear(ROOT);
    var faits = items.filter(function(i){return i.fait;}).length;
    var wrap = el('div',{class:'wrap'});
    wrap.appendChild(el('header',{class:'head'},[
      el('div',{},[ el('div',{class:'eyebrow',text:'MINI-APPLICATION'}), el('h1',{text:TITRE}) ]),
      el('span',{class:'badge',text:faits+'/'+items.length+' faits'})
    ]));
    var card = el('section',{class:'card pad'});
    var input = el('input',{type:'text',placeholder:'Nouvelle entree...'});
    input.addEventListener('keydown',function(e){ if(e.key==='Enter') ajouter(); });
    function ajouter(){ var v=input.value.trim(); if(!v) return;
      items.push({id:Date.now(),txt:v,fait:false}); render(); }
    card.appendChild(el('div',{class:'row-in'},[ input,
      el('button',{class:'btn',text:'Ajouter',onClick:ajouter}) ]));
    var ul = el('ul',{class:'liste'});
    items.forEach(function(i){
      var cb = el('input',{type:'checkbox'}); cb.checked = i.fait;
      cb.addEventListener('change',function(){ i.fait=!i.fait; render(); });
      ul.appendChild(el('li',{class:i.fait?'done':''},[
        el('label',{},[ cb, el('span',{text:i.txt}) ]),
        el('button',{class:'x',text:'x',onClick:(function(id){return function(){
          items=items.filter(function(x){return x.id!==id;}); render(); };})(i.id)})
      ]));
    });
    if(items.length===0) ul.appendChild(el('li',{class:'vide',text:'Liste vide.'}));
    card.appendChild(ul);
    wrap.appendChild(card);
    wrap.appendChild(el('footer',{class:'foot',text:"Genere par la fabrique d'artefacts web (greffe B6)."}));
    ROOT.appendChild(wrap);
    input.focus();
  }
  render();
"""

VANILLA_LANDING = r"""
  var FEATURES = [
    {t:'Autonome',d:'Un seul fichier, ouvrable d un double-clic, portable partout (meme hors ligne).'},
    {t:'Theme',d:'Palette et polices coherentes, appliquees en un geste.'},
    {t:'Identite maison',d:'Memes tokens que la Lignee des competences.'}
  ];
  var wrap = el('div',{class:'wrap'});
  wrap.appendChild(el('section',{class:'hero'},[
    el('div',{class:'eyebrow',text:'LANDING'}),
    el('h1',{class:'hero-h',text:TITRE}),
    el('p',{class:'hero-p',text:'Un artefact web de demonstration, genere de zero, au standard maison.'}),
    el('div',{class:'cta-row'},[
      el('button',{class:'btn',text:'Action principale'}),
      el('button',{class:'btn ghost',text:'En savoir plus'}) ])
  ]));
  var feats = el('section',{class:'feats'});
  FEATURES.forEach(function(f,i){ feats.appendChild(el('div',{class:'card feat'},[
    el('div',{class:'feat-num',text:('0'+(i+1)).slice(-2)}),
    el('h3',{text:f.t}), el('p',{text:f.d}) ])); });
  wrap.appendChild(feats);
  wrap.appendChild(el('footer',{class:'foot',text:"Genere par la fabrique d'artefacts web (greffe B6)."}));
  ROOT.appendChild(wrap);
"""

VANILLA_BODIES = {"dashboard": VANILLA_DASHBOARD, "miniapp": VANILLA_MINIAPP, "landing": VANILLA_LANDING}


# ============================================================================
# MOTEUR REACT (option) : React + Babel via CDN (style claude.ai). JSX au runtime.
# ============================================================================

REACT_DASHBOARD = r"""
      const STATUTS = [
        { cle:'fait', label:'Fait', var:'var(--st-fait)' },
        { cle:'encours', label:'En cours', var:'var(--st-encours)' },
        { cle:'ouvert', label:'Ouvert', var:'var(--st-ouvert)' },
        { cle:'attente', label:'En attente', var:'var(--st-attente)' },
        { cle:'bloque', label:'Bloque', var:'var(--st-bloque)' }
      ];
      const KPIS = [
        { label:'Chantiers actifs', valeur:7, delta:'+2' },
        { label:'Competences livrees', valeur:51, delta:'+3' },
        { label:'Signals ouverts', valeur:0, delta:'0' },
        { label:'Couverture QA', valeur:'100%', delta:'+4pts' }
      ];
      const LIGNES = [
        { nom:'greffe-web-artifacts', statut:'encours', avancement:70 },
        { nom:'moteur-de-rigueur', statut:'encours', avancement:55 },
        { nom:'essaim multi-modeles', statut:'fait', avancement:100 },
        { nom:'archive-conversationnelle', statut:'ouvert', avancement:20 },
        { nom:'refonte GP', statut:'attente', avancement:80 }
      ];
      const sv = c => (STATUTS.find(x=>x.cle===c)||{}).var || 'var(--st-ouvert)';
      const sl = c => (STATUTS.find(x=>x.cle===c)||{}).label || c;
      function App(){
        const [filtre,setFiltre] = React.useState('tous');
        const lignes = filtre==='tous'?LIGNES:LIGNES.filter(l=>l.statut===filtre);
        return (
          <div className="wrap">
            <header className="head">
              <div><div className="eyebrow">TABLEAU DE BORD</div><h1>{TITRE}</h1></div>
              <span className="badge">Artefact autonome - identite maison</span>
            </header>
            <section className="kpis">
              {KPIS.map((k,i)=>(<div key={i} className="card kpi">
                <div className="kpi-label">{k.label}</div><div className="kpi-val">{k.valeur}</div>
                <div className="kpi-delta">{k.delta}</div></div>))}
            </section>
            <div className="filtres">
              <button className={filtre==='tous'?'f on':'f'} onClick={()=>setFiltre('tous')}>Tous</button>
              {STATUTS.map(s=>(<button key={s.cle} className={filtre===s.cle?'f on':'f'} onClick={()=>setFiltre(s.cle)}>
                <span className="dot" style={{background:s.var}}></span>{s.label}</button>))}
            </div>
            <section className="card table">
              <div className="trow thead"><span>Chantier</span><span>Statut</span><span>Avancement</span></div>
              {lignes.map((l,i)=>(<div key={i} className="trow">
                <span className="mono">{l.nom}</span>
                <span><span className="pill" style={{borderColor:sv(l.statut),color:sv(l.statut)}}>
                  <span className="dot" style={{background:sv(l.statut)}}></span>{sl(l.statut)}</span></span>
                <span className="prog"><span className="bar"><span className="fill" style={{width:l.avancement+'%'}}></span></span>{l.avancement}%</span>
              </div>))}
              {lignes.length===0 && <div className="vide">Aucune ligne pour ce filtre.</div>}
            </section>
            <footer className="foot">Genere par la fabrique d'artefacts web (greffe B6).</footer>
          </div>
        );
      }
"""

REACT_MINIAPP = r"""
      function App(){
        const [items,setItems] = React.useState([{id:1,txt:'Exemple de tache',fait:false}]);
        const [txt,setTxt] = React.useState('');
        const ajouter = ()=>{ const v=txt.trim(); if(!v) return;
          setItems(p=>[...p,{id:Date.now(),txt:v,fait:false}]); setTxt(''); };
        const faits = items.filter(i=>i.fait).length;
        return (
          <div className="wrap">
            <header className="head">
              <div><div className="eyebrow">MINI-APPLICATION</div><h1>{TITRE}</h1></div>
              <span className="badge">{faits}/{items.length} faits</span>
            </header>
            <section className="card pad">
              <div className="row-in">
                <input value={txt} onChange={e=>setTxt(e.target.value)}
                  onKeyDown={e=>e.key==='Enter'&&ajouter()} placeholder="Nouvelle entree..." />
                <button className="btn" onClick={ajouter}>Ajouter</button>
              </div>
              <ul className="liste">
                {items.map(i=>(<li key={i.id} className={i.fait?'done':''}>
                  <label><input type="checkbox" checked={i.fait}
                    onChange={()=>setItems(p=>p.map(x=>x.id===i.id?{...x,fait:!x.fait}:x))} />
                    <span>{i.txt}</span></label>
                  <button className="x" onClick={()=>setItems(p=>p.filter(x=>x.id!==i.id))}>x</button>
                </li>))}
                {items.length===0 && <li className="vide">Liste vide.</li>}
              </ul>
            </section>
            <footer className="foot">Genere par la fabrique d'artefacts web (greffe B6).</footer>
          </div>
        );
      }
"""

REACT_LANDING = r"""
      function App(){
        const FEATURES = [
          { t:'Autonome', d:'Un seul fichier, ouvrable d un double-clic, portable partout.' },
          { t:'Theme', d:'Palette et polices coherentes, appliquees en un geste.' },
          { t:'Identite maison', d:'Memes tokens que la Lignee des competences.' }
        ];
        return (
          <div className="wrap">
            <section className="hero">
              <div className="eyebrow">LANDING</div>
              <h1 className="hero-h">{TITRE}</h1>
              <p className="hero-p">Un artefact web de demonstration, genere de zero, au standard maison.</p>
              <div className="cta-row">
                <button className="btn">Action principale</button>
                <button className="btn ghost">En savoir plus</button>
              </div>
            </section>
            <section className="feats">
              {FEATURES.map((f,i)=>(<div key={i} className="card feat">
                <div className="feat-num">{String(i+1).padStart(2,'0')}</div>
                <h3>{f.t}</h3><p>{f.d}</p></div>))}
            </section>
            <footer className="foot">Genere par la fabrique d'artefacts web (greffe B6).</footer>
          </div>
        );
      }
"""

REACT_BODIES = {"dashboard": REACT_DASHBOARD, "miniapp": REACT_MINIAPP, "landing": REACT_LANDING}


def js_string(s):
    """Litteral JS sur d'une chaine (pour TITRE)."""
    return json.dumps(s, ensure_ascii=False)


def render_vanilla(kind, css_vars, title):
    body = VANILLA_SHELL_PRE.replace("__TITRE__", js_string(title)) + VANILLA_BODIES[kind]
    return """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title}</title>
<!-- Artefact AUTONOME (moteur vanilla) : ZERO dependance, ouvrable hors ligne. -->
<style>
  :root {{
{css_vars}
  }}
{base_css}
</style>
</head>
<body>
<div id="root"></div>
<script>
(function(){{
{body}
}})();
</script>
<noscript>Cet artefact necessite JavaScript active.</noscript>
</body>
</html>
""".format(title=title, css_vars=css_vars, base_css=base_css(), body=body)


def render_react(kind, css_vars, title):
    body = REACT_BODIES[kind]
    return """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title}</title>
<!-- Artefact (moteur react) : React + Babel via CDN. EXIGE le reseau a l'ouverture. -->
<script src="https://unpkg.com/react@18/umd/react.production.min.js" crossorigin></script>
<script src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js" crossorigin></script>
<script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
<style>
  :root {{
{css_vars}
  }}
{base_css}
</style>
</head>
<body>
<div id="root"></div>
<script type="text/babel" data-presets="react">
  const TITRE = {title_js};
{body}
  ReactDOM.createRoot(document.getElementById('root')).render(<App />);
</script>
<noscript>Cet artefact necessite JavaScript active.</noscript>
</body>
</html>
""".format(title=title, title_js=js_string(title), css_vars=css_vars, base_css=base_css(), body=body)


def render(kind, theme_key, themes, title, engine):
    css_vars = theme_to_css_vars(themes[theme_key])
    if engine == "react":
        return render_react(kind, css_vars, title)
    return render_vanilla(kind, css_vars, title)


def main():
    ap = argparse.ArgumentParser(description="Scaffolder d'artefacts web autonomes (greffe B6).")
    ap.add_argument("--kind", choices=KINDS, default="dashboard")
    ap.add_argument("--theme", default="maison")
    ap.add_argument("--engine", choices=ENGINES, default="vanilla",
                    help="vanilla (defaut, zero dependance, hors ligne) ou react (CDN, style claude.ai)")
    ap.add_argument("--title", default="Artefact de demonstration")
    ap.add_argument("--out", default=None)
    ap.add_argument("--list-themes", action="store_true")
    args = ap.parse_args()

    themes = load_themes()
    if args.list_themes:
        for k, t in themes.items():
            print("%-12s %s (%s)" % (k, t["label"], t["mode"]))
        return 0

    if args.theme not in themes:
        print("Theme inconnu : %s. Disponibles : %s" % (args.theme, ", ".join(themes)), file=sys.stderr)
        return 2

    html = render(args.kind, args.theme, themes, args.title, args.engine)
    out = args.out or ("artefact-%s-%s-%s.html" % (args.kind, args.theme, args.engine))
    out = os.path.abspath(out)
    d = os.path.dirname(out)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("Artefact ecrit : %s (%d octets, kind=%s, theme=%s, engine=%s)"
          % (out, len(html), args.kind, args.theme, args.engine))
    return 0


if __name__ == "__main__":
    sys.exit(main())
