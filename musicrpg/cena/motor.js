/* Motor da trilha: decide o que toca e mantém tocando. Não conhece a tela nem o YouTube:
   recebe dois tocadores de música (a, b) e um de ambiente, com funções simples. */
(function (raiz) {
  const vol = (v, padrao) => { const n = Number(v); return v === null || v === undefined || v === '' || !isFinite(n) ? padrao : Math.max(0, Math.min(100, n)); };
  const tem = (o, k) => typeof k === 'string' && Object.prototype.hasOwnProperty.call(o, k);

  /* Transforma o que o narrador gravou (linha duet/cena) no que deve soar. "som" manda sobre "cena" e pode ser
     o nome de uma cena ou {cena, amb, av, mus, mv, nome}. Devolve null se a cena não existe: o som fica como está. */
  function resolver(d, T) {
    if (!d || typeof d !== 'object') return null;
    const s = d.som !== undefined && d.som !== null ? d.som : d.cena;
    if (typeof s === 'string') return tem(T.CENAS, s) ? limpa(T.CENAS[s], T) : null;
    if (!s || typeof s !== 'object') return null;
    const nome = s.cena !== undefined ? s.cena : ('amb' in s && 'mus' in s ? null : d.cena), base = tem(T.CENAS, nome) ? T.CENAS[nome] : null;
    if (!base && !('mus' in s) && !('amb' in s)) return null;
    const r = Object.assign({}, base || {}, s);
    if (tem(T.MUS, s.mus) && s.mv === undefined && !(base && base.mv)) r.mv = 60;
    if (tem(T.AMB, s.amb) && s.av === undefined && !(base && base.av)) r.av = 50;
    const v = limpa(r, T);
    if (tem(T.MUS, s.mus)) v.conj = [];                                       // pediu uma faixa: é só ela
    else if (s.obra) { const o = String(s.obra).toLowerCase(), g = v.conj.filter(l => l.some(k => T.MUS[k].obra.toLowerCase() === o)); if (g.length) { v.conj = g; v.mus = g[0][0]; } }
    return v;
  }
  function limpa(r, T) {
    const amb = tem(T.AMB, r.amb) ? r.amb : null, mus = tem(T.MUS, r.mus) ? r.mus : null;
    return {nome: String(r.nome || 'Cena').slice(0, 60), tom: r.tom || 'nada', amb, av: amb ? vol(r.av, 50) : 0, mus, mv: mus ? vol(r.mv, 60) : 0, reserva: mus && Array.isArray(r.reserva) ? r.reserva.filter(k => tem(T.MUS, k)) : [],
      conj: mus && Array.isArray(r.conj) ? r.conj.map(l => (Array.isArray(l) ? l : []).filter(k => tem(T.MUS, k))).filter(l => l.length) : []};
  }
  /* Acrescenta faixas e cenas gravadas em duet/presets, se houver. Só aceita códigos de vídeo válidos. */
  function junta(T, pr) {
    if (!pr || typeof pr !== 'object') return;
    const ok = k => /^[a-z0-9-]{1,40}$/i.test(k) && !['__proto__', 'constructor', 'prototype'].includes(k);
    Object.entries(pr.faixas || {}).forEach(([k, v]) => { if (ok(k) && !tem(T.AMB, k) && v && Array.isArray(v.ids) && v.ids.length && v.ids.every(i => /^[\w-]{11}$/.test(i))) T.MUS[k] = {nome: String(v.nome || k), obra: String(v.obra || ''), ids: v.ids.slice(0, 6)}; });
    Object.entries(pr.cenas || {}).forEach(([k, v]) => { if (ok(k) && v && typeof v === 'object') T.CENAS[k] = Object.assign({}, T.CENAS[k] || {}, v); });
  }

  /* Rodízio: cada vez que uma cena começa, vem o próximo grupo de faixas (outra obra); se ela só foi regravada, continua o mesmo.
     A conta fica guardada, então vale também depois de recarregar a página. */
  class Rodizio {
    constructor(guarda) { this.g = guarda || {le: () => ({}), poe: () => {}}; this.chave = null; this.lista = []; }
    escolhe(chave, r) {
      if (!r.conj || !r.conj.length) { this.chave = chave; this.lista = []; return Object.assign({}, r, {lista: r.mus ? [r.mus] : []}); }
      if (chave !== this.chave || !this.lista.length) {
        const c = this.g.le() || {}, n = Number.isInteger(c[chave]) && c[chave] >= 0 ? c[chave] : 0, l = r.conj[n % r.conj.length], ini = Math.floor(n / r.conj.length) % l.length;
        this.lista = l.slice(ini).concat(l.slice(0, ini)); this.chave = chave; c[chave] = n + 1; this.g.poe(c);
      }
      return Object.assign({}, r, {mus: this.lista[0], lista: this.lista.slice()});
    }
  }

  /* Regras para a música nunca parar no meio de uma cena:
     1. ao ligar, os dois tocadores tocam um instante sem volume: um tocador que nunca tocou pode não começar com a aba em segundo plano;
     2. perto do fim, o outro tocador ensaia a faixa sem volume, e só assume se estiver tocando de verdade;
     3. se o ensaio não vingar, o mesmo tocador volta ao começo antes de a faixa acabar;
     4. o vigia mede se o tempo da faixa anda (não só o estado) e insiste: tocar, recarregar, trocar de tocador, outro vídeo. */
  const MAX = 300, AB = ['a', 'b'], dois = v => ({a: v, b: v});
  class Motor {
    constructor({a, b, amb, agora, T, aviso, anota}) {
      this.p = {a, b}; this.amb = amb; this.agora = agora || (() => Date.now()); this.T = T; this.aviso = aviso || (() => {}); this.anota = anota || (() => {});
      this.alvo = dois(0); this.atual = dois(0); this.id = dois(null); this.mus = dois(null); this.n = dois(0);
      this.prog = dois(0); this.pos = dois(-1); this.desde = dois(0); this.acao = dois(0); this.ja = dois(false); this.aquece = dois(false);
      this.ensaio = null; this.mergulho = false; this.tent = 0; this.frente = 'a'; this.mestre = .8; this.ligado = false; this.pedido = null; this.vez = 0; this.procura = 0; this.extra = 0; this.falhou = new Map();
    }
    outro(k) { return k === 'a' ? 'b' : 'a'; }
    volume(v) { this.mestre = v; this.amb.mestre(v); this.poe('a'); this.poe('b'); }
    poe(k) { this.p[k].vol(Math.round(this.atual[k] * this.mestre)); }
    zera(k) { this.prog[k] = this.desde[k] = this.acao[k] = this.agora(); this.pos[k] = -1; }
    carrega(k, mus, i) { this.aquece[k] = false; if (this.ensaio === k) this.ensaio = null; this.mus[k] = mus; this.n[k] = i || 0; this.id[k] = this.T.MUS[mus].ids[this.n[k]]; this.atual[k] = 0; this.zera(k); this.p[k].vol(0); this.p[k].load(this.id[k]); }
    solta(k) { this.alvo[k] = this.atual[k] = 0; this.id[k] = this.mus[k] = null; this.aquece[k] = false; if (this.ensaio === k) this.ensaio = null; this.p[k].vol(0); this.p[k].pause(); }
    liga() {
      this.ligado = true; this.vez = 0; if (this.pedido) this.aplica(this.pedido);
      for (const k of AB) if (!this.ja[k] && !this.id[k]) { const m = this.musica() || Object.keys(this.T.MUS)[0]; this.carrega(k, m); this.aquece[k] = true; }
    }
    desliga() { this.ligado = false; AB.forEach(k => this.solta(k)); this.amb.toca(null, 0); }
    /* Música que não abriu fica de lado por 2 minutos e depois ganha outra chance. */
    ruim(m) { const t = this.falhou.get(m); if (t === undefined) return false; if (this.agora() - t < 120000) return true; this.falhou.delete(m); return false; }
    escolhe(r) { return r.mus ? [r.mus].concat(r.lista || [], r.reserva || []).find(m => !this.ruim(m)) || null : null; }
    /* A próxima faixa do mesmo grupo; se só há uma boa, repete a que toca. */
    proxima(m) { const l = this.pedido && this.pedido.lista || [], i = l.indexOf(m); if (i < 0) return m; for (let n = 1; n < l.length; n++) { const x = l[(i + n) % l.length]; if (!this.ruim(x)) return x; } return m; }
    aplica(r) {
      this.pedido = r; if (!this.ligado) return;
      this.amb.toca(r.amb, r.av);
      const f = this.frente, t = this.outro(f), dono = k => this.id[k] && !this.aquece[k] && this.ensaio !== k, segue = dono(f) && (r.lista || []).includes(this.mus[f]) && !this.ruim(this.mus[f]);
      const mus = segue ? this.mus[f] : this.escolhe(r);
      if (dono(f) && this.mus[f] === mus) { this.alvo[f] = r.mv; this.alvo[t] = 0; return; }        // mesma faixa: só ajusta o volume
      if (this.ensaio) this.solta(this.ensaio);
      if (!mus) { this.alvo.a = this.alvo.b = 0; return; }
      if (dono(t) && this.mus[t] === mus) { this.frente = t; this.alvo[t] = r.mv; this.alvo[f] = 0; return; }   // ainda estava saindo: volta
      this.alvo[f] = 0; this.carrega(t, mus); this.alvo[t] = r.mv; this.frente = t; this.tent = 0; this.extra = 0;
    }
    /* O vídeo não abriu: tenta outro vídeo da mesma música, depois a música de reserva da cena; sem nada, fica só o ambiente. */
    erro(k) {
      const m = this.mus[k]; if (!m) return;
      if (this.aquece[k]) { this.solta(k); return; }
      if (this.ensaio === k) {                                               // a próxima não abriu: outro vídeo dela, ou a seguinte do grupo
        if (this.n[k] + 1 < this.T.MUS[m].ids.length) { this.carrega(k, m, this.n[k] + 1); this.ensaio = k; }
        else { if (m !== this.mus[this.frente]) this.falhou.set(m, this.agora()); this.solta(k); }
        return;
      }
      this.anota('erro ' + this.id[k]); this.tent = 0;
      if (this.n[k] + 1 < this.T.MUS[m].ids.length) { const v = this.alvo[k]; this.carrega(k, m, this.n[k] + 1); this.alvo[k] = v; return; }
      this.falhou.set(m, this.agora()); this.solta(k);
      const r = this.pedido, outra = r ? this.escolhe(r) : null; this.aviso(m, outra); if (r && this.ligado && k === this.frente) this.aplica(r);
    }
    /* Passa a faixa da frente para o outro tocador, do começo. */
    passa(f) { const o = this.outro(f), m = this.mus[f], n = this.n[f], v = this.alvo[f]; this.solta(f); this.carrega(o, m, n); this.alvo[o] = v; this.frente = o; this.tent++; this.anota('trocou para ' + o); }
    volta(k) { this.p[k].seek(0); this.p[k].play(); this.zera(k); }
    vivo(k) { return this.prog[k] > this.desde[k] && this.agora() - this.prog[k] < 2500; }
    /* Chamado umas 5 vezes por segundo; usa o relógio, então funciona mesmo se o navegador atrasar. */
    tick() {
      const t = this.agora(), dt = this.vez ? Math.min(2, (t - this.vez) / 1000) : 0; this.vez = t; if (!this.ligado) return;
      const st = {};
      for (const k of AB) {
        if (!this.id[k]) continue; st[k] = this.p[k].estado(); const x = this.p[k].tempo();
        if (st[k] === 1 && t - this.desde[k] > 600 && x > 0 && x !== this.pos[k]) { if (this.pos[k] >= 0) { this.prog[k] = t; if (!this.ja[k]) { this.ja[k] = true; this.anota('primeiro som em ' + k); } } this.pos[k] = x; }
        if (this.aquece[k] && (this.vivo(k) || t - this.desde[k] > 20000)) this.solta(k);
      }
      this.mergulho = false; const f = this.frente;
      if (this.id[f] && this.alvo[f] > 0) { this.vigia(f, st[f], t); if (this.frente === f && this.id[f]) this.emenda(f, t); }
      else if (this.pedido && this.pedido.mus && !this.id[f] && t - this.procura > 5000) { this.procura = t; if (this.escolhe(this.pedido)) this.aplica(this.pedido); }
      for (const k of AB) {
        const passo = 22 * dt, de = this.atual[k], ate = this.alvo[k] * (this.mergulho && k === this.frente ? .15 : 1);
        if (de !== ate) { this.atual[k] = de < ate ? Math.min(ate, de + passo) : Math.max(ate, de - passo); this.poe(k); }
        if (this.id[k] && this.alvo[k] === 0 && this.atual[k] === 0 && !this.aquece[k] && this.ensaio !== k) this.solta(k);
      }
      this.amb.tick();
    }
    emenda(f, t) {
      const d = this.p[f].dur(), real = d - this.p[f].tempo(), tocou = (t - this.desde[f]) / 1000; if (!(d > 30) || tocou < 15 || !this.vivo(f)) return;
      const o = this.outro(f), prox = this.proxima(this.mus[f]), varia = prox !== this.mus[f];
      const falta = varia ? Math.min(real, MAX + this.extra - tocou) : real;   // faixa muito longa também dá a vez
      if (falta < 14 && falta > 7 && !this.ensaio && this.alvo[o] === 0 && this.atual[o] === 0) { this.carrega(o, prox, varia ? 0 : this.n[f]); this.ensaio = o; }
      if (this.ensaio && falta < 6 && this.vivo(this.ensaio)) { this.ensaio = null; this.volta(o); this.alvo[o] = this.alvo[f]; this.alvo[f] = 0; this.frente = o; this.extra = 0; this.anota((varia ? 'próxima: ' + this.mus[o] : 'emendou') + ' em ' + o); return; }
      if (real < 5) this.mergulho = true;
      if (real < 2) { if (this.ensaio) this.solta(this.ensaio); this.volta(f); this.extra = 0; this.anota('voltou ao começo em ' + f); }
      else if (falta < 1 && real > 20) { if (this.ensaio) this.solta(this.ensaio); this.extra += 30; }
    }
    vigia(f, st, t) {
      const o = this.outro(f), real = t - this.prog[f], mudo = st === 1 && this.ja[f] && real > 2500 ? Math.max(2501, real / 2) : real;   // se o YouTube diz que toca, espera o dobro antes de mexer
      if (mudo < 2500) { if (this.tent && t - this.desde[f] > 5000 && this.vivo(f)) this.tent = 0; return; }
      if (mudo > 4000 && !this.ja[f] && this.ja[o] && !this.tent) { this.passa(f); return; }              // este tocador nunca tocou: usa o que já provou que toca
      if (mudo > 18000) { if (this.tent >= 2) { this.anota('desistiu do vídeo'); this.erro(f); } else this.passa(f); return; }
      if (t - this.acao[f] < 2500) return; const antes = mudo - (t - this.acao[f]); this.acao[f] = t;
      if (st === 0) this.p[f].seek(0);
      if (mudo > 9000 && antes <= 9000) { this.p[f].load(this.id[f]); this.anota('recarregou ' + f + ' estado ' + st); }
      else if (st !== 3) { this.p[f].play(); if (antes <= 0) this.anota('parado em ' + f + ' estado ' + st); }
    }
    musica() { const f = this.frente; return this.id[f] && !this.aquece[f] && this.alvo[f] > 0 ? this.mus[f] : null; }
    tocando() { const f = this.frente; return !!this.musica() && this.p[f].estado() === 1 && this.vivo(f); }
  }
  const M = {Motor, Rodizio, resolver, junta};
  if (typeof module !== 'undefined' && module.exports) module.exports = M; else raiz.MOTOR = M;
})(typeof self !== 'undefined' ? self : this);
