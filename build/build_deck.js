// Builds "Part II — How Does a Machine Talk?" in the visual style of the Part I deck.
// node build_deck.js   →   ../slides/Part II — How Does a Machine Talk.pptx
const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const SK = "/home/hacen/.claude/skills/synced/34ce9b41-3f14-4677-99bd-226bf8f94e34_7be255a6-6e4b-48e1-816e-2ec63bd163c1/pptx";
const { applyTheme } = require(SK + "/scripts/apply_theme.js");

const OUT_DIR = path.join(__dirname, "out");
const OUT = path.join(OUT_DIR, "part2_full.pptx");
const MEDIA = path.join(__dirname, "assets");  // logos + network artwork from the Part I deck

const THEME = {
  name: "UMC Bot Learn and Talk",
  headFontFace: "Space Grotesk",
  bodyFontFace: "Inter",
  colors: {
    dk1: "0B0A3C", lt1: "FFFFFF", dk2: "17165F", lt2: "F4F4FA",
    accent1: "5CD3FF", accent2: "FFC857", accent3: "4338CA",
    accent4: "B9B8E6", accent5: "2D2C85", accent6: "C2570C",
    hlink: "5CD3FF", folHlink: "B9B8E6",
  },
};
const HEX = THEME.colors;

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5 in, same as Part I
pres.title = "Part II — How Does a Machine Talk?";
pres.author = "UMC Bot";
pres.company = "UMC Bot × House of AI";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;
const NAVY = C.text1, WHITE = C.background1, CARD = C.text2, LIGHT = C.background2;
const CYAN = C.accent1, YEL = C.accent2, INDIGO = C.accent3, LAV = C.accent4, BORDER = C.accent5, ORANGE = C.accent6;
const MONO = "JetBrains Mono";
const FOOT = "UMC Bot × House of AI · How does a machine learn and talk?";

// ------------------------------------------------------------------ layouts
const footer = (color) => [
  { text: { text: FOOT, options: { x: 0.6, y: 6.95, w: 8, h: 0.3, fontSize: 10, color, margin: 0 } } },
];
pres.defineSlideMaster({
  title: "CONTENT_DARK", background: { color: NAVY },
  objects: [
    { placeholder: { options: { name: "eyebrow", type: "body", x: 0.6, y: 0.42, w: 12.1, h: 0.32, fontSize: 12, bold: true, color: CYAN, charSpacing: 2, margin: 0, valign: "top" }, text: "" } },
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.78, w: 12.1, h: 0.75, fontSize: 32, bold: true, color: WHITE, fontFace: THEME.headFontFace, margin: 0, valign: "top", align: "left" }, text: "" } },
    ...footer(LAV),
  ],
  slideNumber: { x: 12.2, y: 6.95, w: 0.5, h: 0.3, fontSize: 10, color: LAV, align: "right" },
});
pres.defineSlideMaster({
  title: "CONTENT_LIGHT", background: { color: LIGHT },
  objects: [
    { placeholder: { options: { name: "eyebrow", type: "body", x: 0.6, y: 0.42, w: 12.1, h: 0.32, fontSize: 12, bold: true, color: INDIGO, charSpacing: 2, margin: 0, valign: "top" }, text: "" } },
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.78, w: 12.1, h: 0.75, fontSize: 32, bold: true, color: NAVY, fontFace: THEME.headFontFace, margin: 0, valign: "top", align: "left" }, text: "" } },
    ...footer(INDIGO),
  ],
  slideNumber: { x: 12.2, y: 6.95, w: 0.5, h: 0.3, fontSize: 10, color: INDIGO, align: "right" },
});
pres.defineSlideMaster({
  title: "SECTION", background: { color: NAVY },
  objects: [
    { placeholder: { options: { name: "num", type: "body", x: 0.6, y: 1.9, w: 6, h: 1.1, fontSize: 66, color: CYAN, fontFace: THEME.headFontFace, margin: 0, valign: "bottom" }, text: "" } },
    { rect: { x: 0.62, y: 3.12, w: 0.85, h: 0.06, fill: { color: YEL }, line: { type: "none" } } },
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 3.35, w: 12, h: 1.0, fontSize: 48, bold: true, color: WHITE, fontFace: THEME.headFontFace, margin: 0, valign: "top", align: "left" }, text: "" } },
    { placeholder: { options: { name: "sub", type: "body", x: 0.6, y: 4.45, w: 12, h: 0.5, fontSize: 16, color: LAV, margin: 0, valign: "top" }, text: "" } },
  ],
});
pres.defineSlideMaster({ title: "TITLE", background: { color: NAVY }, objects: [] });

// ------------------------------------------------------------------ helpers
let SECTION = "Opening";
let nObj = 0;
const oid = (k) => `${k}-${++nObj}`;

function content(eyebrow, title, notes, light = false) {
  const s = pres.addSlide({ masterName: light ? "CONTENT_LIGHT" : "CONTENT_DARK", sectionTitle: SECTION });
  s.addText(eyebrow.toUpperCase(), { placeholder: "eyebrow" });
  s.addText(title, { placeholder: "title" });
  if (notes) s.addNotes(notes);
  s._light = light;
  return s;
}

function section(num, title, sub, notes) {
  SECTION = `${num} · ${title}`;
  pres.addSection({ title: SECTION });
  const s = pres.addSlide({ masterName: "SECTION", sectionTitle: SECTION });
  s.addText(num, { placeholder: "num" });
  s.addText(title, { placeholder: "title" });
  s.addText(sub, { placeholder: "sub" });
  if (notes) s.addNotes(notes);
  return s;
}

// rounded card with optional header + body; highlight = yellow border (as in Part I)
function card(s, x, y, w, h, { head, body, num, highlight = false, bodySize = 15, headSize = 18, headColor, align = "left", valign = "top" } = {}) {
  const light = s._light;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x, y, w, h, rectRadius: 0.08, objectName: oid("card"),
    fill: { color: light ? WHITE : CARD }, line: { color: highlight ? YEL : (light ? LAV : BORDER), width: highlight ? 1.5 : 1 },
  });
  const runs = [];
  if (num) runs.push({ text: num, options: { fontSize: 20, bold: true, color: highlight ? YEL : CYAN, fontFace: THEME.headFontFace, breakLine: true } });
  if (head) runs.push({ text: head, options: { fontSize: headSize, bold: true, color: headColor || (light ? NAVY : WHITE), fontFace: THEME.headFontFace, breakLine: !!body, paraSpaceAfter: 4 } });
  if (body) {
    const parts = Array.isArray(body) ? body : [body];
    parts.forEach((b, i) => {
      const o = typeof b === "string" ? { text: b, options: {} } : b;
      runs.push({ text: o.text, options: { fontSize: bodySize, color: light ? INDIGO : LAV, breakLine: i < parts.length - 1, ...o.options } });
    });
  }
  s.addText(runs, { x: x + 0.18, y: y + 0.12, w: w - 0.36, h: h - 0.24, valign, align, margin: 0, isTextBox: true, objectName: oid("cardtext") });
}

