// Reel 65 (novo áudio) · Resultax Internacional · "Saída fiscal não elimina o imposto do seu aluguel" (63,5 s)
// skill-internacional-fotos: câmera = 14 cenas do Pixabay (../assets/montagem.json), pele preta e dourada, gancho com título
// colorido, glitch forte na 1ª transição, 1 trecho em tela cheia de gráficos, entregue sem música.
const A = (p, n = 1, after = 0) => K.at(p, n, after);
const E = (p, n = 1, after = 0) => K.end(p, n, after);
const IMG = (f) => `assets/img/${f}`;
const SPLIT_TOP = 240;
const CHEST = 1250;
const toFull = (t) => { K.layout("full", t); K.hideMouth(t - 0.05, t + 0.5); };
const toSplit = (t) => { K.layout("split", t); K.hideMouth(t - 0.05, t + 0.5); };
const ROW = "display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid rgba(255,255,255,.12);font:700 40px/1.1 var(--fS)";
const ICO = (n, c = "var(--lav)", w = 2.2) => K.icon(n).replace("<svg", `<svg style="width:46px;height:46px;stroke:${c};fill:none;stroke-width:${w};flex:none"`);
const OK = ICO("check", "var(--lav)", 2.6);
const OURO = (x) => `<span style="color:var(--lav);text-shadow:0 0 28px rgba(var(--accRGB),.55)">${x}</span>`;

// ---------- peças da skill (iguais ao Reel 61) ----------
const tituloGancho = (linhas, t0, t1) => {
  const v = K.mk("#ui", "k", "", { left: "0", top: "0", width: "1080px", height: "1920px",
    background: "linear-gradient(180deg,rgba(6,5,3,.80) 0%,rgba(6,5,3,.55) 30%,rgba(6,5,3,0) 50%)" });
  v.setAttribute("data-safe", "ignore");
  K.tl.fromTo(v, { opacity: 0 }, { opacity: 1, duration: 0.25, immediateRender: false }, t0);
  K.out(v, t1);
  const g = K.mk("#ui", "k", linhas.map((l, i) => `<div class="tl${i}" style="opacity:0">${l}</div>`).join(""),
    { left: "90px", width: "900px", top: "290px", textAlign: "center",
      font: "900 55px/1.1 var(--fD)", fontStretch: "110%", letterSpacing: "-.005em", textTransform: "uppercase", color: "#f7f3ea",
      textShadow: "0 4px 26px rgba(0,0,0,.65)" });
  K.tl.set(g, { opacity: 1 }, t0);
  linhas.forEach((_, i) => K.tl.fromTo(g.querySelector(".tl" + i), { opacity: 0, y: 18, filter: "blur(10px)" },
    { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.35, ease: "power3.out", immediateRender: false }, t0 + 0.12 + i * 0.22));
  K.out(g, t1);
};
const telaGrafica = (t0, t1) => {
  const bg = K.mk("#ui", "k", "", { left: "0", top: "0", width: "1080px", height: "1920px",
    background: "radial-gradient(120% 70% at 50% 30%,rgba(201,168,92,.20) 0%,rgba(11,10,8,0) 55%),linear-gradient(180deg,#14110b 0%,#0b0a08 60%,#070605 100%)" });
  bg.setAttribute("data-safe", "ignore");
  K.tl.fromTo(bg, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, t0);
  K.out(bg, t1);
  K.hideMouth(t0 - 0.05, t1);
};
const logo = (t, { y, h, until, escurecer }) => {
  if (escurecer) {
    const v = K.mk("#ui", "k", "", { left: "0", top: "0", width: "1080px", height: "1920px",
      background: "linear-gradient(180deg,rgba(6,5,3,.86) 0%,rgba(6,5,3,.62) 32%,rgba(6,5,3,0) 56%)" });
    v.setAttribute("data-safe", "ignore");
    K.tl.fromTo(v, { opacity: 0 }, { opacity: 1, duration: 0.4, immediateRender: false }, t - 0.15);
    if (until) K.out(v, until);
  }
  const g = K.mk("#ui", "k", `<img src="${IMG("resultax-logo.png")}" style="height:${h}px;display:inline-block;filter:drop-shadow(0 6px 22px rgba(0,0,0,.7)) drop-shadow(0 0 22px rgba(201,168,92,.22))">`,
    { left: "0", width: "1080px", textAlign: "center", top: y + "px" });
  K.tl.fromTo(g, { opacity: 0, scale: 0.94, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.55, ease: "power2.out", immediateRender: false }, t);
  if (until) K.out(g, until);
  return g;
};

