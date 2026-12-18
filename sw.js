/* MR. SVALE — service worker: dopo la prima apertura il gioco funziona del tutto offline.
   Strategia: prima la copia salvata, la rete solo per ciò che manca.
   Gli aggiornamenti li gestisce la pagina (avviso "Aggiornamento disponibile"), che rinfresca questa cache. */
const CACHE = 'mrsvale-v1';
const CORE = ['./', 'index.html', 'words.js', 'svale.webp', 'volto2.webp', 'icon-192.png', 'icon-512.png', 'manifest.webmanifest'];
const FONT_CSS = 'https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Unbounded:wght@600;800;900&display=swap';

self.addEventListener('install', e => e.waitUntil((async () => {
  const c = await caches.open(CACHE);
  await Promise.all(CORE.map(u => fetch(u, {cache: 'reload'}).then(r => r.ok ? c.put(u, r) : null).catch(() => {})));
  try { // font Google: foglio di stile + tutti i file dei caratteri
    const r = await fetch(FONT_CSS);
    if (r.ok) {
      const css = await r.clone().text(); await c.put(FONT_CSS, r);
      const urls = [...new Set(css.match(/https:\/\/fonts\.gstatic\.com\/[^)'"\s]+/g) || [])];
      await Promise.all(urls.map(u => fetch(u).then(x => x.ok ? c.put(u, x) : null).catch(() => {})));
    }
  } catch (err) {}
  await self.skipWaiting();
})()));

self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k !== CACHE && k.startsWith('mrsvale-')) await caches.delete(k);
  await self.clients.claim();
})()));

self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET') return;
  const u = new URL(r.url);
  if (u.search.includes('check=')) return;                 // controllo versione: sempre dalla rete
  const font = /(^|\.)fonts\.(googleapis|gstatic)\.com$/.test(u.hostname), mine = u.origin === location.origin;
  if (!mine && !font) return;
  e.respondWith((async () => {
    const c = await caches.open(CACHE);
    const hit = await c.match(r, {ignoreSearch: mine}) || (r.mode === 'navigate' ? await c.match('index.html') : null);
    if (hit) return hit;
    try { const res = await fetch(r); if (res.ok) c.put(r, res.clone()); return res }
    catch (err) { return Response.error() }
  })());
});