function arrow(s, x, y, w = 0.45, color = CYAN, down = false) {
  s.addShape(pres.shapes.RIGHT_ARROW, {
    x, y, w: down ? 0.28 : w, h: down ? w : 0.26, rotate: down ? 90 : 0,
    fill: { color }, line: { type: "none" }, objectName: oid("arrow"),
  });
}

function code(s, x, y, w, h, text, size = 13) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.06, fill: { color: s._light ? NAVY : CARD }, line: { color: BORDER, width: 1 }, objectName: oid("codebg") });
  s.addText(text, { x: x + 0.2, y: y + 0.12, w: w - 0.4, h: h - 0.24, fontFace: MONO, fontSize: size, color: WHITE, valign: "top", margin: 0, isTextBox: true, objectName: oid("code") });
}

function txt(s, text, x, y, w, h, opts = {}) {
  s.addText(text, { x, y, w, h, margin: 0, isTextBox: true, fontSize: 16, color: s._light ? NAVY : WHITE, valign: "top", objectName: oid("txt"), ...opts });
}

// horizontal probability bars (next-token prediction visuals)
function bars(s, x, y, items, { maxW = 5, rowH = 0.48, hi = 0 } = {}) {
  const max = Math.max(...items.map((d) => d[1]));
  items.forEach(([label, p], i) => {
    const yy = y + i * rowH;
    txt(s, label, x, yy, 1.4, rowH - 0.08, { fontSize: 16, bold: i === hi, valign: "middle", fontFace: MONO });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 1.5, y: yy + 0.08, w: Math.max(0.08, (p / max) * maxW), h: rowH - 0.2, rectRadius: 0.04, fill: { color: i === hi ? YEL : LAV }, line: { type: "none" }, objectName: oid("bar") });
    txt(s, `${Math.round(p * 100)}%`, x + 1.6 + (p / max) * maxW, yy, 0.9, rowH - 0.08, { fontSize: 14, color: s._light ? INDIGO : LAV, valign: "middle" });
  });
}

// matrix of cells; fn(r,c) -> {t, fill, color}
function matrix(s, x, y, n, cell, fn, labels) {
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
    const v = fn(r, c);
    s.addShape(pres.shapes.RECTANGLE, { x: x + c * cell, y: y + r * cell, w: cell - 0.04, h: cell - 0.04, fill: { color: v.fill }, line: { type: "none" }, objectName: oid("cell") });
    s.addText(v.t, { x: x + c * cell, y: y + r * cell, w: cell - 0.04, h: cell - 0.04, fontSize: v.size || 13, color: v.color, align: "center", valign: "middle", fontFace: MONO, margin: 0, isTextBox: true, objectName: oid("celltxt") });
  }
  if (labels) labels.forEach((l, i) => {
    txt(s, l, x - 0.55, y + i * cell, 0.45, cell - 0.04, { fontSize: 13, align: "right", valign: "middle", fontFace: MONO, color: LAV });
    txt(s, l, x + i * cell, y - 0.38, cell - 0.04, 0.32, { fontSize: 13, align: "center", fontFace: MONO, color: LAV });
  });
}

function handsOn(code_, title, file, minutes, steps, checkpoints, notes) {
  const s = content(`Hands-on · ${code_}`, title, notes);
  // notebook card
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 1.85, w: 5.6, h: 4.7, rectRadius: 0.1, fill: { color: CARD }, line: { color: YEL, width: 1.5 }, objectName: oid("nbcard") });
  txt(s, "OPEN IN GOOGLE COLAB", 0.95, 2.15, 5, 0.35, { fontSize: 12, bold: true, color: CYAN, charSpacing: 2 });
  txt(s, file, 0.95, 2.55, 5, 0.9, { fontSize: 18, bold: true, fontFace: MONO, color: WHITE });
  txt(s, [
    { text: `⏱  about ${minutes} minutes`, options: { breakLine: true } },
    { text: `✅  ${checkpoints} checkpoint questions`, options: { breakLine: true } },
    { text: "⌨  Shift + Enter runs a cell" },
  ], 0.95, 3.55, 5, 1.3, { fontSize: 16, color: LAV, paraSpaceAfter: 6 });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.95, y: 5.0, w: 4.9, h: 1.25, rectRadius: 0.06, fill: { color: NAVY }, line: { color: BORDER, width: 1, dashType: "dash" }, objectName: oid("qr") });
  txt(s, "QR code / short link to the notebook", 0.95, 5.0, 4.9, 1.25, { fontSize: 13, color: LAV, align: "center", valign: "middle" });
  // steps
  steps.forEach(([h, b], i) => card(s, 6.6, 1.85 + i * 1.6, 6.1, 1.4, { num: String(i + 1), head: h, body: b, highlight: i === steps.length - 1 }));
  return s;
}

// ------------------------------------------------------------------ slides
// 1 · Title
{
  pres.addSection({ title: SECTION });
  const s = pres.addSlide({ masterName: "TITLE", sectionTitle: SECTION });
  s._light = false;
  txt(s, "WORKSHOP · PART II · HANDS-ON", 0.6, 0.9, 7, 0.35, { fontSize: 12, bold: true, color: CYAN, charSpacing: 2 });
  txt(s, "How Does a Machine Talk?", 0.6, 1.35, 7.3, 2.2, { fontSize: 52, bold: true, fontFace: THEME.headFontFace, color: WHITE });
  txt(s, "Building a mini-GPT from scratch, one milestone at a time: tokens, a bigram model, attention and the Transformer.", 0.6, 3.6, 6.8, 0.9, { fontSize: 16, color: LAV });
  s.addImage({ path: path.join(MEDIA, "image-1-1.png"), x: 8.3, y: 1.0, w: 4.2, h: 4.2, objectName: "network-art" });
  txt(s, "Invited by", 0.6, 5.05, 1.6, 0.3, { fontSize: 11, color: LAV });
  txt(s, "Presented by", 2.3, 5.05, 1.6, 0.3, { fontSize: 11, color: LAV });
  s.addImage({ path: path.join(MEDIA, "image-1-2.png"), x: 0.6, y: 5.4, w: 1.0, h: 0.99, objectName: "house-of-ai-logo", altText: "Artificial Intelligence House logo" });
  s.addImage({ path: path.join(MEDIA, "image-1-3.png"), x: 2.3, y: 5.45, w: 1.27, h: 0.9, objectName: "umcbot-logo", altText: "UMC Bot logo" });
  s.addNotes("Welcome back from the break. Part I explained how a machine learns. Part II applies the exact same engine to text: by the end, everyone will have trained a small GPT that writes Shakespeare-like text in their own Colab notebook.");
}