// 1) GANCHO "Você fez a saída fiscal" — asa do avião no pôr do sol, em cor, com o título; glitch forte no 1º corte
const tG = A("mudou") - 0.04;
tituloGancho(["Saída fiscal não elimina", `o ${OURO("imposto")} do seu`, "aluguel no Brasil"], 0, A("o aluguel continua") - 0.12);
K.glitch(tG);
K.punch(tG + 0.05, 1.08);

// 2) "mudou de país e achou que tava tudo resolvido no Brasil" — Lisboa vista de cima
K.hideMouth(A("tudo resolvido") - 0.05, A("o aluguel continua"));
K.pill("Tudo resolvido no Brasil?", A("tudo resolvido"), { y: CHEST + 40, icon: "check", up: true, until: A("mas deixou") - 0.05 });

// 3) "mas deixou um imóvel alugado" — entrega de chaves
const t3 = A("mas deixou") - 0.1;
K.punch(t3 + 0.05, 1.1);
K.pill("Imóvel alugado no Brasil", A("imóvel alugado"), { y: CHEST + 40, icon: "folder", up: true, until: A("o aluguel continua") - 0.1 });

// 4) "O aluguel continua entrando na sua conta todos os meses e você nem pensa mais nisso" — SPLIT: extrato
const t4 = A("o aluguel continua") - 0.1;
toSplit(t4);
K.section({ kicker: "Todo mês", title: "O aluguel continua entrando", acc: [3] }, t4 + 0.1, { y: SPLIT_TOP, until: A("só que") - 0.15 });
const CR = (c, m) => `<div class="${c}" style="${ROW}"><span style="display:flex;align-items:center;gap:16px">${ICO("money")}Aluguel recebido <span style="font:600 24px/1 var(--fM);color:var(--muted);letter-spacing:.1em">${m}</span></span><span style="color:var(--lav)">+ R$ •••</span></div>`;
K.panel(`<div style="position:absolute;left:40px;right:40px;top:26px">${CR("r1", "MÊS 1")}${CR("r2", "MÊS 2")}${CR("r3", "MÊS 3").replace(ROW, ROW + ";border:0")}</div>`,
  A("entrando") - 0.15, {
  box: { x: 90, y: 470, w: 900, h: 360 },
  steps: [
    { sel: ".r1", t: A("entrando") },
    { sel: ".r2", t: A("todos os meses") },
    { sel: ".r3", t: A("nem pensa") },
  ],
  until: A("só que") - 0.15,
});

