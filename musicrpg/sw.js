/* Music RPG — modo offline.
   Guarda o site, os catálogos e os efeitos locais (sons/fx). Música e ambientes do YouTube NÃO funcionam sem internet.
   Páginas e catálogos: rede primeiro (para receber atualizações), cache se estiver sem rede.
   Efeitos (mp3): cache primeiro; a aba Configurações pode baixar todos de uma vez. */
const SHELL = 'musicrpg-shell-v38', FXC = 'musicrpg-fx';
const PRE = ['./', 'index.html', 'manifest.webmanifest', 'app/icone.svg', 'app/icone-192.png', 'app/icone-512.png', 'app/apple-touch-icon.png', 'catalogo/musicas.json?v=30', 'catalogo/ambientes.json?v=3', 'catalogo/efeitos.json?v=3', 'catalogo/fundos.json?v=4', 'catalogo/cenarios.json?v=3'];
self.addEventListener('install', e => { e.waitUntil(caches.open(SHELL).then(c => Promise.all(PRE.map(u => c.add(new Request(u, {cache: 'reload'})).catch(() => {})))).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('musicrpg-shell-') && k !== SHELL).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
async function intervalo(resp, range){
  const m = /bytes=(\d*)-(\d*)/.exec(range || ''); if (!m) return resp;
  const buf = await resp.arrayBuffer(), tot = buf.byteLength; let a = m[1] === '' ? Math.max(0, tot - +m[2]) : +m[1], b = m[1] !== '' && m[2] !== '' ? +m[2] : tot - 1; if (m[1] === '') b = tot - 1;
  if (a >= tot) return new Response(null, {status: 416, headers: {'Content-Range': 'bytes */' + tot}});
  b = Math.min(b, tot - 1);
  return new Response(buf.slice(a, b + 1), {status: 206, statusText: 'Partial Content', headers: {'Content-Type': resp.headers.get('Content-Type') || 'audio/mpeg', 'Content-Range': 'bytes ' + a + '-' + b + '/' + tot, 'Content-Length': String(b - a + 1), 'Accept-Ranges': 'bytes'}});
}
self.addEventListener('fetch', ev => {
  const rq = ev.request, u = new URL(rq.url);
  if (rq.method !== 'GET' || u.origin !== location.origin || !u.pathname.includes('/musicrpg/')) return;
  if (u.pathname.includes('/sons/fx/')) {
    ev.respondWith((async () => {
      const c = await caches.open(FXC), hit = await c.match(new Request(u.href.split('?')[0]));
      if (hit) return intervalo(hit.clone(), rq.headers.get('range'));
      const r = await fetch(new Request(u.href, {headers: {}})).catch(() => null);   // sem Range: guarda o arquivo inteiro
      if (r && r.ok) { c.put(new Request(u.href.split('?')[0]), r.clone()); return intervalo(r, rq.headers.get('range')); }
      return r || new Response('', {status: 504});
    })());
    return;
  }
  ev.respondWith((async () => {
    const c = await caches.open(SHELL);
    try { const r = await fetch(rq); if (r && r.ok) c.put(rq, r.clone()); return r; }
    catch (e) { const h = await c.match(rq) || await c.match(rq, {ignoreSearch: true}) || (rq.mode === 'navigate' ? await c.match('index.html') : null); return h || new Response('Sem conexão.', {status: 503}); }
  })());
});
