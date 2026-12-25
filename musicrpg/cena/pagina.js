/* Página da trilha da cena: liga o motor ao YouTube, aos ambientes locais e à linha que o narrador grava. */
(() => {
  const SB = 'https://bfommmrznwqhxnkpfjla.supabase.co', KEY = 'sb_publishable_U3KwXKnyb92OQyEjYwSBHA_qs9nfImW';
  const LINHA = 'duet/cena', PRESETS = 'duet/presets', SINAL = 'sync/duet-musica', VER = 4;   // só lê a narração à parte; nunca as linhas oficiais
  const FOTOS = 'https://fabricio1974.github.io/GMRPG/duet/';
  const T = TRILHAS, $ = id => document.getElementById(id), H = {apikey: KEY, Authorization: 'Bearer ' + KEY};
  const CORES = {calma: '#6f9fcf', tensa: '#c98b4a', luta: '#d0564c', nada: '#8a8f99'};
  const poe = (id, x) => { const e = $(id); if (e.textContent !== x) e.textContent = x; };
  if (new URLSearchParams(location.search).has('mini')) document.documentElement.classList.add('mini');

  /* ---------- ambiente: arquivo do próprio site, em laço com emenda suave ---------- */
  class Ambiente {
    constructor() { this.ctx = null; this.buf = {}; this.cam = null; this.velhas = []; this.m = .8; this.pedido = [null, 0]; }
    abre() {
      if (!this.ctx) { const C = window.AudioContext || window.webkitAudioContext; if (!C) return; this.ctx = new C(); this.geral = this.ctx.createGain(); this.geral.gain.value = this.m; const l = this.ctx.createDynamicsCompressor(); l.threshold.value = -6; l.ratio.value = 12; l.attack.value = .003; this.geral.connect(l); l.connect(this.ctx.destination); }
      this.ctx.resume().catch(() => {});
    }
    mestre(v) { this.m = v; if (this.ctx) this.geral.gain.setTargetAtTime(v, this.ctx.currentTime, .1); }
    pega(id) { return this.buf[id] || (this.buf[id] = fetch('../sons/fx/' + T.AMB[id].arq + '.mp3').then(r => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.arrayBuffer(); }).then(b => this.ctx.decodeAudioData(b)).catch(e => { delete this.buf[id]; throw e; })); }
    toca(id, v) {
      this.pedido = [id, v]; if (!this.ctx) return; const t = this.ctx.currentTime;
      if (this.cam && this.cam.id === id) { this.rampa(this.cam.g, v / 100 * T.AMB[id].ganho, 3); return; }
      if (this.cam) { const c = this.cam; this.cam = null; this.rampa(c.g, 0, 3); c.fim = t + 3.2; this.velhas.push(c); }
      if (!id) return;
      this.pega(id).then(b => {
        if (this.pedido[0] !== id || this.cam) return;                       // a cena mudou enquanto carregava
        const g = this.ctx.createGain(); g.gain.value = 0; g.connect(this.geral);
        this.cam = {id, g, b, prox: this.ctx.currentTime, fontes: []}; this.rampa(g, this.pedido[1] / 100 * T.AMB[id].ganho, 3); this.tick();
      }).catch(() => { this.falha = Date.now(); });
    }
    rampa(g, v, s) { const t = this.ctx.currentTime; g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(g.gain.value, t); g.gain.linearRampToValueAtTime(v, t + s); }
    tick() {
      if (!this.ctx) return; const t = this.ctx.currentTime, X = 2;
      if (this.ctx.state === 'suspended' && motor && motor.ligado) this.ctx.resume().catch(() => {});
      this.velhas = this.velhas.filter(c => { if (t < c.fim) return true; c.fontes.forEach(f => { try { f.stop(); } catch (e) {} }); c.g.disconnect(); return false; });
      const c = this.cam;
      if (!c) { if (this.pedido[0] && this.falha && Date.now() - this.falha > 5000) { this.falha = 0; this.toca(...this.pedido); } return; }
      while (c.prox < t + 8) {                                               // agenda a próxima volta com antecedência
        const ini = Math.max(c.prox, t), d = c.b.duration, f = this.ctx.createBufferSource(), e = this.ctx.createGain(); f.buffer = c.b; f.connect(e); e.connect(c.g);
        e.gain.setValueAtTime(0, ini); e.gain.linearRampToValueAtTime(1, ini + X); e.gain.setValueAtTime(1, ini + d - X); e.gain.linearRampToValueAtTime(0, ini + d);
        f.start(ini); f.onended = () => { e.disconnect(); c.fontes = c.fontes.filter(y => y !== f); }; c.fontes.push(f); c.prox = ini + d - X;
      }
    }
    tocando() { return !!(this.cam && this.ctx.state === 'running'); }
  }

  /* ---------- música: dois players do YouTube ---------- */
  const yt = {a: null, b: null}, pronto = {a: false, b: false}, amb = new Ambiente(); let motor = null;
  const tocador = k => ({
    load: id => { try { yt[k].loadVideoById(id); } catch (e) {} }, play: () => { try { yt[k].playVideo(); } catch (e) {} }, pause: () => { try { yt[k].pauseVideo(); } catch (e) {} }, seek: s => { try { yt[k].seekTo(s, true); } catch (e) {} },
    vol: v => { try { yt[k].unMute(); yt[k].setVolume(v); } catch (e) {} }, estado: () => { try { return yt[k].getPlayerState(); } catch (e) { return -1; } },
    dur: () => { try { return yt[k].getDuration() || 0; } catch (e) { return 0; } }, tempo: () => { try { return yt[k].getCurrentTime() || 0; } catch (e) { return 0; } }
  });
  const nomeMus = m => T.MUS[m] ? T.MUS[m].nome + ' · ' + T.MUS[m].obra : '';
  let avisoTxt = '', quer = false; const registro = [];   // últimos acontecimentos, para o narrador saber por que algo parou
  const avisa = x => { avisoTxt = x; $('aviso').hidden = !x; $('aviso').textContent = x; };
  motor = new MOTOR.Motor({anota: x => { registro.push(new Date().toISOString().slice(11, 19) + ' ' + x + (document.hidden ? ' (aba atrás)' : '')); if (registro.length > 12) registro.shift(); }, a: tocador('a'), b: tocador('b'), amb, T, aviso: (m, outra) => avisa('A música “' + nomeMus(m) + '” não abriu no YouTube. ' + (outra ? 'Toca “' + nomeMus(outra) + '” no lugar.' : 'Fica só o ambiente nesta cena.'))});
  window.onYouTubeIframeAPIReady = () => ['a', 'b'].forEach(k => { yt[k] = new YT.Player('p_' + k, {width: '100%', height: '100%', playerVars: {controls: 1, playsinline: 1, rel: 0, origin: location.origin}, events: {
    onReady: () => { pronto[k] = true; if (pronto.a && pronto.b && quer) comeca(); }, onError: () => motor.erro(k)}}); });
  const sc = document.createElement('script'); sc.src = 'https://www.youtube.com/iframe_api'; sc.onerror = () => avisa('Não consegui carregar o YouTube. O ambiente toca, mas a música não.'); document.head.appendChild(sc);

  /* ---------- só uma página com som de cada vez ---------- */
  const EU = Math.random().toString(36).slice(2), canais = ['duet-som', 'musicrpg-mestre'].map(n => { try { const c = new BroadcastChannel(n); c.onmessage = e => { if (e.data && e.data.liga && e.data.liga !== EU && quer) { para(); avisa('O som passou para outra página. Para voltar aqui, aperte Ligar o som.'); } }; return c; } catch (e) { return null; } });

  /* ---------- cena ---------- */
  let atual = null, sig = '', linhaCrua = null, rede = true, mao = '';
  const LR = 'musicrpg-cena-rodizio', rodizio = new MOTOR.Rodizio({le: () => { try { return JSON.parse(localStorage.getItem(LR) || '{}') || {}; } catch (e) { return {}; } }, poe: c => { try { localStorage.setItem(LR, JSON.stringify(c)); } catch (e) {} }});
  function mostra(r, chave) {
    r = rodizio.escolhe(chave, r); atual = r; poe('tom', r.nome); $('tom').style.setProperty('--tom', CORES[r.tom] || CORES.nada); $('tom').style.borderColor = CORES[r.tom] || CORES.nada;
    poe('tMus', r.mus ? nomeMus(r.mus) : 'nenhuma'); poe('tAmb', r.amb ? T.AMB[r.amb].nome : 'nenhum');
    document.querySelectorAll('#manual button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.k === String(chave).split('+')[0])));
    motor.aplica(r);
  }
  function fotos(l) {
    const ok = (Array.isArray(l) ? l : []).filter(x => x && typeof x.img === 'string' && /^(retratos\/|\.\.\/assets\/|\.\.\/teste-luta\/)[a-z0-9._\/-]+\.(jpe?g|png|webp)$/i.test(x.img) && !/\.\.\/\.\./.test(x.img)).slice(0, 3);
    const s = JSON.stringify(ok); if ($('fotos').dataset.s === s) return; $('fotos').dataset.s = s; $('fotos').textContent = '';
    ok.forEach(x => { const f = document.createElement('figure'), i = new Image(), c = document.createElement('figcaption'); i.alt = String(x.cap || ''); i.src = FOTOS + x.img; i.onerror = () => f.remove(); c.textContent = i.alt; f.append(i, c); $('fotos').append(f); });
  }
  /* Mesma chave = mesma cena continuando (mudou só a foto, o texto ou o volume). */
  const chaveDe = d => { const s = d.som, o = s && typeof s === 'object' ? s : {}; return [typeof s === 'string' ? s : o.cena || d.cena || '', o.mus || '', o.obra || ''].filter(Boolean).join('+'); };
  function recebe(linhas) {
    const de = p => (linhas.find(l => l.path === p) || {}).data; MOTOR.junta(T, de(PRESETS)); const d = de(LINHA); if (!d) return;
    const s = JSON.stringify([d, de(PRESETS) || null]); if (s === sig) return; sig = s; linhaCrua = d;
    poe('titulo', String(d.titulo || 'Na cena')); poe('nota', String(d.nota || '')); fotos(d.imagens);
    const r = MOTOR.resolver(d, T); if (r) { mao = ''; if (/não abriu/.test(avisoTxt)) avisa(''); mostra(r, chaveDe(d)); } else avisa('A narração pediu uma cena que esta página não conhece. O som continua como estava.');
    if (r && /não conhece/.test(avisoTxt)) avisa('');
  }

  /* O relógio e a leitura rodam num Worker: o navegador atrasa os temporizadores de abas em segundo plano, mas não os dele. */
  const cod = `const u=${JSON.stringify(SB + '/rest/v1/gmrpg_docs?path=in.(' + LINHA + ',' + PRESETS + ')&select=path,data')},h=${JSON.stringify(H)};let oc=false;
    async function ler(){if(oc)return;oc=true;const c=new AbortController(),t=setTimeout(()=>c.abort(),8000);try{const r=await fetch(u,{headers:h,cache:'no-store',signal:c.signal});if(!r.ok)throw 0;postMessage({l:await r.json()})}catch(e){postMessage({off:1})}clearTimeout(t);oc=false}
    setInterval(()=>postMessage({t:1}),200);setInterval(ler,1000);ler();`;
  const w = new Worker(URL.createObjectURL(new Blob([cod], {type: 'text/javascript'})));
  w.onmessage = e => {
    if (e.data.t) { motor.tick(); quadro(); return; }
    rede = !e.data.off; if (e.data.l) recebe(e.data.l);
  };
  let voltas = 0;
  function quadro() {
    ['a', 'b'].forEach(k => $('q_' + k).classList.toggle('frente', motor.frente === k));
    if (++voltas % 5) return;
    const m = quer && motor.ligado ? motor.musica() : atual && atual.mus; poe('tMus', atual && atual.mus && m ? nomeMus(m) : 'nenhuma');
    poe('estado', !quer ? 'Aperte uma vez, para o navegador deixar tocar.' : !rede ? 'Sem conexão com a narração. O som continua, e eu tento de novo.' : !motor.ligado ? 'Preparando o YouTube…' : motor.musica() && !motor.tocando() ? 'Carregando a música…' : 'Som ligado, seguindo a narração.');
    sinal();
  }
  /* Conta ao narrador se está tocando de verdade. */
  let sAnt = '', sT = 0;
  function sinal() {
    if (location.hostname !== 'fabricio1974.github.io' || (!quer && !sAnt)) return;
    const d = {ligado: quer, cena: linhaCrua && linhaCrua.cena || '', mao, musica: motor.musica() || '', tocando: motor.tocando(), ambiente: amb.tocando(), aviso: avisoTxt, registro: registro.slice(), ver: VER}, s = JSON.stringify(d);
    if (Date.now() - sT < 4000 || (s === sAnt && (!quer || Date.now() - sT < 60000))) return; sAnt = s; sT = Date.now(); d.tempos = ['a', 'b'].map(k => k + (motor.frente === k ? '*' : '') + ' ' + motor.p[k].estado() + ' ' + Math.round(motor.p[k].tempo()) + '/' + Math.round(motor.p[k].dur())); d.at = new Date().toISOString();
    fetch(SB + '/rest/v1/gmrpg_docs?on_conflict=path', {method: 'POST', headers: Object.assign({'Content-Type': 'application/json', Prefer: 'resolution=merge-duplicates,return=minimal'}, H), body: JSON.stringify([{path: SINAL, data: d}])}).catch(() => {});
  }

  /* ---------- controles ---------- */
  function comeca() { motor.liga(); }
  function para() { quer = false; motor.desliga(); poe('ligar', 'Ligar o som'); $('ligar').classList.remove('on'); }
  $('ligar').onclick = () => {
    if (quer) { para(); return; }
    quer = true; avisa(''); motor.falhou.clear(); amb.abre(); poe('ligar', 'Desligar o som'); $('ligar').classList.add('on'); canais.forEach(c => c && c.postMessage({liga: EU}));
    if (pronto.a && pronto.b) comeca(); else if (atual) amb.toca(atual.amb, atual.av);
  };
  const lv = 'musicrpg-cena-vol'; try { const v = localStorage.getItem(lv); if (v !== null && v !== '' && isFinite(+v)) $('vol').value = v; } catch (e) {}
  const volume = () => { motor.volume($('vol').value / 100); try { localStorage.setItem(lv, $('vol').value); } catch (e) {} };
  $('vol').oninput = volume; volume();
  Object.entries(T.CENAS).forEach(([k, c]) => { const b = document.createElement('button'); b.type = 'button'; b.dataset.k = k; b.textContent = c.nome; b.setAttribute('aria-pressed', 'false'); b.onclick = () => { mao = k; rodizio.chave = null; mostra(MOTOR.resolver({cena: k}, T), k); }; $('manual').append(b); });
  window.CENA = {motor, amb, yt};   // para conferir no console
})();