// 5) "Só que fazer a saída fiscal não elimina as obrigações tributárias sobre os rendimentos… no Brasil" — TELA CHEIA de gráficos
const t5 = A("só que") - 0.1;
toFull(t5);
telaGrafica(t5, A("o aluguel recebido") - 0.12);
K.section({ kicker: "Só que", title: "Saída fiscal não elimina", acc: [2] }, t5 + 0.15, { y: 430, size: 84, until: A("o aluguel recebido") - 0.15 });
K.panel(`
  <div style="position:absolute;left:40px;right:40px;top:30px">
    <div class="r1" style="${ROW}"><span style="display:flex;align-items:center;gap:18px">${ICO("send")}Saída fiscal</span><span style="display:flex;align-items:center;gap:12px;color:var(--lav);font-size:32px;letter-spacing:.06em">FEITA ${OK}</span></div>
    <div class="r2" style="${ROW};border:0"><span style="display:flex;align-items:center;gap:18px">${ICO("caption")}Obrigações tributárias</span><span style="color:#ff8a6a;font-size:32px;letter-spacing:.06em">CONTINUAM</span></div>
  </div>`, A("fazer a saída fiscal") - 0.15, {
  box: { x: 90, y: 720, w: 900, h: 260 },
  steps: [
    { sel: ".r1", t: A("fazer a saída fiscal"), sfx: false },
    { sel: ".r2", t: A("obrigações tributárias"), sfx: false },
  ],
  until: A("o aluguel recebido") - 0.15,
});
K.panel(`<div class="c" style="position:absolute;left:40px;right:40px;top:34px;display:flex;align-items:center;gap:22px;font:800 42px/1.15 var(--fS)">${ICO("money", "var(--lav)", 2.4).replace("46px;height:46px", "60px;height:60px")}<span>Sobre os rendimentos<br><span style="color:var(--lav)">gerados no Brasil</span></span></div>`,
  A("rendimentos") - 0.15, {
  box: { x: 90, y: 1060, w: 900, h: 200 },
  steps: [{ sel: ".c", t: A("rendimentos"), sfx: false }],
  until: A("o aluguel recebido") - 0.15,
});

// 6) "O aluguel recebido por quem se tornou não residente possui uma forma própria de tributação" — Nova York
const t6 = A("o aluguel recebido") - 0.1;
toFull(t6);
K.pill("Proprietário não residente", A("quem se tornou"), { y: CHEST + 40, icon: "user", up: true, until: A("forma própria") - 0.05 });
K.punch(A("forma própria"), 1.12);
K.stack([
  { text: "forma própria", t: A("forma própria"), style: "blur" },
  { text: "de tributação", t: A("tributação"), style: "glow" },
], { top: 1150, size: 74, gap: 96, until: A("é preciso") - 0.12 });
K.hideMouth(A("forma própria") - 0.05, A("é preciso"));

// 7) "É preciso verificar se o imposto está sendo retido e recolhido corretamente e se as informações… à Receita Federal" — SPLIT: checklist
const t7 = A("é preciso") - 0.1;
toSplit(t7);
K.section({ kicker: "É preciso verificar", title: "O imposto do aluguel", acc: [2] }, t7 + 0.1, { y: SPLIT_TOP, until: A("e não adianta") - 0.15 });
const CK = (c, txt, b = "") => `<div class="${c}" style="${ROW}${b}"><span>${txt}</span>${OK}</div>`;
K.panel(`<div style="position:absolute;left:40px;right:40px;top:26px">${CK("c1", "Imposto retido")}${CK("c2", "Recolhido corretamente")}${CK("c3", "Informado à Receita Federal", ";border:0")}</div>`,
  A("retido") - 0.2, {
  box: { x: 90, y: 470, w: 900, h: 360 },
  steps: [
    { sel: ".c1", t: A("retido") },
    { sel: ".c2", t: A("recolhido") },
    { sel: ".c3", t: A("prestadas") },
  ],
  until: A("e não adianta") - 0.15,
});

// 8) "E não adianta simplesmente acreditar que a imobiliária já está cuidando de tudo" — reunião com a corretora
const t8 = A("e não adianta") - 0.1;
toFull(t8);
K.stack([
  { text: "não adianta", t: A("não adianta"), style: "blur" },
  { text: "só acreditar", t: A("acreditar"), style: "glow" },
], { top: 1150, size: 74, gap: 96, until: A("a imobiliária") - 0.1 });
K.hideMouth(A("não adianta") - 0.05, A("a imobiliária"));
K.hideMouth(A("a imobiliária") - 0.05, A("para a receita"));
K.pill("“A imobiliária cuida de tudo”", A("a imobiliária"), { y: CHEST + 40, kind: "strike", up: true, until: A("para a receita") - 0.1 });

