// Reel Resultax Internacional · pele preta e dourada da logo (../pele-resolvida.json) · "Dupla cidadania não te livra da Receita" (55,9 s)
// skill-internacional-fotos: a câmera é a montagem de cenas (../assets/montagem.json). Gancho = vídeo enviado pela cliente
// (homem no sofá, sem o som original), em 2 tomadas: aberta com o LETREIRO no alto (0–4,8 s) e fechada depois do glitch
// (4,8–10,9 s, cronômetro "30 s" + carimbo "CUSTA CARO"). Depois, 11 cenas do Pixabay. Régua: exemplo/beats-reel65.js e 61.
const A = (p, n = 1, after = 0) => K.at(p, n, after);
const E = (p, n = 1, after = 0) => K.end(p, n, after);
const IMG = (f) => `assets/img/${f}`;
const SPLIT_TOP = 240;
const CHEST = 1250;
const toFull = (t) => { K.layout("full", t); K.hideMouth(t - 0.05, t + 0.5); };
const toSplit = (t) => { K.layout("split", t); K.hideMouth(t - 0.05, t + 0.5); };
const ROW = "display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid rgba(255,255,255,.12);font:700 40px/1.1 var(--fS)";
const ICO = (n, c = "var(--lav)", w = 2.2, s = 46) => K.icon(n).replace("<svg", `<svg style="width:${s}px;height:${s}px;stroke:${c};fill:none;stroke-width:${w};flex:none"`);
const OK = ICO("check", "var(--lav)", 2.6);
const NO = ICO("x", "#ff6a4a", 2.6);
const OURO = (x) => `<span style="color:var(--lav);text-shadow:0 0 28px rgba(var(--accRGB),.55)">${x}</span>`;
const veu = (t0, t1, bg) => {
  const v = K.mk("#ui", "k", "", { left: "0", top: "0", width: "1080px", height: "1920px", background: bg });
  v.setAttribute("data-safe", "ignore");
  K.tl.fromTo(v, { opacity: 0 }, { opacity: 1, duration: 0.25, immediateRender: false }, t0);
  K.out(v, t1);
  return v;
};
// passaporte desenhado (traço dourado), para o letreiro
const PASS = (rot, x, cor) => `<div style="position:absolute;left:${x}px;top:0;width:58px;height:78px;border-radius:7px;background:${cor};border:2px solid rgba(var(--accRGB),.95);box-shadow:0 6px 18px rgba(0,0,0,.55);transform:rotate(${rot}deg)">
  <svg viewBox="0 0 58 78" style="position:absolute;inset:0;width:58px;height:78px;fill:none;stroke:rgba(var(--accRGB),.95);stroke-width:2"><circle cx="29" cy="32" r="12"/><path d="M17 32h24M29 20c-5 6-5 18 0 24M29 20c5 6 5 18 0 24"/><path d="M18 56h22M22 63h14"/></svg></div>`;

