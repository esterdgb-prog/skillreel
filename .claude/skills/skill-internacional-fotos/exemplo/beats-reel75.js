// Reel 75 · Resultax Internacional · pele preta e dourada da logo (../pele-resolvida.json) · "Recebi o Green Card" (44,9 s)
// Sem apresentador (skill-internacional-fotos): a câmera é a montagem de 12 cenas do Pixabay (../assets/montagem.json),
// cortada nas viradas de frase. Prazos conferidos no gov.br/Receita Federal (../assets/SOURCES.md).
const A = (p, n = 1, after = 0) => K.at(p, n, after);
const E = (p, n = 1, after = 0) => K.end(p, n, after);
const IMG = (f) => `assets/img/${f}`;
const SPLIT_TOP = 240;
const CHEST = 1250;
const toFull = (t) => { K.layout("full", t); K.hideMouth(t - 0.05, t + 0.5); };
// pos: enquadramento da cena no quadro de baixo (o padrão é 45%; suba quando o rosto estiver no alto do clipe)
const toSplit = (t, pos) => {
  const L = K.LAY.split, p0 = L.pos; if (pos) L.pos = () => pos;
  K.layout("split", t); L.pos = p0; K.hideMouth(t - 0.05, t + 0.5); };
const ROW = "display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid rgba(255,255,255,.12);font:700 40px/1.1 var(--fS)";
const SRC = "font:500 19px/1.3 var(--fM);color:var(--muted);letter-spacing:.05em";
const ICO = (n, c = "var(--lav)", w = 2.2, s = 46) => K.icon(n).replace("<svg", `<svg style="width:${s}px;height:${s}px;stroke:${c};fill:none;stroke-width:${w};flex:none"`);
const OK = ICO("check", "var(--lav)", 2.6);
const OURO = (x) => `<span style="color:var(--lav);text-shadow:0 0 28px rgba(var(--accRGB),.55)">${x}</span>`;
// cortes de cena da montagem (../assets/montagem.json)
const C = [0, 1.85, 4.24, 6.08, 10.30, 13.34, 20.03, 24.58, 27.50, 30.20, 38.47, 42.53];
const tituloGancho = (linhas, t0, t1) => {
  const v = K.mk("#ui", "k", "", { left: "0", top: "0", width: "1080px", height: "1920px",
    background: "linear-gradient(180deg,rgba(6,5,3,.80) 0%,rgba(6,5,3,.55) 30%,rgba(6,5,3,0) 50%)" });
  v.setAttribute("data-safe", "ignore");
  K.tl.fromTo(v, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, t0);
  K.out(v, t1);
  const g = K.mk("#ui", "k", linhas.map((l, i) => `<div class="tl${i}" style="opacity:0">${l}</div>`).join(""),
    { left: "90px", width: "900px", top: "290px", textAlign: "center",
      whiteSpace: "nowrap", font: "900 56px/1.16 var(--fD)", fontStretch: "110%", letterSpacing: "-.005em", textTransform: "uppercase", color: "#f7f3ea",
      textShadow: "0 4px 26px rgba(0,0,0,.65)" });
  K.tl.set(g, { opacity: 1 }, t0);
  linhas.forEach((_, i) => K.tl.fromTo(g.querySelector(".tl" + i), { opacity: 0, y: 18, filter: "blur(10px)" },
    { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.32, ease: "power3.out", immediateRender: false }, t0 + 0.05 + i * 0.18));
  K.out(g, t1);
};
const telaGrafica = (t0, t1) => {
  const bg = K.mk("#ui", "k", "", { left: "0", top: "0", width: "1080px", height: "1920px",
    background: "radial-gradient(120% 70% at 50% 30%,rgba(201,168,92,.20) 0%,rgba(11,10,8,0) 55%),linear-gradient(180deg,#14110b 0%,#0b0a08 60%,#070605 100%)" });
  bg.setAttribute("data-safe", "ignore");
  K.tl.fromTo(bg, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, t0);
  K.out(bg, t1);
  K.hideMouth(t0 - 0.05, t1 + 0.1);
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

// 1–2) GANCHO "Recebi o Green Card. Deixei de ser residente fiscal no Brasil?" — Estátua da Liberdade → homem pensando na janela
tituloGancho(["Green Card não encerra", `sua ${OURO("residência fiscal")}`, "no Brasil"], 0, C[2] - 0.12);
K.glitch(C[1]);
K.punch(C[1] + 0.05, 1.08);
K.pill("Dúvida comum", A("deixei de"), { y: CHEST + 40, icon: "chat", up: true, until: C[2] - 0.1 });

// 3) "Não automaticamente." — advogado sério
K.punch(C[2], 1.06);
K.stack([
  { text: "não", t: Math.max(A("não"), C[2] + 0.04), style: "blur" },
  { text: "automaticamente", t: A("automaticamente"), style: "glow" },
], { top: 1130, size: 68, gap: 90, until: C[3] - 0.08 });
K.hideMouth(C[2] - 0.02, C[3]);

// 4) "O Green Card é o documento que permite a sua permanência nos Estados Unidos" — SPLIT: cartão + o que ele faz
const t4 = C[3];
toSplit(t4);
K.section({ kicker: "O que ele é", title: "Green Card", acc: [0, 1] }, t4 + 0.12, { y: SPLIT_TOP, size: 66, until: C[4] - 0.15 });
K.panel(`
  <div class="gc" style="position:absolute;left:36px;top:36px;width:370px;height:236px;border-radius:24px;box-sizing:border-box;padding:26px 28px;background:linear-gradient(135deg,#e6d29a,#c9a85c 55%,#a8873f);color:#17130a;box-shadow:0 16px 44px rgba(0,0,0,.5)">
    <div style="font:800 21px/1 var(--fM);letter-spacing:.1em">GREEN CARD</div>
    <div style="display:flex;gap:22px;align-items:center;margin-top:28px">
      <div style="width:92px;height:112px;border-radius:14px;background:rgba(23,19,10,.16);display:flex;align-items:center;justify-content:center">${ICO("user", "#17130a", 2, 60)}</div>
      <div style="flex:1"><div style="height:14px;border-radius:7px;background:rgba(23,19,10,.42)"></div><div style="height:14px;border-radius:7px;background:rgba(23,19,10,.26);margin-top:16px;width:80%"></div><div style="height:14px;border-radius:7px;background:rgba(23,19,10,.26);margin-top:16px;width:56%"></div></div></div></div>
  <div class="tx" style="position:absolute;left:440px;right:26px;top:74px">
    <div style="font:600 24px/1 var(--fM);letter-spacing:.16em;color:var(--lavT);text-transform:uppercase">Documento</div>
    <div style="font:800 46px/1.14 var(--fS);margin-top:18px">permite a sua<br>permanência</div></div>
  <div class="et" style="position:absolute;left:36px;right:36px;top:306px;display:flex;align-items:center;gap:20px;padding:26px 28px;border-radius:20px;background:rgba(var(--accRGB),.13);border:1px solid rgba(var(--accRGB),.45);font:800 40px/1.1 var(--fS)">${OK}<span>nos Estados Unidos</span></div>`, A("green card", 2) - 0.1, {
  box: { x: 90, y: 400, w: 900, h: 440 },
  steps: [
    { sel: ".gc", t: A("green card", 2) },
    { sel: ".tx", t: A("permite"), anim: "slide" },
    { sel: ".et", t: A("estados unidos"), anim: "slide" },
  ],
  until: C[4] - 0.15,
});

// 5) "Para deixar de ser residente fiscal no Brasil" — praia de Copacabana
const t5 = C[4];
toFull(t5);
K.stack([
  { text: "deixar de ser", t: A("deixar de"), style: "blur" },
  { text: "residente fiscal", t: A("residente fiscal", 2), style: "glow" },
  { text: "no Brasil", t: A("no brasil", 2), style: "blur" },
], { top: 1130, size: 72, gap: 92, until: C[5] - 0.08 });
K.hideMouth(t5, C[5]);

// 6) "de forma regular, é preciso fazer a saída fiscal" — mulher no escritório → TELA CHEIA: comunicação + declaração
K.punch(C[5], 1.0);
K.pill("Do jeito certo", A("de forma"), { y: CHEST + 40, icon: "check", up: true, until: A("é preciso") - 0.05 });
K.punch(A("é preciso"), 1.1);
const t6 = A("a comunicação") - 0.06;
K.stack([
  { text: "é preciso fazer", t: A("é preciso"), style: "blur" },
  { text: "a saída fiscal", t: A("saída fiscal"), style: "glow" },
], { top: 1150, size: 76, gap: 98, until: t6 - 0.02 });
K.hideMouth(A("é preciso") - 0.05, t6);
telaGrafica(t6, C[6] - 0.02);
K.section({ kicker: "Saída fiscal", title: "São duas etapas", acc: [1, 2] }, t6 + 0.08, { y: 500, size: 84, until: C[6] - 0.1 });
const ETAPA = (cls, top, n, t1, t2, on) => `<div class="${cls}" style="position:absolute;left:36px;right:36px;top:${top}px;height:200px;border-radius:24px;box-sizing:border-box;padding:0 30px;display:flex;align-items:center;gap:28px;${on
  ? "background:linear-gradient(90deg,var(--btnA),var(--btnB));box-shadow:var(--glow);color:var(--onAcc,#17130a)" : "background:rgba(255,255,255,.05);border:1px solid rgba(var(--accRGB),.35)"}">
  <div style="flex:none;width:100px;height:100px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:900 50px/1 var(--fS);border:4px solid ${on ? "var(--onAcc,#17130a)" : "var(--lav)"};${on ? "" : "color:var(--lav)"}">${n}</div>
  <div><div style="font:800 44px/1.1 var(--fS)">${t1}</div><div style="font:600 30px/1.25 var(--fS);margin-top:10px;${on ? "opacity:.88" : "color:var(--lavT)"}">${t2}</div></div></div>`;
K.panel(`
  <div style="position:absolute;left:110px;top:236px;width:6px;height:44px;border-radius:3px;background:var(--lav)"></div>
  ${ETAPA("e1", 36, "1", "Comunicação", "até o fim de fevereiro do ano seguinte", false)}
  ${ETAPA("e2", 280, "2", "Declaração", "no prazo do Imposto de Renda", true)}
  <div class="src" style="position:absolute;left:40px;right:40px;top:506px;${SRC}">FONTE: RECEITA FEDERAL · GOV.BR · CONFIRME AS DATAS DO ANO</div>`, t6 + 0.2, {
  box: { x: 90, y: 700, w: 900, h: 554 },
  steps: [
    { sel: ".e1", t: t6 + 0.3, anim: "slide" },
    { sel: ".e2", t: A("declaração"), anim: "slide" },
    { sel: ".src", t: A("saída definitiva"), anim: "fade" },
  ],
  until: C[6] - 0.1,
});

// 7) "Sem ela, você pode continuar sendo considerado residente fiscal no Brasil" — homem preocupado no computador
const t7 = C[6];
K.punch(t7, 1.0);
K.pill("Saída fiscal", A("sem ela"), { y: CHEST + 40, kind: "strike", up: true, until: A("pode continuar") - 0.05 });
K.punch(A("pode continuar"), 1.08);
K.flash(A("residente fiscal", 3) - 0.06, { peak: 0.4 });
K.stack([
  { text: "pode continuar", t: A("pode continuar"), style: "blur" },
  { text: "residente fiscal", t: A("residente fiscal", 3), style: "glow" },
  { text: "no Brasil", t: A("no brasil", 3), style: "blur" },
], { top: 1130, size: 72, gap: 92, until: C[7] - 0.08 });
K.hideMouth(A("pode continuar") - 0.05, C[7]);

// 8–9) "a renda que você recebe nos Estados Unidos pode ter que ser declarada também aqui" — SPLIT: 2 cards
const t8 = C[7];
toSplit(t8);
K.section({ kicker: "Com isso", title: "Sua renda nos Estados Unidos", acc: [3, 4] }, A("a renda") - 0.35, { y: SPLIT_TOP, size: 52, until: C[9] - 0.12 });
const cards = K.grid([
  { img: IMG("px-2568782-eua.jpg"), label: "Recebida nos EUA", icon: "money", t: A("você recebe") },
  { img: IMG("px-2690912-brasil.jpg"), label: "Declarada no Brasil", icon: "caption", t: A("declarada") },
], { top: 410, cols: 2, w: 435, h: 370, gx: 30, gy: 22, until: C[9] - 0.12 });
K.pill("Pode ter que ser declarada aqui também", A("também aqui"), { y: 806, icon: "plus", up: true, until: C[9] - 0.12 });

// 10) "O Green Card resolve a sua situação imigratória nos Estados Unidos" — rio e prédios de Chicago
const t10 = C[9];
toFull(t10);
K.pill("Para morar nos EUA", A("green card", 3) + 0.1, { y: CHEST + 40, icon: "check", up: true, until: A("situação") - 0.05 });
K.punch(A("situação"), 1.1);
const t11 = A("a saída fiscal", 2) - 0.03;
K.stack([
  { text: "a situação", t: A("situação"), style: "blur" },
  { text: "imigratória", t: A("imigratória"), style: "glow" },
  { text: "nos Estados Unidos", t: A("nos estados unidos", 3), style: "blur" },
], { top: 1130, size: 70, gap: 92, until: t11 - 0.05 });
K.hideMouth(A("situação") - 0.05, t11);

// 11) "A saída fiscal resolve a sua situação fiscal no Brasil" — TELA CHEIA: cada um resolve uma coisa
telaGrafica(t11, C[10] - 0.02);
K.section({ kicker: "Não confunda", title: "São coisas diferentes", acc: [2] }, t11 + 0.08, { y: 560, size: 80, until: C[10] - 0.1 });
K.panel(`
  ${ETAPA("e1", 36, ICO("user", "var(--lav)", 2.2, 54), "Green Card", "situação imigratória nos Estados Unidos", false)}
  ${ETAPA("e2", 272, ICO("folder", "#17130a", 2.2, 54), "Saída fiscal", `<span class="pz">situação fiscal no Brasil</span>`, true)}`, t11 + 0.2, {
  box: { x: 90, y: 760, w: 900, h: 508 },
  steps: [
    { sel: ".e1", t: t11 + 0.25, anim: "slide" },
    { sel: ".e2", t: A("resolve", 2), anim: "slide" },
    { sel: ".pz", t: A("situação", 2), anim: "fade" },
  ],
  until: C[10] - 0.1,
});

// 12) "A Resultax Internacional cuida de todas as etapas da sua saída fiscal" — SPLIT: logo + as duas etapas ✓
const t12 = C[10];
toSplit(t12, "50% 20%");
logo(Math.max(A("resultax"), t12 + 0.1), { y: SPLIT_TOP + 10, h: 250, until: C[11] - 0.12 });
K.panel(`
  <div style="position:absolute;left:40px;right:40px;top:34px">
    <div class="kick" style="font:600 22px/1 var(--fM);letter-spacing:.2em;color:var(--lavT);text-transform:uppercase;margin-bottom:10px">Cuida de todas as etapas</div>
    <div class="c1" style="${ROW}"><span>Comunicação de Saída Definitiva</span>${OK}</div>
    <div class="c2" style="${ROW};border:0"><span>Declaração de Saída Definitiva</span>${OK}</div>
  </div>`, A("cuida de"), {
  box: { x: 90, y: 600, w: 900, h: 290 },
  steps: [
    { sel: ".kick", t: A("cuida de"), anim: "fade" },
    { sel: ".c1", t: A("todas as") },
    { sel: ".c2", t: A("etapas") },
  ],
  until: C[11] - 0.12,
});

// 13) CTA "Clique no link da Bio e saiba mais" — homem de terno no celular
const t13 = C[11];
toFull(t13);
logo(t13 + 0.12, { y: 330, h: 290, escurecer: true });
K.cta("Link na bio", A("clique") + 0.05, { y: 1300, w: 760, clickAt: A("link") - A("clique") });

// legenda (rastreio fixo, centralizada; só em tela cheia)
K.mouthCaps({ accent: ["Green", "Card", "Brasil", "residente", "fiscal", "saída", "definitiva", "comunicação", "declaração", "regular",
  "Estados", "Unidos", "renda", "declarada", "imigratória", "Resultax", "Bio", "link"] });

// ===================== TRILHA DE EFEITOS — desenhada à mão (padrão skill-internacional-fotos) =====================
const V = {"glitch-forte": 0.135, "sopro-sobe": 0.156, "sopro-desce": 0.148, "sopro-curto": 0.12, "carimbo": 0.493, "impacto": 0.402, "pop1": 0.178, "pop2": 0.176, "pop3": 0.17, "tick": 0.257, "check": 0.131, "ding": 0.111, "moeda": 0.109, "brilho": 0.14, "erro": 0.052, "alerta": 0.05, "tictac": 0.33, "glitch": 0.098, "click": 0.313};
const S = (nome, t) => K.sfx(nome, t, V[nome]);
document.querySelectorAll('#vsl audio[src^="assets/sfx/"]').forEach((a) => a.remove());
const ANTES = { sobe: 0.26, desce: 0.15, curto: 0.12 };
[["glitch-forte", C[1]], ["curto", C[2]], ["sobe", C[3]], ["desce", C[4]], ["curto", C[5]], ["sobe", t6], ["desce", C[6]], ["sobe", C[7]],
 ["desce", C[9]], ["sobe", t11], ["curto", C[10]], ["desce", C[11]]]
  .forEach(([k, t]) => (k.startsWith("glitch") ? S(k, t - 0.03) : S("sopro-" + k, t - ANTES[k])));
S("impacto", A("automaticamente") - 0.05);     // NÃO AUTOMATICAMENTE
S("pop1", A("green card", 2));                 // cartão
S("check", A("estados unidos"));               // nos Estados Unidos ✓
S("ding", A("saída fiscal"));                  // é preciso a SAÍDA FISCAL
S("tick", t6 + 0.32);                          // etapa 1
S("check", A("declaração"));                   // etapa 2
S("erro", A("sem ela"));                       // sem a saída fiscal
S("carimbo", A("residente fiscal", 3) - 0.05); // continua RESIDENTE FISCAL (flash)
S("moeda", A("você recebe"));                  // renda nos EUA
S("alerta", A("declarada"));                   // pode ter que declarar aqui
S("pop3", A("imigratória"));                   // situação imigratória
S("pop2", A("resolve", 2));                    // saída fiscal resolve
S("brilho", A("resultax") + 0.1);              // logo
S("check", A("todas as"));                     // etapas ✓
S("click", A("link") + 0.05);                  // clique no botão

// ===================== SEM PISCA =====================
// O kit entra cada linha/palavra com fromTo(immediateRender:false): antes da vez dela, a linha já aparecia pronta e
// piscava ao entrar. Aqui todo elemento cuja 1ª animação de opacidade parte de 0 já nasce escondido.
{
  const primeira = new Map();
  K.tl.getChildren(true, true, false).forEach((tw) => {
    const v = tw.vars || {}, de = v.startAt || {};
    if (v.opacity == null && de.opacity == null) return;
    tw.targets().forEach((el) => {
      if (!(el instanceof Element)) return;
      const p = primeira.get(el);
      if (!p || tw.startTime() < p.t) primeira.set(el, { t: tw.startTime(), some: de.opacity === 0 });
    });
  });
  let n = 0;
  primeira.forEach((p, el) => { if (p.some && p.t > 0) { el.style.opacity = "0"; n++; } });
  console.log("sem pisca:", n, "elementos escondidos até a entrada");
}