// 9–10) "Para a Receita, existe um responsável… no caso do proprietário não residente, … recai sobre o procurador no Brasil"
//       SPLIT contínuo sobre duas cenas (advogado assinando → documento): fluxo + carimbo
const t9 = A("para a receita") - 0.1;
toSplit(t9);
K.section({ kicker: "Para a Receita", title: "Existe um responsável", acc: [2] }, t9 + 0.1, { y: SPLIT_TOP, until: A("enquanto") - 0.15 });
K.flow([
  { label: "Proprietário", sub: "não residente", icon: "user", t: A("proprietário") },
  { label: "Procurador", sub: "no Brasil", icon: "caption", t: A("procurador") },
], { box: { x: 90, y: 430, w: 900, h: 300 }, until: A("enquanto") - 0.15 });
K.stamp("RESPONSÁVEL", A("procurador") + 0.45, { x: 470, y: 770, rot: -6, until: A("enquanto") - 0.15 });

// 11) "Enquanto o aluguel entra, a pendência pode estar crescendo silenciosamente" — ampulheta dourada
const t11 = A("enquanto") - 0.1;
toFull(t11);
K.pill("Enquanto o aluguel entra…", A("enquanto") + 0.05, { y: CHEST + 40, icon: "money", up: true, until: A("a pendência") - 0.05 });
K.punch(A("crescendo"), 1.14);
K.flash(A("crescendo") - 0.05, { peak: 0.4 });
K.stack([
  { text: "a pendência", t: A("a pendência"), style: "blur" },
  { text: "cresce", t: A("crescendo"), style: "glow" },
], { top: 1150, size: 80, gap: 100, until: A("fez a saída", 1, 40) - 0.12 });
K.hideMouth(A("a pendência") - 0.05, A("fez a saída", 1, 40));

// 12) "Fez a saída fiscal e manteve imóvel ou outra fonte de renda no Brasil?" — homem surpreso
const t12 = A("fez a saída", 1, 40) - 0.1;
K.punch(t12 + 0.05, 1.06);
K.chain([
  { text: "Fez a saída fiscal?", t: A("fez a saída", 1, 40) + 0.05, icon: "send" },
  { text: "Manteve imóvel ou renda no Brasil?", t: A("manteve"), icon: "folder" },
], { y: CHEST - 60, sep: "↓", up: true, until: A("a resultax") - 0.12 });
K.hideMouth(t12, A("a resultax"));

// 13) "A Resultax Internacional verifica e organiza sua situação fiscal" — SPLIT: logo + checklist
const t13 = A("a resultax") - 0.1;
toSplit(t13);
logo(A("resultax"), { y: SPLIT_TOP + 10, h: 250, until: A("clica") - 0.15 });
K.panel(`
  <div style="position:absolute;left:40px;right:40px;top:34px">
    <div class="c1" style="${ROW}"><span>Verifica</span>${OK}</div>
    <div class="c2" style="${ROW};border:0"><span>Organiza sua situação fiscal</span>${OK}</div>
  </div>`, A("verifica") - 0.15, {
  box: { x: 90, y: 600, w: 900, h: 270 },
  steps: [
    { sel: ".c1", t: A("verifica") },
    { sel: ".c2", t: A("organiza") },
  ],
  until: A("clica") - 0.15,
});

// 14) CTA "Clica no link da Bio e fale com a gente"
const t14 = A("clica") - 0.1;
toFull(t14);
logo(t14 + 0.15, { y: 330, h: 290, escurecer: true });
K.cta("Link na bio", A("clica"), { y: 1300, w: 760, clickAt: A("link") - A("clica") + 0.05 });

// legenda (rastreio fixo, centralizada; só em tela cheia)
K.mouthCaps({ accent: ["saída", "fiscal", "Brasil", "imóvel", "alugado", "aluguel", "obrigações", "tributárias", "rendimentos", "residente",
  "tributação", "imposto", "Receita", "Federal", "imobiliária", "responsável", "procurador", "pendência", "renda", "Resultax", "Bio", "link"] });