// 2 · Recap of the engine
{
  const s = content("Where we are", "Part I gave us the engine. Now we feed it text",
    "One-minute recap. The four boxes did not change: what changes in Part II is the model in box 1 and the data. Point at box 3: backpropagation is the same chain rule as the single neuron.");
  const items = [["Predict", "The model computes an output from its current weights."],
    ["Measure", "A loss turns the error into one number."],
    ["Adjust", "Backpropagation nudges every weight downhill."],
    ["Repeat", "Thousands of times, over all the data."]];
  items.forEach(([h, b], i) => {
    card(s, 0.6 + i * 3.1, 1.9, 2.65, 2.3, { num: String(i + 1), head: h, body: b, highlight: i === 2 });
    if (i < 3) arrow(s, 3.28 + i * 3.1, 2.92, 0.38);
  });
  card(s, 0.6, 4.6, 5.9, 1.9, { head: "Part I: numbers in, numbers out", body: "House prices, XOR, 8×8 handwritten digits. The input was already numbers." });
  card(s, 6.8, 4.6, 5.9, 1.9, { head: "Part II: text in, text out", body: "We must turn words into numbers, predict the next piece of text, and turn numbers back into words.", highlight: true });
}

// 3 · Roadmap
{
  const s = content("Roadmap · Part II", "Four milestones, four notebooks",
    "Each milestone = short theory on slides, then the notebook, then the checkpoint quiz at the end of the notebook. Times are approximate: about 110 minutes in total, then the debate. Follow Karpathy's 'Let's build GPT' progression.");
  const ms = [["T1", "Text becomes numbers", "Tokens, IDs, embeddings, training examples", "25 min"],
    ["T2", "The bigram model", "The first machine that talks: count, sample, measure the loss", "25 min"],
    ["T3", "From context to attention", "Average the past, mask the future, Query · Key · Value", "30 min"],
    ["T4", "Mini-GPT", "Multi-head attention, Transformer blocks, training, temperature", "30 min"]];
  ms.forEach(([n, h, b, t], i) => {
    const x = 0.6 + i * 3.1;
    card(s, x, 1.9, 2.75, 3.3, { num: n, head: h, body: b, highlight: i === 3 });
    txt(s, t, x + 0.18, 4.75, 2.4, 0.35, { fontSize: 14, bold: true, color: YEL });
  });
  txt(s, [{ text: "Validation loss along the way:  ", options: { color: LAV } },
    { text: "4.17 random → 2.5 bigram → 2.4 one head → ~1.7 mini-GPT", options: { bold: true, color: WHITE, fontFace: MONO } }],
    0.6, 5.65, 12.1, 0.5, { fontSize: 16 });
}

// 4 · The one task
{
  const s = content("The core task", "One task: predict the next token",
    "Everything ChatGPT does, from answering questions to writing code, is this task repeated: pick a token, append it, predict again. The probabilities shown are illustrative. Read the formula as 'the probability of a sentence is the product of next-token probabilities'.", true);
  txt(s, "The weather is …", 0.6, 1.9, 6, 0.6, { fontSize: 26, bold: true, fontFace: THEME.headFontFace });
  bars(s, 0.6, 2.7, [["sunny", 0.45], ["cold", 0.25], ["beautiful", 0.15], ["cloudy", 0.10], ["other", 0.05]], { maxW: 3.6 });
  txt(s, "Illustrative probabilities", 0.6, 5.25, 4, 0.3, { fontSize: 11, color: INDIGO, italic: true });
  card(s, 7.0, 1.9, 5.7, 1.6, { head: "Autoregressive", body: "Predict one token, append it, repeat. The output becomes the next input." });
  card(s, 7.0, 3.7, 5.7, 1.6, { head: "Self-supervised", body: "The text provides its own answers: the target is simply the next token." });
  code(s, 7.0, 5.5, 5.7, 0.8, "P(x₁…x_T) = Π P(x_t | x₁…x_{t−1})", 15);
}

