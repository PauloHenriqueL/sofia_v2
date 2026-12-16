self.addEventListener("push", (evento) => {
  const aviso = evento.data ? evento.data.json() : {};
  evento.waitUntil((async () => {
    await self.registration.showNotification(aviso.titulo || "Sofia", {
      body: aviso.corpo || "",
      data: { url: aviso.url || "/painel/pendencias" },
      icon: "/painel/static/icone-192.png",
      badge: "/painel/static/icone-192.png",
      vibrate: [300, 120, 300, 120, 300],
      requireInteraction: true,
      silent: false,
    });
    const abertas = await self.clients.matchAll({ type: "window" });
    abertas.forEach((janela) => janela.postMessage("chamado"));
  })());
});

self.addEventListener("notificationclick", (evento) => {
  evento.notification.close();
  const url = evento.notification.data.url;
  evento.waitUntil((async () => {
    const abertas = await self.clients.matchAll({ type: "window" });
    const janela = abertas.find((j) => j.url.includes("/painel/"));
    if (janela) {
      await janela.focus();
      return janela.navigate(url);
    }
    return self.clients.openWindow(url);
  })());
});
