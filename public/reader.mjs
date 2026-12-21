const english = document.documentElement.lang === 'en';
const byId = id => document.getElementById(id);
const reader = document.querySelector('.reader');
const book = reader.querySelector('.book');
const tabs = [...reader.querySelectorAll('.modes a')];
const panels = [...book.children];
let mode, index, count, generation = 0, pdfPromise;
let font = innerWidth < 700 ? 18 : 21, zoom = 1;
const previous = byId('previous'), forward = byId('forward');
const smaller = byId('smaller'), larger = byId('larger');

async function loadPDF() {
  const pdf = await import('./pdfjs/pdf.min.mjs');
  pdf.GlobalWorkerOptions.workerSrc = '/assets/pdfjs/pdf.worker.min.mjs';
  return pdf.getDocument({url:'lektion.pdf', isEvalSupported:false,
    standardFontDataUrl:'/assets/pdfjs/standard_fonts/'}).promise;
}

async function renderPage() {
  const id = ++generation;
  if (mode === 'abgabe') return;
  const panel = byId(mode);
  const isPDF = mode === 'pdf';
  if (isPDF) {
    const message = panel.querySelector('p');
    if (!panel.querySelector('canvas')) message.textContent = (english ? 'Loading PDF …' : 'PDF wird geladen …');
    try {
      const pdf = await (pdfPromise ??= loadPDF());
      if (generation !== id) return;
      count = pdf.numPages;
      const page = await pdf.getPage(index+1);
      const size = page.getViewport({scale:1});
      const scale = zoom * Math.min((book.clientWidth - 2)/size.width, (book.clientHeight - 2)/size.height);
      const viewport = page.getViewport({scale:scale*Math.min(2,devicePixelRatio)});
      const canvas = document.createElement('canvas');
      canvas.width = viewport.width;
      canvas.height = viewport.height;
      canvas.style.width = Math.floor(size.width * scale) + 'px';
      canvas.style.height = Math.floor(size.height * scale) + 'px';
      canvas.setAttribute('aria-label',(english ? 'PDF · Page ' : 'PDF · Seite ')+(index+1));
      await page.render({canvas,viewport}).promise;
      if (generation !== id) return;
      message.textContent = '';
      panel.replaceChildren(message,canvas);
      book.scrollTo(0,0);
    } catch {
      if (id === generation) {
        pdfPromise = null;
        message.textContent = (english ? 'PDF unavailable. Open the reading or download the PDF.' : 'PDF nicht verfügbar. Bitte Lesetext öffnen oder PDF herunterladen.');
      }
      return;
    }
  } else {
    panel.style.setProperty('--size',font+'px');
    const step = panel.clientWidth+48;
    count = Math.max(1,Math.round((panel.scrollWidth+48)/step));
    index = Math.min(index,count-1);
    panel.scrollLeft = index*step;
  }
  previous.disabled = index === 0 && mode !== 'aufgaben';
  forward.disabled = index === count-1 && mode !== 'text';
  smaller.disabled = isPDF ? zoom<=1 : font<=16;
  larger.disabled = isPDF ? zoom>=3 : font>=30;
  byId('position').textContent = (index+1)+' / '+count;
}

function open(modeName, page=0) {
  mode = panels.some(p=>p.id===modeName) ? modeName : 'text';
  index = page;
  count = 1;
  panels.forEach(panel=>panel.hidden = panel.id!==mode);
  for(const tab of tabs) {
    if(tab.hash==='#'+mode) tab.setAttribute('aria-current','page');
    else tab.removeAttribute('aria-current');
  }
  reader.querySelector('.controls').hidden = mode==='abgabe';
  book.scrollTo(0,0);
  renderPage();
}
function navigate(delta) {
  if(index+delta < 0 || index+delta >= count) {
    if(mode==='text' && delta>0) open('aufgaben');
    else if(mode==='aufgaben' && delta<0) open('text',Infinity);
    else return;
    history.replaceState(null,'','#'+mode);
  } else {
    index+=delta;
    renderPage();
  }
}
function resize(delta) {
  if(mode==='pdf') zoom+=delta/2;
  else font+=delta;
  renderPage();
}
previous.onclick=()=>navigate(-1);
forward.onclick=()=>navigate(1);
smaller.onclick=()=>resize(-1);
larger.onclick=()=>resize(1);
document.addEventListener('keydown',e=>{
  if(mode==='abgabe'||e.altKey||e.ctrlKey||e.metaKey||mode==='pdf'&&zoom>1)return;
  if(e.key==='ArrowRight'||e.key==='ArrowLeft'){
    e.preventDefault();
    navigate(e.key==='ArrowRight'?1:-1);
  }
});
let start;
book.addEventListener('touchstart',e=>{start=e.touches[0]},{passive:true});
book.addEventListener('touchend',e=>{
  if(!start||mode==='abgabe'||mode==='pdf')return;
  const dx=e.changedTouches[0].clientX-start.clientX;
  if(Math.abs(dx)>60 && Math.abs(e.changedTouches[0].clientY-start.clientY)<40)navigate(dx<0?1:-1);
});
reader.classList.add('active');
// Choose a default only on entry. Resizing must not reset reading progress.
const defaultMode = matchMedia('(min-width: 768px) and (min-height: 650px)').matches ? 'pdf' : 'text';
const fromHash = () => {
  const requested = location.hash.slice(1);
  open(requested === 'submit' ? 'abgabe' : requested || defaultMode);
};
window.addEventListener('hashchange',fromHash);
if(reader.querySelector('.errorlist'))open('abgabe');
else fromHash();
new ResizeObserver(renderPage).observe(book);

// Preserve the authored handwriting regions and page identifiers when printing.
const printPack = byId('print-pack');
if (printPack) {
  const frame = document.createElement('iframe');
  frame.style.cssText = "position:fixed;width:1px;height:1px;left:-10px;top:0;border:0";
  frame.tabIndex = -1;
  frame.title = (english ? 'Print version' : 'Druckfassung');
  frame.src = 'lektion.pdf';
  let loaded = false;
  frame.onload = () => { loaded = true; };
  document.body.append(frame);
  printPack.onclick = () => {
    if (loaded && navigator.pdfViewerEnabled) {
      try {
        frame.contentWindow.print();
        return;
      } catch { /* Some mobile browsers only support the native viewer. */ }
    }
    window.open('lektion.pdf','_blank','noopener');
  };
}