// 1) GANCHO "Se você tem dupla cidadania e acha que isso te livra da Receita Federal" — vídeo da cliente, EM COR, com o
//    letreiro no alto (cabeça descida 150 px na montagem para caber); glitch forte na 1ª transição
const tG = A("presta") - 0.1;
const letreiro = (t0, t1) => {
  veu(t0, t1, "linear-gradient(180deg,rgba(6,5,3,.88) 0%,rgba(6,5,3,.70) 22%,rgba(6,5,3,.25) 31%,rgba(6,5,3,0) 38%)");
  const g = K.mk("#ui", "k", `
    <div class="tag" style="position:absolute;left:50%;top:0;transform:translateX(-50%);display:flex;align-items:center;gap:16px;white-space:nowrap">
      <div class="pp" style="position:relative;width:96px;height:80px">${PASS(-10, 0, "#1a1610")}${PASS(9, 36, "#2a2216")}</div>
      <div style="padding:12px 22px;border-radius:40px;border:2px solid rgba(var(--accRGB),.9);background:rgba(11,10,8,.75);font:800 26px/1 var(--fM);letter-spacing:.2em;color:var(--lav);text-transform:uppercase">Erro que custa caro</div>
    </div>
    <div class="l1" style="position:absolute;left:0;right:0;top:100px;text-align:center;font:900 76px/1 var(--fD);font-stretch:110%;letter-spacing:-.01em;color:var(--lav);text-shadow:0 0 34px rgba(var(--accRGB),.6),0 4px 22px rgba(0,0,0,.7)">DUPLA CIDADANIA</div>
    <div class="l2" style="position:absolute;left:0;right:0;top:196px;text-align:center;font:900 58px/1 var(--fD);font-stretch:110%;color:#f7f3ea;text-shadow:0 4px 24px rgba(0,0,0,.75)"><span class="nao" style="display:inline-block">NÃO</span> TE LIVRA DA</div>
    <div class="l3" style="position:absolute;left:0;right:0;top:264px;text-align:center;font:900 58px/1 var(--fD);font-stretch:110%;color:#f7f3ea;text-shadow:0 4px 24px rgba(0,0,0,.75)">RECEITA FEDERAL</div>
    <div class="ul" style="position:absolute;left:250px;width:580px;top:334px;height:8px;border-radius:4px;background:linear-gradient(90deg,var(--btnA),var(--btnB));box-shadow:0 0 22px rgba(var(--accRGB),.8);transform-origin:0 50%"></div>`,
    { left: "90px", width: "900px", top: "232px", height: "360px" });
  K.tl.set(g, { opacity: 1 }, t0);
  const q = (s) => g.querySelector(s);
  K.tl.fromTo(q(".tag"), { opacity: 0, y: -16 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }, t0 + 0.05);
  K.tl.fromTo(q(".pp"), { rotation: -14, scale: 0.7 }, { rotation: 0, scale: 1, duration: 0.45, ease: "back.out(2)", immediateRender: false }, t0 + 0.05);
  K.tl.fromTo(q(".l1"), { opacity: 0, scale: 1.1, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.38, ease: "power3.out", immediateRender: false }, t0 + 0.15);
  K.tl.fromTo(q(".l2"), { opacity: 0, y: 20, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.35, ease: "power3.out", immediateRender: false }, t0 + 0.4);
  K.tl.fromTo(q(".l3"), { opacity: 0, y: 20, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.35, ease: "power3.out", immediateRender: false }, t0 + 0.6);
  // na fala: "DUPLA CIDADANIA" pulsa; "NÃO" fica vermelho em "livra"; sublinhado dourado varre em "Receita Federal"
  K.tl.to(q(".l1"), { scale: 1.04, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, A("dupla"));
  K.tl.to(q(".nao"), { color: "#ff6a4a", scale: 1.12, duration: 0.2, ease: "back.out(2)" }, A("livra"));
  K.tl.fromTo(q(".ul"), { scaleX: 0 }, { scaleX: 1, duration: 0.45, ease: "power3.inOut", immediateRender: false }, A("receita"));
  K.tl.set(q(".ul"), { scaleX: 0 }, t0);
  K.tl.to(g, { opacity: 0, y: -30, filter: "blur(10px)", duration: 0.2, ease: "power2.in" }, t1 - 0.05);
};
letreiro(0, tG);
K.hideMouth(0, tG);
K.glitch(tG);

// 1b) "presta atenção nos próximos 30 segundos, porque esse é um dos erros que mais custam caro" — tomada fechada do
//     mesmo vídeo; cronômetro "30 s" que conta no alto (acima da cabeça) e carimbo no peito
K.pill("Presta atenção", A("presta") + 0.05, { y: CHEST + 40, icon: "eye", up: true, until: A("30") - 0.1 });
const tm = K.mk("#ui", "k", `
  <svg viewBox="0 0 200 200" style="position:absolute;inset:0;width:200px;height:200px;transform:rotate(-90deg)">
    <circle cx="100" cy="100" r="86" style="fill:rgba(11,10,8,.78);stroke:rgba(255,255,255,.18);stroke-width:10"/>
    <circle class="arc" cx="100" cy="100" r="86" style="fill:none;stroke:var(--lav);stroke-width:10;stroke-linecap:round;stroke-dasharray:540.4;stroke-dashoffset:0;filter:drop-shadow(0 0 10px rgba(201,168,92,.8))"/></svg>
  ${[30, 29, 28, 27].map((n, i) => `<div class="n${i}" style="position:absolute;left:0;right:0;top:46px;text-align:center;font:900 84px/1 var(--fS);color:#f7f3ea;opacity:0">${n}</div>`).join("")}
  <div style="position:absolute;left:0;right:0;top:132px;text-align:center;font:700 20px/1 var(--fM);letter-spacing:.24em;color:var(--lavT)">SEGUNDOS</div>`,
  { left: "110px", top: "300px", width: "200px", height: "200px" });
const t30 = A("30");
K.tl.fromTo(tm, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.8)", immediateRender: false }, t30 - 0.05);
[0, 1, 2, 3].forEach((i) => { K.tl.set(tm.querySelector(".n" + i), { opacity: 1 }, t30 + i); if (i) K.tl.set(tm.querySelector(".n" + (i - 1)), { opacity: 0 }, t30 + i); });
K.tl.to(tm.querySelector(".arc"), { strokeDashoffset: 540.4 * 4 / 30, duration: 4, ease: "none" }, t30);
K.out(tm, A("a receita não") - 0.15);
K.stamp("CUSTA CARO", A("custam caro"), { x: 330, y: 1300, rot: -6, until: A("a receita não") - 0.15 });

// 2) "A Receita não olha qual passaporte você usa no aeroporto" — corredor do aeroporto
const t2 = A("a receita não") - 0.12;
K.layout("full", t2); // já estava em tela cheia: sem esconder a legenda (o "A Receita" sumia)
K.punch(A("passaporte"), 1.12);
K.stack([
  { text: "não olha", t: A("não olha"), style: "blur" },
  { text: "o passaporte", t: A("passaporte"), style: "glow" },
], { top: 1150, size: 78, gap: 98, until: A("ela olha") - 0.12 });

// 3) "ela olha onde é a sua residência fiscal" — SPLIT: passaporte ✕ × residência fiscal ✓ (cidade vista de cima)
const t3 = A("ela olha") - 0.12;
toSplit(t3);
K.section({ kicker: "O que a Receita olha", title: "Residência fiscal", acc: [0, 1] }, t3 + 0.1, { y: SPLIT_TOP, until: A("e enquanto") - 0.15 });
K.panel(`
  <div style="position:absolute;left:40px;right:40px;top:34px">
    <div class="r1" style="${ROW}"><span style="color:var(--muted);text-decoration:line-through;text-decoration-color:#ff6a4a">Passaporte</span>${NO}</div>
    <div class="r2" style="${ROW};border:0"><span>Onde é a sua residência fiscal</span>${OK}</div>
  </div>`, A("ela olha"), {
  box: { x: 90, y: 470, w: 900, h: 270 },
  steps: [
    { sel: ".r1", t: A("ela olha") + 0.1 },
    { sel: ".r2", t: A("residência") },
  ],
  until: A("e enquanto") - 0.15,
});

// 4) "E enquanto você não formalizar a sua saída, para o Brasil você continua sendo residente" — Rio, praia
const t4 = A("e enquanto") - 0.1;
toFull(t4);
K.pill("Saída não formalizada", A("formalizar"), { y: CHEST + 40, kind: "strike", up: true, until: A("continua sendo") - 0.1 });
K.punch(A("continua sendo"), 1.14);
K.stack([
  { text: "continua", t: A("continua sendo"), style: "blur" },
  { text: "residente", t: A("residente"), style: "glow" },
], { top: 1150, size: 80, gap: 100, until: A("mesmo morando") - 0.12 });

// 5) "mesmo morando em outro país, e mesmo que você nunca mais tenha usado o passaporte brasileiro" — SPLIT, lago italiano
const t5 = A("mesmo morando") - 0.1;
toSplit(t5);
K.section({ kicker: "Mesmo assim", title: "Residente no Brasil", acc: [2] }, t5 + 0.1, { y: SPLIT_TOP, until: A("na prática") - 0.15 });
K.panel(`
  <div style="position:absolute;left:40px;right:40px;top:34px">
    <div class="r1" style="${ROW}"><span>Morando em outro país</span>${OK}</div>
    <div class="r2" style="${ROW};border:0"><span>Sem usar o passaporte brasileiro</span>${OK}</div>
  </div>`, A("mesmo morando"), {
  box: { x: 90, y: 470, w: 900, h: 270 },
  steps: [
    { sel: ".r1", t: A("morando") },
    { sel: ".r2", t: A("nunca mais") },
  ],
  until: A("na prática") - 0.15,
});
K.stamp("CONTINUA RESIDENTE", A("passaporte brasileiro"), { x: 210, y: 790, rot: -5, until: A("na prática") - 0.15 });

// 6) "Na prática, isso significa que tudo o que você ganha lá fora" — notas de dinheiro
const t6 = A("na prática") - 0.1;
toFull(t6);
K.pill("Na prática", A("na prática") + 0.05, { y: CHEST + 40, icon: "bolt", up: true, until: A("tudo o que") - 0.1 });
K.punch(A("tudo o que"), 1.12);
K.stack([
  { text: "tudo que", t: A("tudo o que"), style: "blur" },
  { text: "ganha lá fora", t: A("ganha"), style: "glow" },
], { top: 1150, size: 76, gap: 96, until: A("pode continuar") - 0.12 });

// 7) "pode continuar entrando na conta do Leão" — o leão (símbolo da Receita)
K.punch(A("na conta"), 1.1);
K.flash(A("leão") - 0.05, { peak: 0.4 });
K.stack([
  { text: "na conta", t: A("na conta"), style: "blur" },
  { text: "do Leão", t: A("leão"), style: "glow" },
], { top: 1150, size: 86, gap: 104, until: A("salário") - 0.12 });

// 8) "Salário, aluguel, investimento" — TELA CHEIA de motion graphics: os três que entram na conta do Leão
const telaGrafica = (t0, t1) => {
  veu(t0, t1, "radial-gradient(120% 70% at 50% 30%,rgba(201,168,92,.20) 0%,rgba(11,10,8,0) 55%),linear-gradient(180deg,#14110b 0%,#0b0a08 60%,#070605 100%)");
  K.hideMouth(t0 - 0.05, t1);
};
const t8 = A("salário") - 0.13;
toFull(t8);
telaGrafica(t8, A("e o pior") - 0.12);
K.section({ kicker: "Tudo o que você ganha lá fora", title: "Pode entrar na conta", acc: [3] }, t8 + 0.12, { y: 540, size: 84, until: A("e o pior") - 0.15 });
const CASA = `<svg viewBox="0 0 24 24" style="width:92px;height:92px;stroke:var(--lav);fill:none;stroke-width:1.8"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg>`;
const BIG = (n) => ICO(n, "var(--lav)", 1.8, 92);
const CARD3 = "position:absolute;top:20px;width:276px;height:330px;border-radius:26px;background:rgba(255,255,255,.04);border:1px solid rgba(var(--accRGB),.4);box-shadow:0 0 40px rgba(var(--accRGB),.12);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;font:800 40px/1 var(--fS)";
K.panel(`
  <div class="k1" style="${CARD3};left:12px">${BIG("money")}<span>Salário</span></div>
  <div class="k2" style="${CARD3};left:312px">${CASA}<span>Aluguel</span></div>
  <div class="k3" style="${CARD3};left:612px">${BIG("arrowUp")}<span>Investimento</span></div>`, A("salário") - 0.1, {
  box: { x: 90, y: 820, w: 900, h: 380 },
  steps: [
    { sel: ".k1", t: A("salário"), sfx: false },
    { sel: ".k2", t: A("aluguel"), sfx: false },
    { sel: ".k3", t: A("investimento"), sfx: false },
  ],
  until: A("e o pior") - 0.15,
});

// 9) "E o pior, muita gente pode descobrir isso só quando o CPF apresenta pendências na hora de vender um imóvel,
//     receber uma herança ou abrir uma conta" — SPLIT contínuo sobre duas cenas (homem cansado → contrato): 3 cards
const t9 = A("e o pior") - 0.1;
toSplit(t9);
K.flash(A("pior") - 0.05, { peak: 0.45 });
K.section({ kicker: "E o pior", title: "Pendência no CPF", acc: [2] }, A("pior"), { y: SPLIT_TOP, until: A("a outra cidadania") - 0.15 });
K.panel(`
  <div class="r1" style="position:absolute;left:0;right:0;top:34px;text-align:center;font:700 34px/1.2 var(--fS);color:var(--muted)">Muita gente só descobre quando o</div>
  <div class="r2" style="position:absolute;left:0;right:0;top:100px;display:flex;align-items:center;justify-content:center;gap:30px">
    <div style="display:flex;align-items:center;gap:18px;padding:18px 34px;border-radius:22px;border:2px solid rgba(var(--accRGB),.8);background:rgba(255,255,255,.04)">${ICO("user", "var(--lav)", 2, 64)}<span style="font:900 96px/1 var(--fS);letter-spacing:.04em">CPF</span></div>
  </div>
  <div class="r3" style="position:absolute;left:0;right:0;top:250px;text-align:center"><span style="display:inline-flex;align-items:center;gap:12px;padding:14px 30px;border-radius:40px;background:#ff6a4a;color:#140a06;font:900 34px/1 var(--fS);letter-spacing:.08em;box-shadow:0 0 34px rgba(255,106,74,.55)">${ICO("bolt", "#140a06", 2.6, 34)}PENDÊNCIAS</span></div>`, A("muita gente") - 0.1, {
  box: { x: 90, y: 450, w: 900, h: 350 },
  steps: [
    { sel: ".r1", t: A("muita gente"), anim: "fade", sfx: false },
    { sel: ".r2", t: A("cpf"), sfx: false },
    { sel: ".r3", t: A("pendências"), anim: "slide", sfx: false },
  ],
  until: A("vender") - 0.12,
});
K.grid([
  { img: IMG("px-4521073-imovel.jpg"), label: "Vender imóvel", icon: "folder", t: A("vender") },
  { img: IMG("px-2261495-heranca.jpg"), label: "Herança", icon: "user", t: A("herança") },
  { img: IMG("px-256319-conta.jpg"), label: "Abrir conta", icon: "money", t: A("abrir") },
], { top: 440, cols: 3, w: 290, h: 380, gx: 15, gy: 0, until: A("a outra cidadania") - 0.15 });

// 10) "A outra cidadania te dá direitos no outro país" — Lisboa ao entardecer
const t10 = A("a outra cidadania") - 0.1;
toFull(t10);
K.pill("A outra cidadania", A("a outra cidadania") + 0.05, { y: CHEST + 40, icon: "user", up: true, until: A("direitos") - 0.1 });
K.punch(A("direitos"), 1.12);
K.stack([
  { text: "direitos", t: A("direitos"), style: "blur" },
  { text: "no outro país", t: A("no outro país"), style: "glow" },
], { top: 1150, size: 78, gap: 98, until: A("quem resolve") - 0.12 });

// 11) "Quem resolve a sua situação com o Brasil é a saída fiscal" — SPLIT, aperto de mão: SAÍDA FISCAL gigante
const t11 = A("quem resolve") - 0.1;
toSplit(t11);
K.section({ kicker: "Quem resolve", title: "Sua situação com o Brasil", acc: [4] }, t11 + 0.1, { y: SPLIT_TOP, until: A("se você se viu") - 0.15 });
K.panel(`
  <div class="r0" style="position:absolute;left:0;right:0;top:30px;text-align:center;font:700 34px/1 var(--fS);color:var(--muted)"><span style="text-decoration:line-through;text-decoration-color:#ff6a4a">Não é a outra cidadania</span></div>
  <div class="big" style="position:absolute;left:0;right:0;top:100px;text-align:center;font:900 112px/1 var(--fD);font-stretch:110%;color:var(--lav);text-shadow:0 0 46px rgba(var(--accRGB),.8)">SAÍDA<br>FISCAL</div>
  <div class="r2" style="position:absolute;left:140px;right:140px;top:360px;display:flex;align-items:center;justify-content:center;gap:16px;padding:20px 26px;border-radius:44px;background:linear-gradient(90deg,var(--btnA),var(--btnB));box-shadow:var(--glow);font:800 34px/1 var(--fS);color:var(--onAcc,#fff)">${ICO("check", "var(--onAcc,#fff)", 2.8, 40)}<span>Resolve no Brasil</span></div>`, A("situação") - 0.15, {
  box: { x: 90, y: 440, w: 900, h: 480 },
  steps: [
    { sel: ".r0", t: A("situação"), anim: "fade", sfx: false },
    { sel: ".big", t: A("saída fiscal"), anim: "fade", sfx: false },
    { sel: ".r2", t: A("saída fiscal") + 0.45, anim: "slide", sfx: false },
  ],
  until: A("se você se viu") - 0.15,
});

// 12) CTA "Se você se viu nesse vídeo, o link da Bio leva direto para a nossa equipe analisar o seu caso" — logo + botão
const t12 = A("se você se viu") - 0.1;
K.layout("full", t12 - 0.22, 0.3); K.hideMouth(t12 - 0.27, t12 + 0.05); // abre um pouco antes: o "Se você se" sumia na animação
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
logo(t12 + 0.15, { y: 300, h: 290, escurecer: true });
K.pill("Nossa equipe analisa o seu caso", A("nossa equipe"), { y: 640, icon: "user", sm: true, up: true });
K.cta("Link na bio", A("se você se viu") + 0.3, { y: 1300, w: 760, clickAt: A("link") - A("se você se viu") - 0.3 + 0.05 });

// legenda some enquanto o lettering em maiúsculas está na tela (pedido da cliente: "não precisa da legenda junto");
// antes dele a legenda aparece normalmente (ex.: "A Receita" logo depois do gancho)
[["não olha", "ela olha"], ["continua sendo", "mesmo morando"], ["tudo o que", "pode continuar"], ["na conta", "salário"], ["direitos", "quem resolve"]]
  .forEach(([a, b]) => K.hideMouth(A(a) - 0.05, A(b)));

// legenda (rastreio fixo, centralizada; só em tela cheia)
K.mouthCaps({ accent: ["dupla", "cidadania", "Receita", "Federal", "atenção", "30", "segundos", "caro", "passaporte", "residência", "fiscal",
  "formalizar", "saída", "residente", "país", "brasileiro", "prática", "fora", "Leão", "pior", "CPF", "pendências", "direitos", "Brasil", "Bio", "link", "equipe"] });

// ===================== TRILHA DE EFEITOS — desenhada à mão (padrão skill-internacional-fotos) =====================
const V = {"glitch-forte": 0.135, "sopro-sobe": 0.156, "sopro-desce": 0.148, "sopro-curto": 0.12, "carimbo": 0.493, "impacto": 0.402, "pop1": 0.178, "pop2": 0.176, "pop3": 0.17, "tick": 0.257, "check": 0.131, "ding": 0.111, "moeda": 0.109, "brilho": 0.14, "erro": 0.052, "alerta": 0.05, "tictac": 0.33, "glitch": 0.098, "click": 0.313};
const S = (nome, t) => K.sfx(nome, t, V[nome]);
document.querySelectorAll('#vsl audio[src^="assets/sfx/"]').forEach((a) => a.remove());
// trocas de cena = sopros; o pico do sopro cai no corte (FULL→SPLIT sobe, SPLIT→FULL desce, corte simples curto)
const ANTES = { sobe: 0.26, desce: 0.15, curto: 0.12 };
[["glitch-forte", 4.78], ["curto", 10.86], ["sobe", 14.22], ["desce", 17.06], ["sobe", 22.40], ["desce", 27.10], ["curto", 30.83],
 ["sobe", 33.55], ["sobe", 36.02], ["curto", 40.45], ["desce", 44.52], ["sobe", 47.56], ["desce", 51.22]]
  .forEach(([k, t]) => (k.startsWith("glitch") ? S(k, t - 0.03) : S("sopro-" + k, t - ANTES[k])));
S("impacto", 0.15);                            // letreiro bate na tela
S("erro", A("livra"));                         // NÃO te livra
S("ding", A("receita") + 0.1);                 // sublinhado dourado em RECEITA FEDERAL
S("pop1", A("presta") + 0.05);                 // presta atenção
S("tictac", A("30"));                          // cronômetro 30 s
S("carimbo", A("custam caro") + 0.12);         // CUSTA CARO
S("erro", A("ela olha") + 0.1);                // passaporte ✕
S("check", A("residência"));                   // residência fiscal ✓
S("alerta", A("formalizar"));                  // saída não formalizada
S("ding", A("residente"));                     // continua residente
S("check", A("morando"));                      // morando em outro país ✓
S("carimbo", A("passaporte brasileiro") + 0.12); // CONTINUA RESIDENTE
S("moeda", A("ganha"));                        // ganha lá fora
S("impacto", A("leão") - 0.05);                // na conta do Leão (flash)
S("pop1", A("salário"));                       // três cards em degrau
S("pop2", A("aluguel"));
S("pop3", A("investimento"));
S("impacto", A("pior") - 0.05);                // E o pior (flash)
S("alerta", A("cpf"));                         // pendência no CPF
S("pop1", A("vender"));                        // cards em degrau
S("pop2", A("herança"));
S("pop3", A("abrir"));
S("erro", A("situação"));                     // não é a outra cidadania
S("check", A("saída fiscal") + 0.45);          // resolve no Brasil ✓
S("brilho", t12 + 0.4);                        // logo
S("click", A("link") + 0.05);                  // clique no botão