// ---------------- T1
section("T1", "Text becomes numbers", "Tokens, IDs and embeddings · about 25 minutes",
  "Milestone 01 of the build. The network only computes with numbers, so the first problem is representation.");
{
  const s = content("Four stages", "From text to vectors",
    "Insist that these are four different things. IDs are just labels; vectors are what the network actually computes with. Character IDs here are the real Tiny Shakespeare IDs for 'Hello'.");
  const st = [["1 · Text", "Hello", "a string"], ["2 · Tokens", "H e l l o", "pieces of text"], ["3 · IDs", "20 43 50 50 53", "integer labels"], ["4 · Vectors", "[.12 −.80 …]", "learned numbers"]];
  st.forEach(([h, v, b], i) => {
    const x = 0.6 + i * 3.1;
    card(s, x, 2.0, 2.65, 2.4, { head: h, body: [{ text: v, options: { fontFace: MONO, fontSize: 18, color: WHITE, bold: true, breakLine: true } }, { text: b, options: {} }], highlight: i === 3 });
    if (i < 3) arrow(s, x + 2.68, 3.05, 0.38);
  });
  card(s, 0.6, 4.85, 12.1, 1.6, { head: "Our tokenizer for the whole workshop: one character = one token", body: "Tiny Shakespeare has 65 different characters, so our vocabulary has 65 tokens. encode(\"Hello\") gives IDs; decode(IDs) gives \"Hello\" back. Round trip: decode(encode(x)) = x." });
}
{
  const s = content("What is a token?", "Characters, words or sub-words?",
    "Ask the room: why not whole words? Answer: unknown words (PyTorch, your name) and a huge vocabulary. Real LLMs use sub-words: GPT-4's tokenizer has about 100,000 tokens. Strawberry example: the model sees chunks, not letters, which is why it struggles to count the r's.");
  card(s, 0.6, 1.9, 3.85, 3.1, { head: "Characters", body: ["Vocabulary: tiny (65)", "Sequences: very long", { text: "Never meets an unknown word, but must learn spelling.", options: { italic: true } }] });
  card(s, 4.74, 1.9, 3.85, 3.1, { head: "Words", body: ["Vocabulary: huge", "Sequences: short", { text: "\"PyTorch\" was never seen? Out of vocabulary.", options: { italic: true } }] });
  card(s, 8.88, 1.9, 3.85, 3.1, { head: "Sub-words (real LLMs)", body: ["Vocabulary: ~100,000", "Sequences: medium", { text: "The practical compromise used by GPT models.", options: { italic: true } }], highlight: true });
  code(s, 0.6, 5.3, 12.1, 1.2, "\"strawberry\"  →  [\"str\", \"aw\", \"berry\"]      the model never sees the letters\n\"Learning is fun\"  →  [\"Learning\", \" is\", \" fun\"]   3 tokens", 15);
}
{
  const s = content("Embeddings", "An ID is a label. The model needs a vector",
    "ID 43 is not 'more' than ID 39. If we fed IDs as numbers, the model would invent fake order. Instead each ID selects a row of a learnable table. Mathematically: one-hot vector times the table. Training moves the rows so that similar tokens end up close: the 'meaning as position' picture from Part I.", true);
  // table illustration
  const rows = [["a", "0.21  −0.10  0.70  …"], ["b", "0.50   0.33 −0.20  …"], ["c", "−0.41  0.80  0.12  …"], ["…", "…"], ["z", "0.93  −0.52  0.25  …"]];
  txt(s, "Embedding table E  (65 rows × d numbers)", 0.6, 1.85, 6, 0.4, { fontSize: 15, bold: true });
  rows.forEach(([k, v], i) => {
    const hl = i === 2;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 2.35 + i * 0.62, w: 5.6, h: 0.52, rectRadius: 0.05, fill: { color: hl ? YEL : WHITE }, line: { color: LAV, width: 1 }, objectName: oid("row") });
    txt(s, k, 0.8, 2.35 + i * 0.62, 0.6, 0.52, { fontSize: 15, fontFace: MONO, bold: true, valign: "middle" });
    txt(s, v, 1.5, 2.35 + i * 0.62, 4.5, 0.52, { fontSize: 15, fontFace: MONO, valign: "middle" });
  });
  txt(s, "token 'c' → ID 2 → row 2", 0.6, 5.5, 6, 0.4, { fontSize: 14, color: INDIGO, italic: true });
  card(s, 6.8, 1.9, 5.9, 1.45, { head: "A learnable lookup table", body: "Each token ID picks its row. The numbers start random." });
  card(s, 6.8, 3.55, 5.9, 1.45, { head: "Learned, not designed", body: "Backpropagation updates the rows like any other weight." });
  card(s, 6.8, 5.2, 5.9, 1.3, { head: "Shape to remember", body: [{ text: "(B, T) IDs  →  (B, T, C) vectors", options: { fontFace: MONO } }] });
}
{
  const s = content("Training examples", "One chunk of text hides many lessons",
    "Read the table aloud like Karpathy: when the input is 'F', the target is 'i'; when the input is 'Fi', the target is 'r'... A chunk of 8 characters gives 8 examples. In the notebook a batch is 4 chunks of 8: shape (4, 8). Self-supervised: nobody labels anything.");
  const ex = [["F", "i"], ["Fi", "r"], ["Fir", "s"], ["Firs", "t"], ["First", " "], ["First ", "C"]];
  txt(s, "Input (context)", 0.6, 1.9, 3, 0.35, { fontSize: 13, bold: true, color: CYAN });
  txt(s, "Target (next char)", 4.0, 1.9, 2.5, 0.35, { fontSize: 13, bold: true, color: YEL });
  ex.forEach(([a, b], i) => {
    code(s, 0.6, 2.3 + i * 0.68, 3.1, 0.56, `"${a}"`, 15);
    arrow(s, 3.78, 2.45 + i * 0.68, 0.3);
    code(s, 4.15, 2.3 + i * 0.68, 1.6, 0.56, `"${b}"`, 15);
  });
  card(s, 6.5, 1.9, 6.2, 1.5, { head: "The target is the input shifted by one", body: [{ text: "x = \"First Ci\"    y = \"irst Cit\"", options: { fontFace: MONO } }] });
  card(s, 6.5, 3.6, 6.2, 1.4, { head: "90% to train, 10% to check", body: "Validation text is never trained on: it tells us if the model generalises." });
  card(s, 6.5, 5.2, 6.2, 1.3, { head: "A batch = B chunks of T tokens", body: "batch_size × block_size, e.g. (4, 8)", highlight: true });
}
handsOn("T1", "Build your tokenizer", "T1_notebook.ipynb", 25,
  [["Load and explore Tiny Shakespeare", "One million characters, 65 symbols, frequency chart."],
    ["Encode, decode, compare with GPT-4's tokenizer", "Encode your name. Why can't the model count the r's in 'strawberry'?"],
    ["Build (input → target) batches", "Change block_size and watch how many examples one chunk hides."]],
  5, "BEFORE THE SESSION: replace the dashed box with a QR code / short link to the T1 notebook (e.g. a GitHub repo opened in Colab). Walk the room during this exercise; the tiktoken cell needs internet, and nothing else depends on it.");

// ---------------- T2
section("T2", "The bigram model", "The first machine that talks · about 25 minutes",
  "Milestone 02. The simplest possible language model: look at one character, predict the next.");
{
  const s = content("Learning by counting", "Look at one character, guess the next",
    "Count every pair of consecutive characters in the book, then turn each row into probabilities. After 'q' comes 'u' 91% of the time (with +1 smoothing). This 65×65 table IS a language model. Values come from the T2 notebook on Tiny Shakespeare.", true);
  txt(s, "After the letter q …", 0.6, 1.9, 6, 0.5, { fontSize: 24, bold: true, fontFace: THEME.headFontFace });
  bars(s, 0.6, 2.6, [["u", 0.91], ["other", 0.09]], { maxW: 3.6 });
  txt(s, "After a space …", 0.6, 4.25, 6, 0.5, { fontSize: 24, bold: true, fontFace: THEME.headFontFace });
  bars(s, 0.6, 4.9, [["t", 0.14], ["a", 0.08], ["s", 0.07]], { maxW: 3.6 });
  card(s, 7.0, 1.9, 5.7, 2.1, { head: "A 65 × 65 table", body: "Row = current character, column = next character. Each cell counts how often that pair appears in Shakespeare." });
  card(s, 7.0, 4.25, 5.7, 2.25, { head: "Rows become probabilities", body: "Divide each row by its total: every row sums to 1. That is all a bigram model knows.", highlight: true });
}
{
  const s = content("Generation", "How a language model talks",
    "This loop is identical in ChatGPT. Sampling (instead of always taking the top choice) is why you get a different answer each time. The bigram output looks like a play, with names, colons and line breaks, but means nothing: it only sees one character back.");
  const steps = [["Predict", "probabilities for the next token"], ["Sample", "draw one token at random, by probability"], ["Append", "add it to the text"], ["Repeat", "the new text is the next input"]];
  steps.forEach(([h, b], i) => {
    card(s, 0.6 + i * 3.1, 1.9, 2.65, 1.75, { num: String(i + 1), head: h, body: b, highlight: i === 1 });
    if (i < 3) arrow(s, 3.28 + i * 3.1, 2.65, 0.38);
  });
  txt(s, "What our bigram writes after training:", 0.6, 4.0, 8, 0.4, { fontSize: 15, bold: true, color: CYAN });
  code(s, 0.6, 4.45, 12.1, 2.05, "ARTENETo ht g ostsh te t, bon'ldericomeeche onl s\nHARKESo or't gecuris amove atsed me fe n You whan'price\nAn imou st t,\nThapathey,\nTR:\nfom Of imbatu tithen.", 15);
}
{
  const s = content("Reading the loss", "How surprised is the model by the real next character?",
    "Loss = average of minus log of the probability given to the right answer. Uniform guessing over 65 characters gives −log(1/65) = 4.17. The counting bigram and the trained bigram both land near 2.5 on validation text. Lower is better; 0 would mean always certain and always right.");
  const stats = [["4.17", "random guessing", "−log(1/65): every character equally likely"], ["≈ 2.5", "bigram", "one character of context"], ["0", "perfect", "always certain, always right"]];
  stats.forEach(([n, h, b], i) => {
    const x = 0.6 + i * 4.1;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.9, w: 3.8, h: 2.9, rectRadius: 0.1, fill: { color: CARD }, line: { color: i === 1 ? YEL : BORDER, width: i === 1 ? 1.5 : 1 }, objectName: oid("stat") });
    txt(s, n, x + 0.3, 2.1, 3.3, 1.3, { fontSize: 60, bold: true, fontFace: THEME.headFontFace, color: i === 1 ? YEL : CYAN });
    txt(s, h, x + 0.3, 3.45, 3.3, 0.45, { fontSize: 20, bold: true });
    txt(s, b, x + 0.3, 3.95, 3.3, 0.7, { fontSize: 14, color: LAV });
  });
  code(s, 0.6, 5.2, 12.1, 0.75, "loss = − log( probability the model gave to the correct next token )", 16);
  txt(s, "Confidently wrong is punished hard: p = 0.01 costs 4.6, p = 0.9 costs 0.1.", 0.6, 6.1, 12.1, 0.4, { fontSize: 14, color: LAV });
}
{
  const s = content("Same model, learned", "Gradient descent rediscovers the table",
    "Now we replace counting with the Part I engine. The model is one embedding table of 65×65 numbers: the row of the current character holds raw scores (logits) for the next one. Softmax turns scores into probabilities, cross-entropy measures the error, backprop updates the table. After training, the learned probability of 'u' after 'q' matches the counted one.", true);
  const st = [["Embedding(65, 65)", "row = current char"], ["Logits", "65 raw scores"], ["Softmax", "→ probabilities"], ["Cross-entropy", "→ one loss number"]];
  st.forEach(([h, b], i) => {
    card(s, 0.6 + i * 3.1, 1.9, 2.65, 1.5, { head: h, body: b, headSize: 16 });
    if (i < 3) arrow(s, 3.28 + i * 3.1, 2.5, 0.38, INDIGO);
  });
  code(s, 0.6, 3.75, 6.6, 2.75, "for step in range(3000):\n    xb, yb = get_batch(\"train\")\n    logits, loss = model(xb, yb)\n    optimizer.zero_grad()\n    loss.backward()     # backprop\n    optimizer.step()    # update", 14);
  card(s, 7.6, 3.75, 5.1, 1.25, { head: "Loss: ~4.7 → ~2.5", body: "Same number the counting model reached." });
  card(s, 7.6, 5.2, 5.1, 1.3, { head: "The limit", body: "Whatever we train, it only sees one character back.", highlight: true });
}
handsOn("T2", "Make the machine talk", "T2_notebook.ipynb", 25,
  [["Count pairs, then generate", "Look at the 26×26 heatmap. What follows 'q'?"],
    ["Measure the loss", "Why is random guessing 4.17? Where does the bigram land?"],
    ["Train it with gradient descent", "Watch the loss fall, then compare its text with the counting model."]],
  5, "BEFORE THE SESSION: replace the dashed box with the T2 notebook link. Expected: validation loss around 2.5 for both the counting and the learned bigram. Training takes seconds, even on CPU.");

