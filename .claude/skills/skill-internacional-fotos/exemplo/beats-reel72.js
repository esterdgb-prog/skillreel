// Reel 72 · Resultax Internacional · pele preta e dourada da logo (../pele-resolvida.json) · "Saiu do Brasil em 2026?" (63,1 s)
// Sem apresentador (skill-internacional-fotos): a câmera é a montagem de 16 cenas do Pixabay (../assets/montagem.json),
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
const C = [0, 2.30, 5.97, 12.10, 14.85, 17.15, 23.85, 28.78, 32.82, 37.60, 41.65, 43.50, 52.42, 53.95, 56.60, 60.90];

// 1–2) GANCHO "Saiu do Brasil em 2026? Então você tem até o fim de fevereiro de 2027" — aeroporto ao pôr do sol → asa do avião
const tG = C[1];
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
tituloGancho(["Saiu do Brasil em 2026?", "Não perca o prazo", `da ${OURO("saída fiscal")}`], 0, C[2] - 0.2);
K.glitch(tG);
K.punch(tG + 0.05, 1.1);
K.stack([
  { text: "até o fim de", t: A("até"), style: "blur" },
  { text: "fevereiro de 2027", t: A("fevereiro"), style: "glow" },
], { top: 1150, size: 74, gap: 96, until: C[2] - 0.2 });
K.hideMouth(A("até") - 0.05, C[2]);

// 3) "para fazer a comunicação de saída definitiva. Ela é a primeira etapa da saída fiscal" — SPLIT: calendário + 1ª etapa
const t3 = C[2];
toSplit(t3, "50% 3%");
K.section({ kicker: "O que fazer agora", title: "Comunicação de Saída Definitiva", acc: [2, 3] }, t3 + 0.15, { y: SPLIT_TOP, size: 50, until: C[3] - 0.15 });
K.panel(`
  <div class="cal" style="position:absolute;left:40px;top:36px;width:230px;height:230px;border-radius:26px;overflow:hidden;background:#f7f3ea;box-shadow:0 14px 40px rgba(0,0,0,.5)">
    <div style="height:72px;display:flex;align-items:center;justify-content:center;background:linear-gradient(90deg,var(--btnA),var(--btnB));color:var(--onAcc,#17130a);font:800 30px/1 var(--fM);letter-spacing:.16em">2027</div>
    <div style="text-align:center;font:900 88px/1 var(--fS);color:#17130a;margin-top:34px;letter-spacing:-.02em">FEV</div></div>
  <div class="tx" style="position:absolute;left:310px;right:30px;top:62px">
    <div style="font:600 24px/1 var(--fM);letter-spacing:.18em;color:var(--lavT);text-transform:uppercase">Prazo</div>
    <div style="font:800 50px/1.12 var(--fS);margin-top:18px">até o fim<br>de fevereiro</div></div>
  <div class="et" style="position:absolute;left:40px;right:40px;top:300px;display:flex;align-items:center;gap:20px;padding:24px 26px;border-radius:20px;background:linear-gradient(90deg,var(--btnA),var(--btnB));box-shadow:var(--glow);font:800 38px/1.1 var(--fS);color:var(--onAcc,#17130a)">
    <span style="font:900 54px/1 var(--fS)">1ª</span><span>etapa da saída fiscal</span></div>
  <div class="src" style="position:absolute;left:40px;right:40px;top:424px;${SRC}">FONTE: GOV.BR · COMUNICAR SAÍDA DEFINITIVA DO PAÍS</div>`, A("comunicação") - 0.1, {
  box: { x: 90, y: 400, w: 900, h: 476 },
  steps: [
    { sel: ".cal", t: A("comunicação") },
    { sel: ".tx", t: A("saída definitiva"), anim: "slide" },
    { sel: ".src", t: A("saída definitiva") + 0.5, anim: "fade" },
    { sel: ".et", t: A("primeira etapa"), anim: "slide" },
  ],
  until: C[3] - 0.15,
});

// 4) "o aviso oficial à Receita Federal" — litoral do Brasil visto de drone
const t4 = C[3];
toFull(t4);
K.stack([
  { text: "aviso oficial", t: A("aviso oficial"), style: "blur" },
  { text: "à Receita Federal", t: A("receita federal"), style: "glow" },
], { top: 1150, size: 72, gap: 94, until: C[4] - 0.08 });
K.hideMouth(t4, C[4]);

