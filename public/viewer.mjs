const english = document.documentElement.lang === 'en';
const root = document.querySelector('#viewer');
const find = selector => root.querySelector(selector);
const input = document.querySelector('[name=scan]');
const image = find('img');
const tools = find('#tools');
const status = find('#view-status');
let generation = 0, loading, doc, page, zoom, angle, renderId = 0;

async function draw() {
  const id = ++renderId;
  find('#back').disabled = page === 1;
  find('#next').disabled = page === doc.numPages;
  find('#minus').disabled = zoom <= 1;
  find('#plus').disabled = zoom >= 3;
  find('#page').textContent = page + ' / ' + doc.numPages;
  status.textContent = (english ? 'Loading page …' : 'Seite wird geladen …');
  try {
    find("canvas").style.visibility = "hidden";
    const pdfPage = await doc.getPage(page);
    if (id !== renderId) return;
    const rotation = (pdfPage.rotate + angle) % 360;
    const size = pdfPage.getViewport({scale: 1, rotation});
    const width = (root.clientWidth || 720) * zoom;
    const scale = Math.min(width * 2 / size.width, 3500 / Math.max(size.width, size.height));
    const viewport = pdfPage.getViewport({scale, rotation});
    const canvas = document.createElement('canvas');
    canvas.width = viewport.width;
    canvas.height = viewport.height;
    canvas.style.cssText = 'display:block;width:' + zoom * 100 + '%';
    canvas.setAttribute('aria-label', (english ? 'Answer sheet, page ' : 'Antwortblatt, Seite ') + page);
    await pdfPage.render({canvas, viewport}).promise;
    if (id !== renderId) return;
    find('canvas').replaceWith(canvas);
    canvas.parentElement.scrollTo(0,0);
    status.textContent = '';
  } catch {
    if (id === renderId) status.textContent = (english ? 'Could not display the page.' : 'Seite konnte nicht angezeigt werden.');
  }
}

for (const [name, change] of Object.entries({
  back: () => page--, next: () => page++, minus: () => zoom -= 0.5,
  plus: () => zoom += 0.5, rotate: () => angle += 90
})) {
  find('#' + name).onclick = () => { change(); draw(); };
}

async function show(file) {
  const id = ++generation;
  ++renderId;
  loading?.destroy();
  loading = null;
  URL.revokeObjectURL(image.src);
  tools.hidden = image.hidden = true;
  status.textContent = '';
  if (!file) return;
  if (file.size > 8000000) {
    status.textContent = 'Maximal 8 MB.';
    return;
  }
  try {
    const header = await file.slice(0,5).text();
    if (id !== generation) return;
    if (header !== '%PDF-') {
      image.src = URL.createObjectURL(file);
      image.hidden = false;
      return;
    }
    status.textContent = (english ? 'Loading PDF …' : 'PDF wird geladen …');
    const pdf = await import('./pdfjs/pdf.min.mjs');
    const data = await file.arrayBuffer();
    if (id !== generation) return;
    pdf.GlobalWorkerOptions.workerSrc = '/assets/pdfjs/pdf.worker.min.mjs';
    loading = pdf.getDocument({data, isEvalSupported:false, maxImageSize:20000000,
      wasmUrl:'/assets/pdfjs/wasm/', standardFontDataUrl:'/assets/pdfjs/standard_fonts/'});
    const loaded = await loading.promise;
    if (id !== generation) return;
    if (loaded.numPages > 12) {
      status.textContent = 'Bitte maximal 12 Seiten einreichen.';
      return;
    }
    doc = loaded;
    page = zoom = 1;
    angle = 0;
    tools.hidden = false;
    await draw();
  } catch {
    if (id === generation) status.textContent = (english ? 'PDF preview unavailable. Check the file and password protection.' : 'PDF-Vorschau nicht verfügbar. Bitte Datei und Passwortschutz prüfen.');
  }
}

if (input) {
  input.onchange = () => show(input.files[0]);
  input.form.onsubmit = () => {
    input.form.querySelector('[type=submit]').disabled = true;
    document.querySelector('#notice').textContent = 'Arbeit wird gesendet …';
  };
} else {
  const details = root.closest('details');
  async function open() {
    if (!details.open) return;
    details.removeEventListener('toggle',open);
    try {
      const response = await fetch(root.dataset.url);
      if (!response.ok || response.redirected) throw Error();
      await show(await response.blob());
    } catch {
      status.textContent = (english ? 'Answer sheet unavailable. Please sign in again.' : 'Antwortblatt nicht verfügbar. Bitte neu anmelden.');
    }
  }
  details.addEventListener('toggle',open);
  open();
}