// ---------------- T3
section("T3", "From context to attention", "Let tokens talk to each other · about 30 minutes",
  "Milestones 03 and 04: context aggregation, then self-attention. This is the heart of the Transformer.");
{
  const s = content("The problem", "One character of memory is not enough",
    "Ask the room to complete the sentence. You need the whole context, not the last letter. Tokens must exchange information, but only with the past: when we generate, the future does not exist yet.", true);
  txt(s, [{ text: "To be, or not to b", options: { color: NAVY } }, { text: "_", options: { color: ORANGE, bold: true } }], 0.6, 2.0, 12, 1.0, { fontSize: 40, bold: true, fontFace: THEME.headFontFace });
  card(s, 0.6, 3.4, 5.9, 2.9, { head: "The bigram sees", body: [{ text: "\"b\"", options: { fontFace: MONO, fontSize: 28, bold: true, color: ORANGE, breakLine: true } }, { text: "After 'b' it might say 'e', 'u', 'y', 'r'… it has no idea we are quoting Hamlet." }] });
  card(s, 6.8, 3.4, 5.9, 2.9, { head: "We want it to see", body: [{ text: "\"To be, or not to b\"", options: { fontFace: MONO, fontSize: 22, bold: true, color: INDIGO, breakLine: true } }, { text: "Every previous token, but never the future ones." }], highlight: true });
}
{
  const s = content("First idea", "Average everything before me, with one matrix",
    "Each position takes the mean of itself and all previous positions. Instead of a loop, multiply by a lower-triangular matrix whose rows sum to 1. Zeros above the diagonal = no peeking at the future. This 'matrix trick' is the backbone of attention.");
  const fr = ["1", "½", "⅓", "¼"];
  matrix(s, 1.2, 2.4, 4, 0.95, (r, c) => c <= r ? { t: fr[r], fill: CYAN, color: NAVY, size: 18 } : { t: "0", fill: CARD, color: LAV, size: 16 }, ["1", "2", "3", "4"]);
  txt(s, "A  (4 × 4)", 1.2, 6.3, 3.8, 0.35, { fontSize: 14, color: LAV, align: "center" });
  card(s, 6.0, 1.9, 6.7, 1.4, { head: "H = A · X", body: [{ text: "row t of H = average of tokens 1…t", options: { fontFace: MONO } }] });
  card(s, 6.0, 3.5, 6.7, 1.4, { head: "Lower triangular = causal", body: "A token never receives information from the future." });
  card(s, 6.0, 5.1, 6.7, 1.4, { head: "But every past token weighs the same", body: "Language is not an average. Some words matter far more.", highlight: true });
}
{
  const s = content("The causal mask", "Hide the future with −∞, then softmax",
    "Same matrix, built the attention way: start from scores, set the future to minus infinity, apply softmax row by row. exp(−∞) = 0, so the future gets exactly zero weight. With equal scores we get back the plain average. With learned scores we get attention.");
  matrix(s, 1.0, 2.5, 4, 0.8, (r, c) => c <= r ? { t: "0", fill: CARD, color: WHITE } : { t: "−∞", fill: NAVY, color: YEL, size: 16 }, ["1", "2", "3", "4"]);
  txt(s, "scores + mask", 1.0, 5.75, 3.2, 0.35, { fontSize: 14, color: LAV, align: "center" });
  arrow(s, 4.45, 3.95, 0.7, YEL);
  txt(s, "softmax", 4.3, 3.55, 1.1, 0.35, { fontSize: 13, color: YEL, align: "center" });
  const fr = ["1", ".50", ".33", ".25"];
  matrix(s, 5.95, 2.5, 4, 0.8, (r, c) => c <= r ? { t: fr[r], fill: CYAN, color: NAVY } : { t: "0", fill: CARD, color: LAV }, ["1", "2", "3", "4"]);
  txt(s, "weights (rows sum to 1)", 5.95, 5.75, 3.2, 0.35, { fontSize: 14, color: LAV, align: "center" });
  card(s, 9.8, 2.1, 2.9, 2.0, { head: "exp(−∞) = 0", body: "Future tokens get exactly zero weight." });
  card(s, 9.8, 4.3, 2.9, 2.0, { head: "Next step", body: "Make the scores depend on the tokens.", highlight: true });
}
{
  const s = content("Self-attention", "Query, Key, Value: whom should I listen to?",
    "Library analogy: the query is what you search for, keys are the labels on the books, values are the books' contents. Each token produces all three with learned matrices. Score = query · key. The word 'it' learns to look at 'animal'. Weights shown are illustrative.", true);
  const words = ["The", "animal", "didn't", "cross", "the", "street", "because", "it"];
  const w = [0.03, 0.55, 0.02, 0.02, 0.02, 0.12, 0.08, 0.16];
  words.forEach((wd, i) => {
    const x = 0.6 + i * 1.5, hgt = 0.12 + w[i] * 2.4;
    s.addShape(pres.shapes.RECTANGLE, { x: x + 0.2, y: 3.6 - hgt, w: 1.1, h: hgt, fill: { color: i === 1 ? ORANGE : LAV }, line: { type: "none" }, objectName: oid("attbar") });
    txt(s, `${Math.round(w[i] * 100)}%`, x, 3.6 - hgt - 0.35, 1.5, 0.3, { fontSize: 13, align: "center", color: INDIGO });
    txt(s, wd, x, 3.7, 1.5, 0.4, { fontSize: 15, bold: i === 1 || i === 7, align: "center", color: i === 7 ? INDIGO : NAVY });
  });
  txt(s, "How much does “it” listen to each earlier word?", 0.6, 1.6, 12, 0.4, { fontSize: 15, italic: true, color: INDIGO });
  card(s, 0.6, 4.4, 3.85, 1.3, { head: "Query", body: "What am I looking for?" });
  card(s, 4.74, 4.4, 3.85, 1.3, { head: "Key", body: "What do I contain?" });
  card(s, 8.88, 4.4, 3.85, 1.3, { head: "Value", body: "What do I pass on?" });
  code(s, 0.6, 5.9, 12.1, 0.7, "Attention(Q, K, V) = softmax( Q·Kᵀ / √d  +  mask ) · V", 16);
}
{
  const s = content("Two details that matter", "Scaling by √d, and giving tokens a position",
    "Dot products of random d-dimensional vectors have variance about d; large scores make softmax pick one token almost always and learning stalls. Dividing by √d brings variance back to about 1. Second: attention is a weighted sum, so on its own it ignores order; 'dog bites man' would look like 'man bites dog'. We add a learned position vector to every token.");
  card(s, 0.6, 1.9, 5.9, 2.4, { head: "Why divide by √d?", body: ["q·k has variance ≈ d (64 → 64)", "q·k / √d has variance ≈ 1", { text: "Keeps softmax from becoming too peaky.", options: { italic: true } }] });
  code(s, 0.6, 4.5, 5.9, 1.95, "softmax([2, 1, 0.1])     = [.66 .24 .10]\nsoftmax([2, 1, 0.1] × 8) = [1.0 .00 .00]", 14);
  card(s, 6.8, 1.9, 5.9, 2.4, { head: "Position embeddings", body: ["Attention alone ignores word order.", { text: "x = token_embedding + position_embedding", options: { fontFace: MONO } }], highlight: true });
  card(s, 6.8, 4.5, 5.9, 1.95, { head: "\"dog bites man\" ≠ \"man bites dog\"", body: "Same tokens, different positions, different meaning." });
}
handsOn("T3", "Build one attention head", "T3_notebook.ipynb", 30,
  [["Average with the matrix trick", "Loop vs one multiplication: same result."],
    ["Compute attention step by step", "Q, K, V, scores, mask, softmax. Plot the weights."],
    ["Train and look inside", "Beat the bigram, see the heatmap, prove it never peeks at the future."]],
  5, "BEFORE THE SESSION: replace the dashed box with the T3 notebook link. Expected validation loss: bigram about 2.5, one head about 2.4. A small win: the next notebook adds what is missing. Training takes about 1 minute on CPU and less on GPU.");

