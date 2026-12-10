// FreelanceHub service worker: bütün dosyaları önbelleğe alır, internet yokken önbellekten açar (İOG5)
const SURUM = "freelancehub-v3";
const DOSYALAR = [
  "./", "./index.html", "./css/style.css", "./js/veri.js", "./js/app.js",
  "./manifest.webmanifest", "./img/ikon-192.png", "./img/ikon-512.png"
];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(SURUM).then((c) => c.addAll(DOSYALAR)).then(() => self.skipWaiting()));
});

// Eski sürümün önbelleğini temizle
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys()
    .then((anahtarlar) => Promise.all(anahtarlar.filter((a) => a !== SURUM).map((a) => caches.delete(a))))
    .then(() => self.clients.claim()));
});

// Önce önbellek, yoksa ağ
self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then((yanit) => yanit || fetch(e.request)));
});
