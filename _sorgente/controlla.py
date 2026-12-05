# Controllo a 5 larghezze: scorrimento orizzontale, elementi che escono, sovrapposizioni, contrasti, errori in console
# Serve il sito in locale su 8861 (python3 servi.py, oppure lo avvia da solo tutto.py) e il Python con Playwright: ~/Unlike-motori/venv/bin/python controlla.py
import sys, json, os
SHOTS=os.environ.get('SHOTS','shots')
os.makedirs(SHOTS,exist_ok=True)
import os
PORTA = os.environ.get('PORTA', '8861')  # porta del server locale
from playwright.sync_api import sync_playwright
pages=["index.html","foto-profilo.html","copertine.html","prodotto.html","trend-schemi-luce.html"]
widths=[1440,1180,1000,768,375]
JS=r"""
() => {
  const out=[];
  const W=document.documentElement.clientWidth;
  if (document.documentElement.scrollWidth > W+1) out.push('SCROLL ORIZZONTALE '+document.documentElement.scrollWidth+'>'+W);
  // elementi che escono a destra
  document.querySelectorAll('body *').forEach(el=>{
    const r=el.getBoundingClientRect(); if(!r.width) return;
    const cs=getComputedStyle(el); if(cs.position==='fixed') return;
    if (r.right>W+2 && !el.closest('.stratego,.stbanner,pre')) out.push('ESCE: '+el.tagName+'.'+el.className+' '+Math.round(r.right));
  });
  // testo che esce dal proprio riquadro
  document.querySelectorAll('.chip,.part,.base,.ricetta,.pd,.dopo a,.cmdbar,pre').forEach(el=>{
    if (el.scrollWidth > el.clientWidth+1 && getComputedStyle(el).overflowX==='visible') out.push('SBORDA: '+el.tagName+'.'+el.className+' '+el.scrollWidth+'>'+el.clientWidth);
  });
  // «Copia» sopra il nome del comando
  document.querySelectorAll('.chip').forEach(ch=>{
    const a=ch.querySelector('.cp').getBoundingClientRect(), b=ch.querySelector('.c');
    const r=document.createRange(); r.selectNodeContents(b);
    [...r.getClientRects()].forEach(q=>{const ix=Math.min(a.right,q.right)-Math.max(a.left,q.left), iy=Math.min(a.bottom,q.bottom)-Math.max(a.top,q.top); if(ix>1&&iy>1) out.push('COPRE: Copia su '+b.textContent);});
  });
  // decorazioni sopra il testo
  const deco=[...document.querySelectorAll('.sticker,.mago,.sc,.eyebrow,.kicker,.tag')];
  // il banner dei cookie (#ul-ck, da traccia.js) è fisso e copre un po' la pagina per scelta: non conta come testo che copre
  const testi=[...document.querySelectorAll('h1,h2,h3,p,li,dd,dt,summary,.msg,.lbl,a.btn,.chip .c,.chip .d')].filter(t=>!t.closest('#ul-ck') && !deco.some(d=>d.contains(t)||t.contains(d)));
  deco.forEach(d=>{const a=d.getBoundingClientRect(); if(!a.width) return;
    testi.forEach(t=>{ if(t.closest('.frame') && d.matches('.polaroid,.sticker')) {
        // il riquadro chat può stare sotto la polaroid solo se il testo non è coperto
      }
      const rs=[...t.getClientRects()];
      rs.forEach(b=>{ const ix=Math.min(a.right,b.right)-Math.max(a.left,b.left), iy=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);
        if(ix>3&&iy>3) out.push('COPRE: '+d.className+' su '+t.tagName+'.'+t.className+' «'+t.textContent.trim().slice(0,40)+'»');});
    });
  });
  // contrasto: testo chiaro su fondo chiaro (o scuro su scuro)
  const lum=c=>{const m=c.match(/[\d.]+/g);if(!m)return null;const [r,g,b,a]=m.map(Number);return {l:(0.2126*r+0.7152*g+0.0722*b)/255,a:a===undefined?1:a}};
  const fondo=el=>{for(let e=el;e;e=e.parentElement){const cs=getComputedStyle(e);if(/gradient/.test(cs.backgroundImage))return null;const v=lum(cs.backgroundColor);if(v&&v.a>0.5)return v.l;}return 1};
  document.querySelectorAll('p,li,span,b,small,h1,h2,h3,dd,dt,td,a,summary').forEach(el=>{
    if(!el.childNodes.length||![...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))return;
    const r=el.getBoundingClientRect(); if(!r.width||!r.height)return;
    const t=lum(getComputedStyle(el).color), f=fondo(el); if(t===null||f===null)return;
    if(Math.abs(t.l-f)<0.35) out.push('CONTRASTO: '+el.tagName+'.'+el.className+' «'+el.textContent.trim().slice(0,40)+'» testo '+t.l.toFixed(2)+' fondo '+f.toFixed(2));
  });
  return [...new Set(out)];
}
"""
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome")
    for w in widths:
        ctx=b.new_context(viewport={"width":w,"height":900},device_scale_factor=1)
        pg=ctx.new_page(); pg.on('console',lambda m: print('   CONSOLE',m.type,m.text) if m.type in ('error','warning') else None); pg.on('pageerror',lambda e: print('   JSERR',e)); pg.on('requestfailed',lambda r: print('   RICHIESTA FALLITA',r.url[-70:],r.failure))
        for name in pages:
            pg.goto(f"http://localhost:{PORTA}/{name}"); pg.wait_for_load_state("networkidle")
            pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true); document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')"); pg.wait_for_timeout(600)
            res=pg.evaluate(JS)
            print(w,name,"OK" if not res else res)
            if w in (1440,375):
                pg.screenshot(path=f"{SHOTS}/{name[:-5]}-{w}.png",full_page=True)
        ctx.close()
    b.close()