// ---------------- T4
section("T4", "Mini-GPT", "Multi-head attention, Transformer blocks, generation · about 30 minutes",
  "Milestones 05, 06 and 07: from one attention head to a full GPT-style decoder.");
{
  const s = content("Multi-head attention", "Several heads look for different things, in parallel",
    "One head learns one way of mixing information. Language has many relations at once: grammar, nearby letters, names, rhyme. We split the vector into H smaller heads, run attention in each, glue the results back together and mix them with one more linear layer. Nobody assigns roles to heads; specialisation emerges from training.");
  const heads = ["Head 1", "Head 2", "Head 3", "Head 4"];
  card(s, 0.6, 1.9, 2.6, 4.6, { head: "Input x", body: [{ text: "(B, T, 192)", options: { fontFace: MONO, breakLine: true } }, { text: "one vector per token" }], valign: "middle" });
  heads.forEach((h, i) => {
    arrow(s, 3.3, 2.15 + i * 1.18, 0.4);
    card(s, 3.85, 1.9 + i * 1.18, 3.2, 1.0, { head: h, body: [{ text: "Q K V · 48 dims", options: { fontFace: MONO } }], headSize: 15, bodySize: 13 });
    arrow(s, 7.15, 2.15 + i * 1.18, 0.4);
  });
  card(s, 7.7, 1.9, 2.3, 4.6, { head: "Concat", body: [{ text: "4 × 48 = 192", options: { fontFace: MONO, breakLine: true } }, { text: "+ output projection" }], valign: "middle", highlight: true });
  card(s, 10.3, 1.9, 2.4, 4.6, { head: "Rule", body: [{ text: "d_head = C / H", options: { fontFace: MONO, breakLine: true } }, { text: "The output has the same shape as the input." }], valign: "middle" });
}
{
  const s = content("The Transformer block", "Communicate, then compute",
    "Pre-LayerNorm block, as in GPT-2. Attention lets tokens exchange information; the feed-forward network lets each token process what it gathered, on its own. Each sub-layer is wrapped in a residual connection: x plus a correction. The block keeps the shape (B, T, C), so we can stack as many as we like.", true);
  const flow = [["x", WHITE], ["LayerNorm", WHITE], ["Multi-head attention", YEL], ["+ x  (residual)", WHITE], ["LayerNorm", WHITE], ["Feed-forward: Linear ×4 → GELU → Linear", YEL], ["+  (residual)", WHITE]];
  flow.forEach(([t, f], i) => {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 1.85 + i * 0.68, w: 5.6, h: 0.5, rectRadius: 0.06, fill: { color: f }, line: { color: LAV, width: 1 }, objectName: oid("flow") });
    txt(s, t, 0.6, 1.85 + i * 0.68, 5.6, 0.5, { fontSize: 14, bold: f === YEL, align: "center", valign: "middle" });
  });
  card(s, 6.8, 1.9, 5.9, 1.4, { head: "Attention = communication", body: "Tokens exchange information with earlier tokens." });
  card(s, 6.8, 3.5, 5.9, 1.4, { head: "Feed-forward = computation", body: "Each token processes what it gathered, independently." });
  card(s, 6.8, 5.1, 5.9, 1.4, { head: "Shape in = shape out", body: [{ text: "(B, T, C) → (B, T, C): stack N blocks", options: {} }], highlight: true });
}
{
  const s = content("Making deep stacks trainable", "Residual connections and LayerNorm",
    "Residual: each block adds a correction to the existing representation instead of rebuilding it; the derivative of x + f(x) contains the identity, a highway for gradients. LayerNorm: rescale each token's vector to mean 0 and variance 1, then apply a learned scale and shift; it keeps numbers stable. Dropout switches off random neurons during training to fight overfitting.");
  card(s, 0.6, 1.9, 3.85, 3.0, { num: "+", head: "Residual", body: ["Output = input + correction.", { text: "Gradients flow straight through deep stacks.", options: { italic: true } }] });
  card(s, 4.74, 1.9, 3.85, 3.0, { num: "≈", head: "LayerNorm", body: ["Each token's vector → mean 0, variance 1.", { text: "Keeps the numbers in a stable range.", options: { italic: true } }] });
  card(s, 8.88, 1.9, 3.85, 3.0, { num: "×", head: "Dropout", body: ["Randomly silence 10% of neurons in training.", { text: "Fights overfitting (Part I).", options: { italic: true } }] });
  code(s, 0.6, 5.2, 12.1, 1.25, "x = x + attention(layer_norm_1(x))     # communicate\nx = x + feed_forward(layer_norm_2(x))  # compute", 16);
}
{
  const s = content("The whole model", "Our mini-GPT, end to end",
    "Walk top to bottom. The GPU configuration of the notebook: 6 blocks, 6 heads, 192 dimensions, 128 characters of context, about 2.7 million parameters. Each block has about 12·C² parameters. GPT-3 uses the same recipe with 96 blocks and 175 billion parameters.");
  const st = ["Token IDs  (B, T)", "Token embedding + position embedding", "Transformer block × 6", "Final LayerNorm", "Linear → 65 scores per position", "Softmax → next-token probabilities"];
  st.forEach((t, i) => {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 1.85 + i * 0.78, w: 5.8, h: 0.58, rectRadius: 0.06, fill: { color: i === 2 ? INDIGO : CARD }, line: { color: i === 2 ? YEL : BORDER, width: 1 }, objectName: oid("stack") });
    txt(s, t, 0.6, 1.85 + i * 0.78, 5.8, 0.58, { fontSize: 15, bold: i === 2, align: "center", valign: "middle" });
  });
  const stats = [["≈ 2.7 M", "parameters in our mini-GPT"], ["175 B", "parameters in GPT-3"], ["≈ 12·C²", "parameters per block"]];
  stats.forEach(([n, l], i) => {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 7.0, y: 1.9 + i * 1.55, w: 5.7, h: 1.35, rectRadius: 0.08, fill: { color: CARD }, line: { color: i === 0 ? YEL : BORDER, width: 1 }, objectName: oid("stat") });
    txt(s, n, 7.3, 1.95 + i * 1.55, 2.6, 1.25, { fontSize: 32, bold: true, fontFace: THEME.headFontFace, color: i === 0 ? YEL : CYAN, valign: "middle" });
    txt(s, l, 9.9, 1.95 + i * 1.55, 2.7, 1.25, { fontSize: 15, color: LAV, valign: "middle" });
  });
}
{
  const s = content("Generation", "Temperature: how adventurous should it be?",
    "Divide the scores by T before softmax. Low T sharpens the distribution: safe, repetitive, good for facts and code. High T flattens it: varied, then chaotic. Top-k keeps only the k most likely tokens before sampling. Numbers shown: softmax of [2, 1, 0.1] at three temperatures.", true);
  const temps = [["T = 0.5", [0.86, 0.12, 0.02]], ["T = 1.0", [0.66, 0.24, 0.10]], ["T = 2.0", [0.50, 0.30, 0.20]]];
  temps.forEach(([t, p], i) => {
    const x = 0.6 + i * 4.1;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.9, w: 3.8, h: 3.1, rectRadius: 0.08, fill: { color: WHITE }, line: { color: i === 1 ? INDIGO : LAV, width: 1 }, objectName: oid("tcard") });
    txt(s, t, x + 0.25, 2.05, 3.3, 0.45, { fontSize: 20, bold: true, fontFace: THEME.headFontFace });
    ["A", "B", "C"].forEach((lab, j) => {
      const hg = p[j] * 2.0;
      s.addShape(pres.shapes.RECTANGLE, { x: x + 0.45 + j * 1.05, y: 4.5 - hg, w: 0.75, h: hg, fill: { color: j === 0 ? INDIGO : LAV }, line: { type: "none" }, objectName: oid("tbar") });
      txt(s, p[j].toFixed(2), x + 0.3 + j * 1.05, 4.15 - hg, 1.05, 0.3, { fontSize: 13, align: "center", color: INDIGO });
      txt(s, lab, x + 0.3 + j * 1.05, 4.55, 1.05, 0.3, { fontSize: 13, align: "center", bold: true });
    });
  });
  code(s, 0.6, 5.3, 6.4, 1.2, "p = softmax( scores / T )\ntop-k: keep the k best, then sample", 15);
  card(s, 7.3, 5.3, 5.4, 1.2, { head: "Low T for code and facts", body: "High T for brainstorming and poetry." });
}
handsOn("T4", "Train your own GPT", "T4_notebook.ipynb", 30,
  [["Switch Colab to a T4 GPU", "Runtime → Change runtime type → T4 GPU. Then run the model cells."],
    ["Train for ~3 minutes", "Watch train and validation loss fall well below the bigram's 2.5."],
    ["Make it talk", "Prompt ROMEO:, play with temperature, look inside the heads."]],
  6, "BEFORE THE SESSION: replace the dashed box with the T4 notebook link. Start this notebook's training first, then explain while it runs. GPU config: 6 blocks, 6 heads, 192 dims, 3000 steps, a few minutes on a T4. CPU fallback: a smaller model, 1500 steps, slower and weaker. If Colab GPUs are unavailable, run it on the presenter laptop and project it.");