// 5) "de que você deixou o país" — asa do avião sobre a baía
K.punch(C[4], 1.08);
K.pill("Saída definitiva do país", A("você deixou"), { y: CHEST + 40, icon: "send", up: true, until: C[5] - 0.1 });

// 6) "Quem faz a comunicação dentro do prazo" — homem caminhando → TELA CHEIA: não residente desde a data da saída
K.punch(C[5], 1.0);
K.pill("Comunicação dentro do prazo", A("comunicação", 2), { y: CHEST + 40, icon: "check", up: true, until: A("pode ser") - 0.05 });
const telaGrafica = (t0, t1) => {
  const bg = K.mk("#ui", "k", "", { left: "0", top: "0", width: "1080px", height: "1920px",
    background: "radial-gradient(120% 70% at 50% 30%,rgba(201,168,92,.20) 0%,rgba(11,10,8,0) 55%),linear-gradient(180deg,#14110b 0%,#0b0a08 60%,#070605 100%)" });
  bg.setAttribute("data-safe", "ignore");
  K.tl.fromTo(bg, { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, t0);
  K.out(bg, t1);
  K.hideMouth(t0 - 0.05, t1 + 0.1);
};
const t6 = A("pode ser") - 0.05;
telaGrafica(t6, C[6] - 0.05);
K.section({ kicker: "Quem comunica no prazo", title: "Pode ser considerado não residente", acc: [3, 4] }, t6 + 0.1, { y: 480, size: 76, until: C[6] - 0.12 });
const NO_ = (x, lbl, sub, on) => `<div style="position:absolute;left:${x}px;top:150px;width:0">
  <div style="position:absolute;left:-30px;top:0;width:60px;height:60px;border-radius:50%;background:${on ? "linear-gradient(135deg,var(--btnA),var(--btnB))" : "#0b0a08"};border:4px solid ${on ? "#e6d29a" : "rgba(255,255,255,.45)"};box-sizing:border-box;${on ? "box-shadow:0 0 30px rgba(var(--accRGB),.7)" : ""}"></div>
  <div style="position:absolute;left:-190px;width:380px;top:86px;text-align:center;font:800 38px/1.1 var(--fS)">${lbl}</div>
  <div style="position:absolute;left:-190px;width:380px;top:138px;text-align:center;font:600 22px/1.2 var(--fM);letter-spacing:.12em;color:var(--lavT);text-transform:uppercase">${sub}</div></div>`;
const tl6 = K.panel(`
  <div style="position:absolute;left:210px;width:480px;top:177px;height:6px;border-radius:3px;background:rgba(255,255,255,.18)"></div>
  <div class="ln" style="position:absolute;left:210px;width:480px;top:177px;height:6px;border-radius:3px;background:linear-gradient(90deg,var(--btnA),var(--btnB));transform-origin:0 50%"></div>
  <div class="n1">${NO_(210, "Data da saída", "do Brasil", true)}</div>
  <div class="n2">${NO_(690, "Não residente", "desde essa data", false)}</div>
  <div class="av" style="position:absolute;left:210px;top:44px;width:0"><div style="position:absolute;left:-40px;width:80px;height:80px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:rgba(var(--accRGB),.16);border:2px solid rgba(var(--accRGB),.6)">${ICO("send", "var(--lav)", 2.2, 40)}</div></div>`,
  A("considerado") - 0.25, {
  box: { x: 90, y: 790, w: 900, h: 380 },
  steps: [
    { sel: ".n2", t: A("não residente") },
    { sel: ".n1", t: A("considerado") },
    { sel: ".av", t: A("desde a data") + 0.1, anim: "fade" },
  ],
  until: C[6] - 0.12,
});
K.tl.fromTo(tl6.querySelector(".ln"), { scaleX: 0 }, { scaleX: 1, duration: 0.8, ease: "power2.inOut" }, A("em que saiu"));
K.tl.to(tl6.querySelector(".av"), { left: 690, duration: 0.8, ease: "power2.inOut" }, A("em que saiu"));

K.tl.to(tl6.querySelector(".n2 > div > div"), { backgroundColor: "#c9a85c", borderColor: "#e6d29a", boxShadow: "0 0 34px rgba(201,168,92,.85)", duration: 0.25 }, A("em que saiu") + 0.75);
K.panel(`<div class="ok" style="position:absolute;inset:0;display:flex;align-items:center;gap:22px;padding:0 34px;font:800 38px/1.1 var(--fS)">${ICO("check", "var(--lav)", 2.8, 54)}<span>Vale desde o dia em que você saiu</span></div>`,
  A("desde a data") - 0.05, { box: { x: 90, y: 1200, w: 900, h: 130 }, steps: [{ sel: ".ok", t: A("desde a data") + 0.05, anim: "slide" }], until: C[6] - 0.12 });

// 7) "Assim, a renda que você recebe no exterior deixa de ser tributada no Brasil" — Torre Eiffel e o Sena ao sol
const t7 = C[6];
K.punch(t7, 1.0);
K.hideMouth(t7 - 0.1, t7 + 0.2);
K.pill("Renda recebida no exterior", A("renda que"), { y: CHEST + 40, icon: "money", up: true, until: A("deixa de") - 0.05 });
K.punch(A("deixa de"), 1.1);
K.stack([
  { text: "deixa de ser", t: A("deixa de"), style: "blur" },
  { text: "tributada", t: A("tributada"), style: "glow" },
  { text: "no Brasil", t: A("no brasil"), style: "blur" },
], { top: 1130, size: 72, gap: 92, until: C[7] - 0.05 });
K.hideMouth(A("deixa de") - 0.05, C[7]);

// 8) "Ou seja, a sua renda fica fora da tributação brasileira" — SPLIT: renda lá fora ✕ tributação aqui + carimbo
const t8 = C[7];
toSplit(t8);
K.section({ kicker: "Ou seja", title: "Sua renda fica fora", acc: [3] }, t8 + 0.12, { y: SPLIT_TOP, size: 62, until: C[8] - 0.15 });
const CARD = "position:absolute;top:36px;width:370px;height:262px;border-radius:24px;padding:36px 22px;box-sizing:border-box;background:rgba(255,255,255,.04);border:1px solid rgba(var(--accRGB),.35);text-align:center";
const CK = "font:600 22px/1 var(--fM);letter-spacing:.18em;color:var(--lavT);text-transform:uppercase;margin:22px 0 14px";
const CT = "font:800 42px/1.12 var(--fS)";
K.panel(`
  <div class="cA" style="${CARD};left:36px">${ICO("money", "var(--lav)", 2, 60)}<div style="${CK}">No exterior</div><div style="${CT}">Sua renda</div></div>
  <div class="cB" style="${CARD};right:36px">${ICO("folder", "#a89e88", 2, 60)}<div style="${CK}">No Brasil</div><div style="${CT};position:relative;display:inline-block;color:#cfc7b5">Tributação<span class="rk" style="position:absolute;left:-8px;right:-8px;top:24px;height:7px;border-radius:4px;background:#ff6a4a"></span></div></div>`,
  A("a sua renda") - 0.12, {
  box: { x: 90, y: 400, w: 900, h: 334 },
  steps: [
    { sel: ".cA", t: A("a sua renda") },
    { sel: ".cB", t: A("fica fora") },
    { sel: ".rk", t: A("tributação") - 0.1, anim: "strike" },
  ],
  until: C[8] - 0.15,
});
K.stamp("FORA DA TRIBUTAÇÃO", A("brasileira") - 0.1, { x: 210, y: 765, rot: -5, until: C[8] - 0.15 });

// 9) "Quem não faz continuará sendo considerado residente fiscal no Brasil" — casal preocupado com as contas
const t9 = C[8];
toFull(t9);
K.pill("Comunicação no prazo", A("não faz"), { y: CHEST + 40, kind: "strike", up: true, until: A("continuará") - 0.05 });
K.punch(A("continuará"), 1.08);
K.flash(A("residente fiscal") - 0.06, { peak: 0.4 });
K.stack([
  { text: "continua", t: A("continuará"), style: "blur" },
  { text: "residente fiscal", t: A("residente fiscal"), style: "glow" },
  { text: "no Brasil", t: A("no brasil", 2), style: "blur" },
], { top: 1130, size: 72, gap: 92, until: C[9] - 0.08 });
K.hideMouth(A("continuará") - 0.05, C[9]);

// 10–11) "Com isso, a renda recebida lá fora precisa ser declarada no Brasil, além do país onde você mora" — SPLIT, 2 cards
const t10 = C[9];
toSplit(t10, "50% 34%");
K.section({ kicker: "Renda recebida lá fora", title: "Precisa ser declarada", acc: [2] }, A("renda recebida") - 0.1, { y: SPLIT_TOP, size: 62, until: C[11] - 0.12 });
const cards = K.grid([
  { img: IMG("px-942048-brasil.jpg"), label: "No Brasil", icon: "caption", t: A("precisa ser") },
  { img: IMG("px-2393098-exterior.jpg"), label: "No país onde mora", icon: "caption", t: A("além") + 0.05 },
], { top: 410, cols: 2, w: 435, h: 370, gx: 30, gy: 22, until: C[11] - 0.12 });
cards[0].querySelector("img").style.objectPosition = "50% 0%";
K.pill("A mesma renda, nos dois países", A("onde você"), { y: 806, icon: "plus", up: true, until: C[11] - 0.12 });

// 12) "Depois da comunicação, vem a segunda etapa" — Porto → TELA CHEIA: as duas etapas e os prazos
const t12 = C[11];
toFull(t12);
K.pill("Depois da comunicação", A("depois da") + 0.15, { y: CHEST + 40, icon: "check", up: true, until: A("vem a") - 0.05 });
K.punch(A("vem a"), 1.1);
K.stack([
  { text: "segunda", t: A("segunda"), style: "blur" },
  { text: "etapa", t: A("etapa", 2), style: "glow" },
], { top: 1150, until: A("a declaração") - 0.02 });
K.hideMouth(A("vem a") - 0.05, A("a declaração") + 0.1);
const t12b = A("a declaração") - 0.02;
telaGrafica(t12b, C[12] - 0.02);
K.section({ kicker: "Segunda etapa", title: "Declaração de Saída Definitiva", acc: [2, 3] }, t12b + 0.1, { y: 490, size: 80, until: C[12] - 0.1 });
const ETAPA = (cls, top, n, t1, t2, on) => `<div class="${cls}" style="position:absolute;left:36px;right:36px;top:${top}px;height:190px;border-radius:24px;box-sizing:border-box;padding:0 30px;display:flex;align-items:center;gap:28px;${on
  ? "background:linear-gradient(90deg,var(--btnA),var(--btnB));box-shadow:var(--glow);color:var(--onAcc,#17130a)" : "background:rgba(255,255,255,.05);border:1px solid rgba(var(--accRGB),.35)"}">
  <div style="flex:none;width:96px;height:96px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:900 50px/1 var(--fS);border:4px solid ${on ? "var(--onAcc,#17130a)" : "var(--lav)"};${on ? "" : "color:var(--lav)"}">${n}</div>
  <div><div style="font:800 46px/1.1 var(--fS)">${t1}</div><div style="font:600 31px/1.25 var(--fS);margin-top:10px;${on ? "opacity:.88" : "color:var(--lavT)"}">${t2}</div></div></div>`;
K.panel(`
  <div style="position:absolute;left:110px;top:226px;width:6px;height:44px;border-radius:3px;background:var(--lav)"></div>
  ${ETAPA("e1", 36, "1", "Comunicação", "até o fim de fevereiro de 2027", false)}
  ${ETAPA("e2", 270, "2", "Declaração", `<span class="pz">no prazo do Imposto de Renda 2027</span>`, true)}
  <div class="src" style="position:absolute;left:40px;right:40px;top:486px;${SRC}">FONTE: RECEITA FEDERAL · GOV.BR · CONFIRME AS DATAS DO ANO</div>`, t12b + 0.35, {
  box: { x: 90, y: 800, w: 900, h: 534 },
  steps: [
    { sel: ".e1", t: t12b + 0.5, anim: "slide" },
    { sel: ".e2", t: A("saída definitiva", 2), anim: "slide" },
    { sel: ".pz", t: A("no prazo"), anim: "fade" },
    { sel: ".src", t: A("imposto de renda"), anim: "fade" },
  ],
  until: C[12] - 0.1,
});

// 13) "Fevereiro está próximo." — ampulheta na praia
K.punch(C[12], 1.0);
K.pill("Fevereiro está próximo", A("fevereiro", 2) + 0.1, { y: CHEST + 40, icon: "clock", up: true, until: C[13] - 0.05 });

// 14) "Organize a sua saída fiscal agora." — homem de terno decidido
K.punch(C[13], 1.06);
K.flash(A("agora") - 0.05, { peak: 0.45 });
K.stack([
  { text: "organize", t: Math.max(A("organize"), C[13] + 0.05), style: "blur" },
  { text: "sua saída fiscal", t: A("sua saída fiscal"), style: "blur" },
  { text: "agora", t: A("agora"), style: "glow" },
], { top: 1110, size: 78, gap: 98, until: C[14] - 0.08 });
K.hideMouth(C[13] - 0.02, C[14]);

// 15) "A Resultax Internacional cuida de todas as etapas para você" — SPLIT: logo + as duas etapas ✓
const t15 = C[14];
toSplit(t15, "50% 10%");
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
logo(A("resultax"), { y: SPLIT_TOP + 10, h: 250, until: C[15] - 0.12 });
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
  until: C[15] - 0.12,
});

