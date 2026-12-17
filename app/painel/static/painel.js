const vapid = document.currentScript.dataset.vapid;

function chaveVapid(base64) {
  const preenchido = (base64 + "=".repeat((4 - (base64.length % 4)) % 4)).replace(/-/g, "+").replace(/_/g, "/");
  return Uint8Array.from(atob(preenchido), (c) => c.charCodeAt(0));
}

function tocarSom() {
  const ctx = new AudioContext();
  [0, 0.25, 0.5].forEach((inicio) => {
    const osc = ctx.createOscillator();
    const ganho = ctx.createGain();
    osc.frequency.value = 880;
    ganho.gain.setValueAtTime(0.25, ctx.currentTime + inicio);
    ganho.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + inicio + 0.2);
    osc.connect(ganho).connect(ctx.destination);
    osc.start(ctx.currentTime + inicio);
    osc.stop(ctx.currentTime + inicio + 0.2);
  });
}

async function prepararPush() {
  if (!("serviceWorker" in navigator) || !("PushManager" in window) || !vapid) return;
  const registro = await navigator.serviceWorker.register("/painel/sw.js", { scope: "/painel/" });
  navigator.serviceWorker.addEventListener("message", tocarSom);
  const botoes = document.querySelectorAll("[data-ativar-push]");
  if (Notification.permission === "granted" && (await registro.pushManager.getSubscription())) return;
  botoes.forEach((botao) => {
    botao.hidden = false;
    botao.addEventListener("click", async () => {
      if ((await Notification.requestPermission()) !== "granted") return;
      const inscricao = await registro.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: chaveVapid(vapid) });
      const resposta = await fetch("/painel/push/inscrever", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(inscricao),
      });
      if (resposta.ok) botoes.forEach((b) => (b.hidden = true));
    });
  });
}

function rolarParaOFim(caixa) {
  caixa.scrollTop = caixa.scrollHeight;
}

function acompanhar(caixa) {
  rolarParaOFim(caixa);
  setInterval(async () => {
    const resposta = await fetch(caixa.dataset.atualizar);
    if (!resposta.ok) return;
    const html = await resposta.text();
    if (html === caixa.dataset.ultimo) return;
    const noFim = caixa.scrollHeight - caixa.scrollTop - caixa.clientHeight < 60;
    caixa.innerHTML = html;
    caixa.dataset.ultimo = html;
    if (noFim) rolarParaOFim(caixa);
  }, 5000);
}

document.addEventListener("submit", (evento) => {
  const pergunta = evento.target.dataset.confirmar;
  if (pergunta && !confirm(pergunta)) evento.preventDefault();
});

document.addEventListener("click", (evento) => {
  const dica = evento.target.closest(".dica");
  document.querySelectorAll(".dica[data-aberta]").forEach((d) => d !== dica && delete d.dataset.aberta);
  if (dica) dica.toggleAttribute("data-aberta");

  const abrir = evento.target.closest("[data-abrir]");
  if (abrir) {
    const dialogo = document.getElementById(abrir.dataset.abrir);
    dialogo.addEventListener("close", () => abrir.focus(), { once: true });
    dialogo.showModal();
  }
  if (evento.target.matches("dialog") || evento.target.closest("[data-fechar]")) evento.target.closest("dialog").close();
});

document.addEventListener("focusout", (evento) => evento.target.closest(".dica")?.removeAttribute("data-calada"));

document.addEventListener("keydown", (evento) => {
  if (evento.key === "Escape") {
    document.querySelectorAll(".dica[data-aberta]").forEach((d) => delete d.dataset.aberta);
    document.activeElement.closest(".dica")?.toggleAttribute("data-calada", true);
  }
  const caixa = evento.target.closest(".escrever textarea");
  if (caixa && evento.key === "Enter" && !evento.shiftKey && caixa.value.trim()) {
    evento.preventDefault();
    caixa.form.requestSubmit();
  }
});

prepararPush();
document.querySelectorAll("[data-atualizar]").forEach(acompanhar);
if (matchMedia("(min-width: 861px)").matches) document.querySelector("[data-foco]")?.focus();