// ---------------- Wrap-up
section("05", "From mini-GPT to ChatGPT", "Scale, alignment and limits · about 10 minutes",
  "Close the loop: what we built is step 1 of how ChatGPT is made.");
{
  const s = content("Training an assistant", "What we built is step 1 of 3",
    "Our model is a pre-trained document completer: it continues Shakespeare. ChatGPT adds supervised fine-tuning on conversations written by people, then preference tuning where people rank answers (RLHF). The loss and the loop stay the same.");
  const st = [["Pre-training", "Predict the next token over a huge amount of text. Learns language and world knowledge. Most of the compute.", "← what we did today"],
    ["Supervised fine-tuning", "Train on example conversations written by people. Learns to answer instead of continue.", ""],
    ["Preference tuning", "People rank answers (RLHF). Learns to be more helpful and safer.", ""]];
  st.forEach(([h, b, t], i) => {
    card(s, 0.6 + i * 4.1, 1.9, 3.8, 3.3, { num: String(i + 1), head: h, body: b, highlight: i === 0 });
    if (t) txt(s, t, 0.8 + i * 4.1, 4.75, 3.4, 0.35, { fontSize: 14, bold: true, color: YEL });
    if (i < 2) arrow(s, 4.43 + i * 4.1, 3.4, 0.25);
  });
  code(s, 0.6, 5.55, 12.1, 0.8, "Same engine everywhere:  predict → loss = −log p(correct next token) → backprop → update", 15);
}
{
  const s = content("Scale", "Same recipe, a few billion times bigger", "Make the gap tangible. Same architecture family, same objective. The difference is scale of data, parameters, context and compute, plus the alignment steps.", true);
  const rows = [["", "Our mini-GPT", "GPT-3 class model"], ["Tokens", "65 characters", "~100,000 sub-words"], ["Training text", "1 MB of Shakespeare", "hundreds of billions of tokens"],
    ["Parameters", "≈ 2.7 million", "175 billion"], ["Context", "128 characters", "thousands of tokens and more"], ["Training", "minutes on one GPU", "weeks on thousands of GPUs"]];
  s.addTable(rows.map((r, i) => r.map((c, j) => ({ text: c, options: { bold: i === 0 || j === 0, color: i === 0 ? WHITE : NAVY, fill: { color: i === 0 ? NAVY : (i % 2 ? WHITE : LIGHT) }, fontSize: 16, fontFace: i === 0 ? THEME.headFontFace : THEME.bodyFontFace } }))),
    { x: 0.6, y: 1.9, w: 12.1, colW: [2.6, 4.5, 5.0], rowH: 0.62, border: { type: "solid", color: HEX.accent4, pt: 0.75 }, valign: "middle", margin: 0.12, objectName: "scale-table" });
  txt(s, "Our model at 2.7 M parameters vs GPT-3 at 175 B: about 65,000 times smaller.", 0.6, 6.05, 12.1, 0.4, { fontSize: 15, italic: true, color: INDIGO });
}
{
  const s = content("Limits of LLMs", "Powerful, but not magic",
    "Tie each limit back to what they built. Our mini-GPT invents plausible fake Shakespeare lines: that is hallucination in miniature. It cannot see beyond 128 characters: context window. It only knows Shakespeare: knowledge cutoff and bias from the data.");
  const lim = [["Hallucination", "Trained to be plausible, not guaranteed to be true. Our model invents fake Shakespeare lines."],
    ["Context window", "Only so much text fits. Ours sees 128 characters, nothing before."],
    ["Knowledge cutoff", "Frozen at training time. Ours knows Shakespeare and nothing else."],
    ["Inherited bias", "Patterns in the training text, good and bad, are reproduced."]];
  lim.forEach(([h, b], i) => card(s, 0.6 + (i % 2) * 6.2, 1.9 + Math.floor(i / 2) * 2.0, 5.9, 1.8, { head: h, body: b, highlight: i === 0 }));
  txt(s, "Good habits: give context, ask for sources, verify important facts.", 0.6, 6.05, 12.1, 0.4, { fontSize: 16, bold: true, color: YEL });
}
{
  const s = content("Recap", "How does a machine talk?",
    "One-minute recap of Part II. Then the one-sentence summary of the whole workshop: an LLM is a neural network, trained by gradient descent, to predict the next token.");
  const st = [["Tokens", "Text → IDs"], ["Embeddings", "IDs → vectors"], ["Attention", "Tokens talk to the past"], ["Blocks", "Communicate, compute, ×N"], ["Probabilities", "Scores → softmax"], ["Sampling", "Pick, append, repeat"]];
  st.forEach(([h, b], i) => {
    card(s, 0.6 + i * 2.06, 1.9, 1.86, 2.2, { num: String(i + 1), head: h, body: b, headSize: 15, bodySize: 13, highlight: i === 2 });
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 4.6, w: 12.1, h: 1.7, rectRadius: 0.1, fill: { color: INDIGO }, line: { type: "none" }, objectName: "big-idea" });
  txt(s, "An LLM is a neural network, trained by gradient descent, to predict the next token.", 1.0, 4.6, 11.3, 1.7, { fontSize: 26, bold: true, fontFace: THEME.headFontFace, valign: "middle", align: "center" });
}
{
  const s = content("Debate", "Let's talk",
    "Open the floor (about 15 minutes). Use the prompts if the room is quiet. The last open question of notebook T4 prepares question 1.");
  const q = ["Our model writes like Shakespeare without understanding him. Does ChatGPT understand, or only predict?",
    "Who is responsible when an AI is biased or wrong?",
    "Which skills and jobs change first, and how do we prepare?",
    "How can we use AI for studying without losing the learning?"];
  q.forEach((t, i) => card(s, 0.6 + (i % 2) * 6.2, 1.9 + Math.floor(i / 2) * 2.0, 5.9, 1.8, { num: String(i + 1), body: t, bodySize: 16, highlight: i === 0 }));
  txt(s, "Questions? Ask anything.", 0.6, 6.05, 12.1, 0.4, { fontSize: 18, bold: true, color: YEL });
}
{
  const s = pres.addSlide({ masterName: "TITLE", sectionTitle: SECTION });
  s._light = false;
  txt(s, "THANK YOU", 0.6, 1.6, 12.1, 0.4, { fontSize: 14, bold: true, color: CYAN, charSpacing: 3, align: "center" });
  txt(s, "You built a GPT from scratch", 0.6, 2.1, 12.1, 1.2, { fontSize: 48, bold: true, fontFace: THEME.headFontFace, align: "center" });
  txt(s, "Zerbita Mehdi Bidjed · Bensaad Elhacen", 0.6, 3.35, 12.1, 0.5, { fontSize: 18, color: LAV, align: "center" });
  txt(s, "Based on Andrej Karpathy, “Let's build GPT: from scratch, in code, spelled out”", 0.6, 3.9, 12.1, 0.4, { fontSize: 13, color: LAV, italic: true, align: "center" });
  s.addImage({ path: path.join(MEDIA, "image-1-2.png"), x: 5.0, y: 4.8, w: 1.2, h: 1.19, objectName: "house-of-ai-logo-end", altText: "Artificial Intelligence House logo" });
  s.addImage({ path: path.join(MEDIA, "image-1-3.png"), x: 6.9, y: 4.9, w: 1.4, h: 0.99, objectName: "umcbot-logo-end", altText: "UMC Bot logo" });
  s.addNotes("Thank the House of AI, the audience and UMC Bot. Remind everyone that the notebooks stay available.");
}

(async () => {
  fs.mkdirSync(OUT_DIR, { recursive: true });
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("wrote", OUT);
})();