// 16) CTA "Clique no link da Bio e saiba mais" — homem no celular
const t16 = C[15];
toFull(t16);
logo(t16 + 0.15, { y: 330, h: 290, escurecer: true });
K.cta("Link na bio", A("clique"), { y: 1300, w: 760, clickAt: A("link") - A("clique") + 0.05 });

// legenda (rastreio fixo, centralizada; só em tela cheia)
K.mouthCaps({ accent: ["Brasil", "2026", "fevereiro", "2027", "comunicação", "saída", "definitiva", "fiscal", "Receita", "Federal", "deixou", "país",
  "prazo", "renda", "exterior", "tributada", "residente", "declarada", "declaração", "Imposto", "próximo", "agora", "Resultax", "Bio", "link"] });

// ===================== TRILHA DE EFEITOS — desenhada à mão (padrão skill-internacional-fotos) =====================
const V = {"glitch-forte": 0.135, "sopro-sobe": 0.156, "sopro-desce": 0.148, "sopro-curto": 0.12, "carimbo": 0.493, "impacto": 0.402, "pop1": 0.178, "pop2": 0.176, "pop3": 0.17, "tick": 0.257, "check": 0.131, "ding": 0.111, "moeda": 0.109, "brilho": 0.14, "erro": 0.052, "alerta": 0.05, "tictac": 0.33, "glitch": 0.098, "click": 0.313};
const S = (nome, t) => K.sfx(nome, t, V[nome]);
document.querySelectorAll('#vsl audio[src^="assets/sfx/"]').forEach((a) => a.remove());
const ANTES = { sobe: 0.26, desce: 0.15, curto: 0.12 };
[["glitch-forte", C[1]], ["sobe", C[2]], ["desce", C[3]], ["curto", C[4]], ["curto", C[5]], ["sobe", t6], ["desce", C[6]], ["sobe", C[7]],
 ["desce", C[8]], ["sobe", C[9]], ["curto", C[10]], ["desce", C[11]], ["sobe", t12b], ["desce", C[12]], ["curto", C[13]], ["sobe", C[14]], ["desce", C[15]]]
  .forEach(([k, t]) => (k.startsWith("glitch") ? S(k, t - 0.03) : S("sopro-" + k, t - ANTES[k])));
S("ding", A("fevereiro"));                     // até o fim de FEVEREIRO DE 2027
S("check", A("primeira etapa"));               // 1ª etapa
S("check", A("comunicação", 2));               // comunicação no prazo ✓
S("tick", A("em que saiu"));                   // avião anda na linha do tempo
S("moeda", A("renda que") + 0.1);              // renda no exterior
S("carimbo", A("brasileira"));                 // FORA DA TRIBUTAÇÃO
S("erro", A("não faz"));                       // não fez a comunicação
S("impacto", A("residente fiscal") - 0.05);    // continua RESIDENTE FISCAL (flash)
S("pop1", A("precisa ser"));               // card Brasil
S("pop3", A("onde você"));                     // card país onde mora
S("pop2", A("segunda"));                       // segunda etapa
S("check", A("saída definitiva", 2));          // etapa 2
S("ding", A("imposto de renda"));              // prazo do IR
S("tictac", A("está próximo"));                // fevereiro está próximo
S("impacto", A("agora") - 0.05);               // AGORA (flash)
S("brilho", A("resultax") + 0.1);              // logo
S("check", A("todas as"));                     // comunicação ✓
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
