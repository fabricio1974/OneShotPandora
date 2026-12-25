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
    return limpa(r, T);
  }
  function limpa(r, T) {
    const amb = tem(T.AMB, r.amb) ? r.amb : null, mus = tem(T.MUS, r.mus) ? r.mus : null;
    return {nome: String(r.nome || 'Cena').slice(0, 60), tom: r.tom || 'nada', amb, av: amb ? vol(r.av, 50) : 0, mus, mv: mus ? vol(r.mv, 60) : 0, reserva: mus && Array.isArray(r.reserva) ? r.reserva.filter(k => tem(T.MUS, k)) : []};
  }
  /* Acrescenta faixas e cenas gravadas em duet/presets, se houver. Só aceita códigos de vídeo válidos. */
  function junta(T, pr) {
    if (!pr || typeof pr !== 'object') return;
    const ok = k => /^[a-z0-9-]{1,40}$/i.test(k) && !['__proto__', 'constructor', 'prototype'].includes(k);
    Object.entries(pr.faixas || {}).forEach(([k, v]) => { if (ok(k) && !tem(T.AMB, k) && v && Array.isArray(v.ids) && v.ids.length && v.ids.every(i => /^[\w-]{11}$/.test(i))) T.MUS[k] = {nome: String(v.nome || k), obra: String(v.obra || ''), ids: v.ids.slice(0, 6)}; });
    Object.entries(pr.cenas || {}).forEach(([k, v]) => { if (ok(k) && v && typeof v === 'object') T.CENAS[k] = Object.assign({}, T.CENAS[k] || {}, v); });
  }

  class Motor {
    constructor({a, b, amb, agora, T, aviso}) {
      this.p = {a, b}; this.amb = amb; this.agora = agora || (() => Date.now()); this.T = T; this.aviso = aviso || (() => {});
      this.alvo = {a: 0, b: 0}; this.atual = {a: 0, b: 0}; this.id = {a: null, b: null}; this.mus = {a: null, b: null}; this.n = {a: 0, b: 0};
      this.parado = {a: 0, b: 0}; this.frente = 'a'; this.mestre = .8; this.ligado = false; this.pedido = null; this.emendaAte = 0; this.vez = 0; this.falhou = new Map();
    }
    outro(k) { return k === 'a' ? 'b' : 'a'; }
    volume(v) { this.mestre = v; this.amb.mestre(v); this.poe('a'); this.poe('b'); }
    poe(k) { this.p[k].vol(Math.round(this.atual[k] * this.mestre)); }
    carrega(k, mus, i) { this.mus[k] = mus; this.n[k] = i || 0; this.id[k] = this.T.MUS[mus].ids[this.n[k]]; this.atual[k] = 0; this.parado[k] = 0; this.p[k].vol(0); this.p[k].load(this.id[k]); }
    liga() { this.ligado = true; if (this.pedido) this.aplica(this.pedido); }
    desliga() { this.ligado = false; ['a', 'b'].forEach(k => { this.alvo[k] = this.atual[k] = 0; this.mus[k] = this.id[k] = null; this.p[k].vol(0); this.p[k].pause(); }); this.amb.toca(null, 0); }
    /* Música que não abriu fica de lado por 5 minutos e depois ganha outra chance. */
    ruim(m) { const t = this.falhou.get(m); if (t === undefined) return false; if (this.agora() - t < 300000) return true; this.falhou.delete(m); return false; }
    escolhe(r) { return r.mus ? [r.mus].concat(r.reserva || []).find(m => !this.ruim(m)) || null : null; }
    aplica(r) {
      this.pedido = r; if (!this.ligado) return;
      this.amb.toca(r.amb, r.av);
      const f = this.frente, t = this.outro(f);
      const mus = this.escolhe(r);
      if (!mus) { this.alvo.a = this.alvo.b = 0; return; }
      if (this.mus[f] === mus) { this.alvo[f] = r.mv; this.alvo[t] = 0; return; }        // mesma faixa: só ajusta o volume
      if (this.mus[t] === mus) { this.frente = t; this.alvo[t] = r.mv; this.alvo[f] = 0; return; }   // ainda estava saindo: volta
      this.alvo[f] = 0; this.carrega(t, mus); this.alvo[t] = r.mv; this.frente = t;
    }
    /* O vídeo não abriu: tenta outro vídeo da mesma música, depois a música de reserva da cena; sem nada, fica só o ambiente. */
    erro(k) {
      const m = this.mus[k]; if (!m) return;
      if (this.n[k] + 1 < this.T.MUS[m].ids.length) { this.carrega(k, m, this.n[k] + 1); return; }
      this.falhou.set(m, this.agora()); this.mus[k] = this.id[k] = null; this.alvo[k] = this.atual[k] = 0;
      const r = this.pedido, outra = r ? this.escolhe(r) : null; this.aviso(m, outra); if (r && this.ligado && k === this.frente) this.aplica(r);
    }
    /* Chamado umas 5 vezes por segundo; usa o relógio, então funciona mesmo se o navegador atrasar. */
    tick() {
      const t = this.agora(), dt = this.vez ? Math.min(2, (t - this.vez) / 1000) : 0; this.vez = t; if (!this.ligado) return;
      const f = this.frente;
      if (this.id[f] && this.alvo[f] > 0 && t > this.emendaAte) {
        const d = this.p[f].dur(), falta = d - this.p[f].tempo();
        if (d > 20 && falta < 8) { const o = this.outro(f), v = this.alvo[f]; this.carrega(o, this.mus[f], this.n[f]); this.alvo[o] = v; this.alvo[f] = 0; this.frente = o; this.emendaAte = t + 15000; }
      }
      for (const k of ['a', 'b']) {
        const passo = 22 * dt, de = this.atual[k], ate = this.alvo[k];
        if (de !== ate) { this.atual[k] = de < ate ? Math.min(ate, de + passo) : Math.max(ate, de - passo); this.poe(k); }
        if (!this.id[k]) continue;
        if (this.alvo[k] === 0) { if (this.atual[k] === 0) { this.p[k].pause(); this.id[k] = this.mus[k] = null; } continue; }
        const st = this.p[k].estado();               // 1 tocando, 3 carregando, 0 acabou, 2 pausado, -1/5 parado
        if (st === 1 || st === 3) { this.parado[k] = 0; continue; }
        this.parado[k] += dt;
        if (this.parado[k] >= 2) { this.parado[k] = 0; if (st === 0) { this.p[k].load(this.id[k]); } else this.p[k].play(); }
      }
      this.amb.tick();
    }
    musica() { return this.mus[this.frente]; }
    tocando() { const f = this.frente; return !!this.id[f] && this.p[f].estado() === 1; }
  }
  const M = {Motor, resolver, junta};
  if (typeof module !== 'undefined' && module.exports) module.exports = M; else raiz.MOTOR = M;
})(typeof self !== 'undefined' ? self : this);