// ===================== TRILHA DE EFEITOS — desenhada à mão (padrão skill-internacional-fotos) =====================
const V = {"glitch-forte": 0.135, "sopro-sobe": 0.156, "sopro-desce": 0.148, "sopro-curto": 0.12, "carimbo": 0.493, "impacto": 0.402, "pop1": 0.178, "pop2": 0.176, "pop3": 0.17, "tick": 0.257, "check": 0.131, "ding": 0.111, "moeda": 0.109, "brilho": 0.14, "erro": 0.052, "alerta": 0.05, "tictac": 0.33, "glitch": 0.098, "click": 0.313};
// eventos primeiro; depois as trocas de cena (24 cenas): troca de layout = sopro sobe/desce; troca simples = sopro curto
// só se não houver outro efeito a menos de 0,45 s (o vídeo ficou bem mais picado, o som não pode acompanhar cada corte)
const EV = [];
const S = (nome, t) => EV.push([nome, t]);
document.querySelectorAll('#vsl audio[src^="assets/sfx/"]').forEach((a) => a.remove());
S("pop1", A("tudo resolvido"));                 // tudo resolvido?
S("pop2", A("imóvel alugado"));                 // imóvel alugado
S("moeda", A("entrando"));                      // aluguel entrando
S("pop2", A("todos os meses"));
S("pop3", A("nem pensa"));
S("check", A("fazer a saída fiscal"));          // saída fiscal FEITA
S("alerta", A("obrigações tributárias"));       // obrigações CONTINUAM
S("ding", A("rendimentos"));                    // rendimentos no Brasil
S("pop1", A("quem se tornou"));                 // proprietário não residente
S("tick", A("tributação"));                     // forma própria de tributação
S("tick", A("retido"));                         // checklist
S("tick", A("recolhido"));
S("check", A("prestadas"));
S("erro", A("a imobiliária"));                  // "a imobiliária cuida de tudo" ✕
S("pop1", A("proprietário"));                   // fluxo
S("pop3", A("procurador"));
S("carimbo", A("procurador") + 0.55);           // RESPONSÁVEL
S("tictac", A("a pendência"));                  // pendência crescendo
S("impacto", A("crescendo") - 0.05);
S("pop1", A("fez a saída", 1, 40) + 0.05);      // fez a saída fiscal?
S("pop2", A("manteve"));
S("brilho", A("resultax") + 0.05);              // logo
S("check", A("organiza"));                      // organiza ✓
S("click", A("link") + 0.05);                   // botão
const ANTES = { sobe: 0.26, desce: 0.15, curto: 0.12 };
const CORTES = [[1.69, "glitch-forte"], [3.84, "curto"], [5.88, "curto"], [8.06, "sobe"], [10.47, "curto"], [13.34, "curto"], [21.12, "desce"],
  [23.72, "curto"], [26.45, "sobe"], [29.39, "curto"], [30.94, "curto"], [34.52, "desce"], [36.56, "curto"], [38.64, "sobe"], [42.36, "curto"],
  [44.74, "curto"], [48.24, "desce"], [49.63, "curto"], [53.05, "curto"], [54.98, "curto"], [57.22, "sobe"], [58.62, "curto"], [61.7, "desce"]];
CORTES.forEach(([t, k]) => {
  if (k.startsWith("glitch")) return EV.push([k, t - 0.03]);
  const ts = t - ANTES[k];
  if (k === "curto" && EV.some(([, u]) => Math.abs(u - ts) < 0.45)) return;
  EV.push(["sopro-" + k, ts]);
});
EV.sort((x, y) => x[1] - y[1]).forEach(([n, t]) => K.sfx(n, t, V[n]));

// punch alternado nas trocas simples em tela cheia (o corte fica mais dinâmico)
[[3.84, 1.1], [5.88, 1.04], [23.72, 1.1], [36.56, 1.06], [49.63, 1.1], [54.98, 1.08]].forEach(([t, z]) => K.punch(t, z));
