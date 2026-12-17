// Prova della pagina come con uno screen reader. I tasti singoli valgono solo a prova attiva.
(() => {
  const barra = document.querySelector('.barra');
  const avvii = document.querySelectorAll('[data-prova]');
  if (!barra || !avvii.length) return;
  const frasi = JSON.parse(barra.dataset.frasi);
  const uscita = barra.querySelector('.barra__frase');
  const tastoVoce = barra.querySelector('[data-voce]');
  const lingua = document.documentElement.lang;
  const main = document.querySelector('main');
  let elementi = [], posto = -1, attivo = false, voce = false, origine = null;

  document.querySelectorAll('.prova').forEach((p) => { p.hidden = false; });

  // Un elemento per fermata: un titolo che contiene un collegamento si annuncia una volta sola.
  const raccogli = () => [...main.querySelectorAll('h1,h2,h3,p,a,img,li,dt,dd,th,td')].filter((e) => {
    if (e.closest('.prova') || !e.getClientRects().length) return false;
    if (e.matches('img')) return e.alt !== '';
    if (e.matches('a')) return !e.closest('h1,h2,h3');
    if (e.matches('li')) return !e.querySelector('h3,p,a');
    if (e.matches('p')) return [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
    return true;
  });
  const pulito = (e) => (e.alt ?? e.textContent).replace(/\s+/g, ' ').trim();
  const annuncio = (e) => {
    const parti = [pulito(e)];
    if (e.matches('a') || e.matches('h1,h2,h3') && e.querySelector('a')) parti.push(frasi.link);
    if (e.matches('h1,h2,h3')) parti.push(`${frasi.titolo} ${e.tagName[1]}`);
    if (e.matches('img')) parti.push(frasi.img);
    return parti.join(', ');
  };
  // Solo voci del dispositivo: il testo non esce dal browser.
  const voceLocale = () => speechSynthesis.getVoices().find((v) => v.localService && v.lang.toLowerCase().startsWith(lingua));
  const di = (testo) => {
    uscita.textContent = testo;
    if (!voce) return;
    speechSynthesis.cancel();
    const frase = new SpeechSynthesisUtterance(testo);
    frase.voice = voceLocale();
    frase.lang = frase.voice?.lang ?? lingua;
    speechSynthesis.speak(frase);
  };
  const filtri = {
    titolo: (e) => e.matches('h1,h2,h3'),
    link: (e) => e.matches('a') || !!e.querySelector('a') && e.matches('h1,h2,h3'),
  };
  const vai = (verso, filtro = () => true) => {
    let i = posto + verso;
    while (i >= 0 && i < elementi.length && !filtro(elementi[i])) i += verso;
    if (i < 0 || i >= elementi.length) { di(frasi.fine); return; }
    elementi[posto]?.classList.remove('letto');
    posto = i;
    const e = elementi[i];
    e.classList.add('letto');
    e.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    di(annuncio(e));
  };
  const entra = (e) => {
    origine = e.currentTarget;
    elementi = raccogli(); posto = -1; attivo = true;
    barra.hidden = false;
    document.body.classList.add('in-prova');
    origine.blur();
    di(frasi.inizio);
  };
  const esci = () => {
    attivo = false; voce = false;
    tastoVoce.setAttribute('aria-pressed', 'false');
    if ('speechSynthesis' in window) speechSynthesis.cancel();
    elementi[posto]?.classList.remove('letto');
    barra.hidden = true;
    document.body.classList.remove('in-prova');
    origine?.focus();
  };

  avvii.forEach((b) => b.addEventListener('click', entra));
  barra.querySelector('[data-esci]').addEventListener('click', esci);
  barra.querySelectorAll('[data-vai]').forEach((b) => b.addEventListener('click', () => {
    const q = b.dataset.vai;
    if (q === 'prima') vai(-1); else if (q === 'dopo') vai(1); else vai(1, filtri[q]);
  }));
  if ('speechSynthesis' in window) {
    speechSynthesis.getVoices();
    tastoVoce.addEventListener('click', () => {
      if (!voce && !voceLocale()) { di(frasi.senzavoce); return; }
      voce = !voce;
      tastoVoce.setAttribute('aria-pressed', String(voce));
      if (voce) di(uscita.textContent); else speechSynthesis.cancel();
    });
  } else tastoVoce.remove();

  document.addEventListener('keydown', (e) => {
    if (!attivo || e.ctrlKey || e.metaKey || e.altKey) return;
    const verso = e.shiftKey ? -1 : 1;
    const tasto = e.key.toLowerCase();
    if (tasto === 'escape') esci();
    else if (tasto === 'h') vai(verso, filtri.titolo);
    else if (tasto === 'k') vai(verso, filtri.link);
    else if (tasto === 'arrowdown') vai(1);
    else if (tasto === 'arrowup') vai(-1);
    else if (tasto === 'enter' && !barra.contains(document.activeElement) && document.activeElement === document.body) {
      const qui = elementi[posto];
      (qui?.matches('a') ? qui : qui?.querySelector('a'))?.click();
    } else return;
    e.preventDefault();
  });
})();
