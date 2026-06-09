#!/usr/bin/env node
/* Render AIDC deck_spec.json to a deterministic PPTX deck. */

const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");

const W = 10;
const H = 5.625;
const MAX = {
  title: 72,
  body: 88,
  small: 54,
};

function parseArgs(argv) {
  const args = {};
  for (let i = 0; i < argv.length; i += 1) {
    const key = argv[i];
    if (!key.startsWith("--")) continue;
    args[key.slice(2)] = argv[i + 1];
    i += 1;
  }
  return args;
}

function asText(value, fallback = "") {
  if (value === null || value === undefined) return fallback;
  if (Array.isArray(value)) return value.filter(Boolean).map((item) => asText(item)).join("；");
  if (typeof value === "object") return value.name || value.title || value.summary || value.description || JSON.stringify(value);
  return String(value).trim();
}

function truncate(value, max = MAX.body) {
  const s = asText(value);
  return s.length > max ? `${s.slice(0, max - 1)}...` : s;
}

function points(value, max = 5) {
  if (!value) return [];
  const arr = Array.isArray(value) ? value : [value];
  return arr.map((item) => asText(item)).filter(Boolean).slice(0, max);
}

function addText(slide, value, opts) {
  slide.addText(asText(value), Object.assign({
    margin: 0,
    breakLine: false,
    fit: "shrink",
  }, opts));
}

function addTopBand(slide, pres, theme, label) {
  slide.addShape(pres.ShapeType.rect, {
    x: 0,
    y: 0,
    w: W,
    h: 0.13,
    fill: { color: theme.secondary },
    line: { color: theme.secondary },
  });
  if (label) {
    addText(slide, label, {
      x: 0.55,
      y: 0.27,
      w: 3.6,
      h: 0.2,
      fontFace: "Arial",
      fontSize: 7.5,
      bold: true,
      color: theme.accent,
    });
  }
}

function addTitle(slide, theme, title, keyMessage) {
  addText(slide, title, {
    x: 0.55,
    y: 0.56,
    w: 8.8,
    h: 0.42,
    fontFace: "Microsoft YaHei",
    fontSize: 22,
    bold: true,
    color: theme.primary,
  });
  if (keyMessage) {
    addText(slide, keyMessage, {
      x: 0.57,
      y: 1.05,
      w: 8.7,
      h: 0.34,
      fontFace: "Microsoft YaHei",
      fontSize: 8.5,
      color: theme.secondary,
    });
  }
}

function addPageBadge(slide, pres, theme, n) {
  slide.addShape(pres.ShapeType.ellipse, {
    x: 9.32,
    y: 5.08,
    w: 0.38,
    h: 0.38,
    fill: { color: theme.accent },
    line: { color: theme.accent },
  });
  addText(slide, String(n), {
    x: 9.32,
    y: 5.08,
    w: 0.38,
    h: 0.38,
    fontFace: "Arial",
    fontSize: 10,
    bold: true,
    color: "FFFFFF",
    align: "center",
    valign: "mid",
  });
}

function addFooter(slide, theme, source) {
  addText(slide, source || "Source: artifacts/deck_spec.json", {
    x: 0.55,
    y: 5.18,
    w: 4.4,
    h: 0.16,
    fontFace: "Arial",
    fontSize: 6.4,
    color: "64748B",
  });
}

function addBullets(slide, pres, items, cfg) {
  const {
    x,
    y,
    w,
    fontSize = 9.5,
    color,
    accent,
    gap = 0.37,
    max = 5,
    maxChars = MAX.body,
  } = cfg;
  points(items, max).forEach((item, index) => {
    const yy = y + index * gap;
    slide.addShape(pres.ShapeType.ellipse, {
      x,
      y: yy + 0.08,
      w: 0.08,
      h: 0.08,
      fill: { color: accent },
      line: { color: accent },
    });
    addText(slide, truncate(item, maxChars), {
      x: x + 0.18,
      y: yy,
      w: w - 0.18,
      h: 0.22,
      fontFace: "Microsoft YaHei",
      fontSize,
      color,
    });
  });
}

function addPanel(slide, pres, cfg) {
  const { x, y, w, h, fill = "FFFFFF", line = "D8E3EA", accent, title, body, titleSize = 10 } = cfg;
  slide.addShape(pres.ShapeType.roundRect, {
    x,
    y,
    w,
    h,
    rectRadius: 0.06,
    fill: { color: fill },
    line: { color: line, width: 0.6 },
  });
  if (accent) {
    slide.addShape(pres.ShapeType.rect, {
      x,
      y,
      w: 0.07,
      h,
      fill: { color: accent },
      line: { color: accent },
    });
  }
  if (title) {
    addText(slide, title, {
      x: x + 0.18,
      y: y + 0.14,
      w: w - 0.34,
      h: 0.24,
      fontFace: "Microsoft YaHei",
      fontSize: titleSize,
      bold: true,
      color: cfg.titleColor || "14213D",
    });
  }
  if (body) {
    addText(slide, body, {
      x: x + 0.18,
      y: y + 0.46,
      w: w - 0.34,
      h: h - 0.55,
      fontFace: "Microsoft YaHei",
      fontSize: cfg.bodySize || 7.5,
      color: cfg.bodyColor || "334155",
      valign: "top",
    });
  }
}

function addNotes(slide, notes) {
  if (notes && typeof slide.addNotes === "function") {
    slide.addNotes(asText(notes));
  }
}

function fitImage(meta, box) {
  const width = meta && meta.width ? Number(meta.width) : 16;
  const height = meta && meta.height ? Number(meta.height) : 9;
  const imageRatio = width / height;
  const boxRatio = box.w / box.h;
  let w = box.w;
  let h = box.h;
  if (imageRatio > boxRatio) {
    h = w / imageRatio;
  } else {
    w = h * imageRatio;
  }
  return {
    x: box.x + (box.w - w) / 2,
    y: box.y + (box.h - h) / 2,
    w,
    h,
  };
}

function renderCover(pres, spec, slideSpec, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.primary };
  slide.addShape(pres.ShapeType.rect, {
    x: 0,
    y: 0,
    w: 0.18,
    h: H,
    fill: { color: theme.accent },
    line: { color: theme.accent },
  });
  slide.addShape(pres.ShapeType.rect, {
    x: 0.55,
    y: 0.58,
    w: 1.2,
    h: 0.08,
    fill: { color: theme.accent },
    line: { color: theme.accent },
  });
  addText(slide, "AIDC WORKSHOP SOLUTION", {
    x: 0.55,
    y: 0.82,
    w: 3,
    h: 0.22,
    fontFace: "Arial",
    fontSize: 8,
    bold: true,
    color: theme.light,
  });
  addText(slide, slideSpec.title, {
    x: 0.55,
    y: 1.25,
    w: 8.4,
    h: 1.18,
    fontFace: "Microsoft YaHei",
    fontSize: 29,
    bold: true,
    color: "FFFFFF",
  });
  addText(slide, slideSpec.key_message, {
    x: 0.58,
    y: 2.56,
    w: 8.3,
    h: 0.6,
    fontFace: "Microsoft YaHei",
    fontSize: 12.5,
    color: "DDEEF0",
  });
  const meta = [
    ["受众", spec.scenario.audience],
    ["目标", spec.scenario.presentation_goal],
    ["时长", `${spec.scenario.duration_minutes || 20} 分钟`],
  ];
  meta.forEach((item, index) => {
    addPanel(slide, pres, {
      x: 0.6 + index * 3.02,
      y: 4.12,
      w: 2.75,
      h: 0.78,
      fill: "1E3656",
      line: "2D4C70",
      title: item[0],
      body: truncate(item[1], 44),
      titleColor: theme.accent,
      bodyColor: "F8FAFC",
      titleSize: 8,
      bodySize: 7.2,
    });
  });
  addNotes(slide, slideSpec.speaker_notes);
  return slide;
}

function renderDemandSummary(pres, slideSpec, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopBand(slide, pres, theme, "INPUT CARDS");
  addTitle(slide, theme, slideSpec.title, slideSpec.key_message);
  const items = (slideSpec.visual && slideSpec.visual.items) || [];
  items.slice(0, 5).forEach((item, index) => {
    const x = 0.55 + index * 1.86;
    addPanel(slide, pres, {
      x,
      y: 1.62,
      w: 1.62,
      h: 3.52,
      fill: "FFFFFF",
      accent: index === 0 ? theme.accent : theme.secondary,
      title: `${item.label || item.zone}`,
      body: points(item.card_titles, 5).map((v) => `• ${truncate(v, 24)}`).join("\n"),
      bodySize: 6.7,
      titleSize: 8.2,
    });
    addText(slide, `${item.count || 0} cards`, {
      x: x + 0.18,
      y: 4.78,
      w: 1.26,
      h: 0.18,
      fontFace: "Arial",
      fontSize: 6.2,
      bold: true,
      color: theme.secondary,
      align: "right",
    });
  });
  addFooter(slide, theme);
  addPageBadge(slide, pres, theme, slideSpec.slide_no);
  addNotes(slide, slideSpec.speaker_notes);
  return slide;
}

function renderPainGoals(pres, slideSpec, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopBand(slide, pres, theme, "PAIN & GOALS");
  addTitle(slide, theme, slideSpec.title, slideSpec.key_message);
  const pain = (slideSpec.visual && slideSpec.visual.pain_points) || [];
  const goals = (slideSpec.visual && slideSpec.visual.desired_outcomes) || [];
  addPanel(slide, pres, {
    x: 0.62,
    y: 1.55,
    w: 4.25,
    h: 3.46,
    fill: "FFFFFF",
    accent: "C2410C",
    title: "当前痛点",
    body: "",
  });
  addPanel(slide, pres, {
    x: 5.12,
    y: 1.55,
    w: 4.25,
    h: 3.46,
    fill: "FFFFFF",
    accent: theme.secondary,
    title: "转型目标",
    body: "",
  });
  addBullets(slide, pres, pain, { x: 0.88, y: 2.12, w: 3.65, fontSize: 8.2, color: "334155", accent: "C2410C", gap: 0.45, max: 5, maxChars: 52 });
  addBullets(slide, pres, goals, { x: 5.38, y: 2.12, w: 3.65, fontSize: 8.2, color: "334155", accent: theme.secondary, gap: 0.45, max: 5, maxChars: 52 });
  addFooter(slide, theme);
  addPageBadge(slide, pres, theme, slideSpec.slide_no);
  addNotes(slide, slideSpec.speaker_notes);
  return slide;
}

function renderSolutionOverview(pres, slideSpec, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopBand(slide, pres, theme, "SOLUTION OVERVIEW");
  addTitle(slide, theme, slideSpec.title, slideSpec.key_message);
  const items = (slideSpec.visual && slideSpec.visual.items) || [];
  items.slice(0, 5).forEach((item, index) => {
    const x = 0.55 + index * 1.86;
    slide.addShape(pres.ShapeType.roundRect, {
      x,
      y: 1.78,
      w: 1.5,
      h: 1.1,
      rectRadius: 0.08,
      fill: { color: index === 0 ? theme.light : "FFFFFF" },
      line: { color: "C8D7DD", width: 0.6 },
    });
    addText(slide, String(index + 1).padStart(2, "0"), {
      x: x + 0.12,
      y: 1.92,
      w: 0.36,
      h: 0.26,
      fontFace: "Arial",
      fontSize: 11,
      bold: true,
      color: theme.accent,
    });
    addText(slide, item.label || item.zone, {
      x: x + 0.52,
      y: 1.94,
      w: 0.85,
      h: 0.24,
      fontFace: "Microsoft YaHei",
      fontSize: 8.2,
      bold: true,
      color: theme.primary,
    });
    addText(slide, truncate(item.purpose || points(item.card_titles, 1)[0], 44), {
      x: x + 0.14,
      y: 2.28,
      w: 1.2,
      h: 0.42,
      fontFace: "Microsoft YaHei",
      fontSize: 6.4,
      color: "334155",
      valign: "top",
    });
    if (index < 4) {
      slide.addShape(pres.ShapeType.line, {
        x: x + 1.52,
        y: 2.33,
        w: 0.3,
        h: 0,
        line: { color: theme.secondary, width: 1.2, beginArrowType: "none", endArrowType: "triangle" },
      });
    }
  });
  addPanel(slide, pres, {
    x: 0.75,
    y: 3.35,
    w: 8.5,
    h: 1.15,
    fill: "FFFFFF",
    accent: theme.secondary,
    title: "核心能力",
    body: points(slideSpec.content_points, 5).map((item) => `• ${truncate(item, 58)}`).join("\n"),
    bodySize: 7.1,
  });
  addFooter(slide, theme);
  addPageBadge(slide, pres, theme, slideSpec.slide_no);
  addNotes(slide, slideSpec.speaker_notes);
  return slide;
}

function renderProductMapping(pres, slideSpec, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopBand(slide, pres, theme, "PRODUCT MAPPING");
  addTitle(slide, theme, slideSpec.title, slideSpec.key_message);
  const items = ((slideSpec.visual && slideSpec.visual.items) || []).slice(0, 6);
  items.forEach((item, index) => {
    const col = index % 3;
    const row = Math.floor(index / 3);
    const x = 0.62 + col * 3.08;
    const y = 1.55 + row * 1.72;
    addPanel(slide, pres, {
      x,
      y,
      w: 2.78,
      h: 1.42,
      fill: "FFFFFF",
      accent: index < 3 ? theme.secondary : theme.accent,
      title: item.label,
      body: points(item.products, 5).map((p) => truncate(p, 24)).join("\n"),
      bodySize: 6.8,
      titleSize: 8.5,
    });
  });
  addText(slide, "产品覆盖清单保存在 deck_spec.coverage.product_names；页面只展示高频职责分层，避免过载。", {
    x: 0.75,
    y: 4.98,
    w: 8.2,
    h: 0.22,
    fontFace: "Microsoft YaHei",
    fontSize: 7,
    color: "64748B",
  });
  addFooter(slide, theme);
  addPageBadge(slide, pres, theme, slideSpec.slide_no);
  addNotes(slide, slideSpec.speaker_notes);
  return slide;
}

function renderArchitecture(pres, spec, slideSpec, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopBand(slide, pres, theme, "ARCHITECTURE");
  addTitle(slide, theme, slideSpec.title, slideSpec.key_message);
  const box = { x: 0.64, y: 1.45, w: 8.72, h: 3.58 };
  slide.addShape(pres.ShapeType.rect, {
    x: box.x,
    y: box.y,
    w: box.w,
    h: box.h,
    fill: { color: "FFFFFF" },
    line: { color: "C8D7DD", width: 0.6 },
  });
  const imagePath = slideSpec.visual && slideSpec.visual.image_path;
  if (imagePath && fs.existsSync(imagePath)) {
    const fit = fitImage(spec.assets && spec.assets.architecture_image, box);
    slide.addImage({ path: imagePath, x: fit.x, y: fit.y, w: fit.w, h: fit.h });
  } else {
    addText(slide, "architecture.png missing", {
      x: box.x,
      y: box.y + 1.5,
      w: box.w,
      h: 0.4,
      fontFace: "Arial",
      fontSize: 18,
      bold: true,
      color: "C2410C",
      align: "center",
    });
  }
  addFooter(slide, theme);
  addPageBadge(slide, pres, theme, slideSpec.slide_no);
  addNotes(slide, slideSpec.speaker_notes);
  return slide;
}

function renderRoadmap(pres, slideSpec, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopBand(slide, pres, theme, "IMPLEMENTATION ROADMAP");
  addTitle(slide, theme, slideSpec.title, slideSpec.key_message);
  const items = ((slideSpec.visual && slideSpec.visual.items) || []).slice(0, 5);
  slide.addShape(pres.ShapeType.line, {
    x: 0.9,
    y: 3.1,
    w: 8.15,
    h: 0,
    line: { color: theme.secondary, width: 1.4 },
  });
  items.forEach((item, index) => {
    const x = 0.72 + index * 1.85;
    slide.addShape(pres.ShapeType.ellipse, {
      x: x + 0.58,
      y: 2.92,
      w: 0.32,
      h: 0.32,
      fill: { color: theme.accent },
      line: { color: theme.accent },
    });
    addPanel(slide, pres, {
      x,
      y: index % 2 === 0 ? 1.58 : 3.45,
      w: 1.55,
      h: 1.06,
      fill: "FFFFFF",
      accent: theme.secondary,
      title: truncate(item.name || `阶段 ${index + 1}`, 18),
      body: truncate(item.objective, 44),
      bodySize: 6.2,
      titleSize: 7.2,
    });
  });
  addFooter(slide, theme);
  addPageBadge(slide, pres, theme, slideSpec.slide_no);
  addNotes(slide, slideSpec.speaker_notes);
  return slide;
}

function renderSummary(pres, slideSpec, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.primary };
  slide.addShape(pres.ShapeType.rect, {
    x: 0,
    y: 0,
    w: W,
    h: 0.13,
    fill: { color: theme.accent },
    line: { color: theme.accent },
  });
  addText(slide, slideSpec.title, {
    x: 0.62,
    y: 0.68,
    w: 8.4,
    h: 0.48,
    fontFace: "Microsoft YaHei",
    fontSize: 24,
    bold: true,
    color: "FFFFFF",
  });
  addText(slide, slideSpec.key_message, {
    x: 0.64,
    y: 1.22,
    w: 8.1,
    h: 0.42,
    fontFace: "Microsoft YaHei",
    fontSize: 10.5,
    color: "DDEEF0",
  });
  const metrics = points(slideSpec.visual && slideSpec.visual.metrics, 4);
  metrics.forEach((item, index) => {
    addPanel(slide, pres, {
      x: 0.68 + index * 2.22,
      y: 2.1,
      w: 1.9,
      h: 1.08,
      fill: "1E3656",
      line: "2D4C70",
      title: `价值 ${index + 1}`,
      body: truncate(item, 44),
      titleColor: theme.accent,
      bodyColor: "F8FAFC",
      titleSize: 7.3,
      bodySize: 6.7,
    });
  });
  addText(slide, "下一步", {
    x: 0.7,
    y: 3.72,
    w: 1.3,
    h: 0.24,
    fontFace: "Microsoft YaHei",
    fontSize: 11,
    bold: true,
    color: theme.accent,
  });
  addBullets(slide, pres, slideSpec.visual && slideSpec.visual.next_steps, {
    x: 0.75,
    y: 4.08,
    w: 8.3,
    fontSize: 8.2,
    color: "F8FAFC",
    accent: theme.accent,
    gap: 0.34,
    max: 4,
    maxChars: 72,
  });
  addNotes(slide, slideSpec.speaker_notes);
  return slide;
}

function renderSlide(pres, spec, slideSpec, theme) {
  switch (slideSpec.type) {
    case "cover":
      return renderCover(pres, spec, slideSpec, theme);
    case "demand_summary":
      return renderDemandSummary(pres, slideSpec, theme);
    case "pain_goals":
      return renderPainGoals(pres, slideSpec, theme);
    case "solution_overview":
      return renderSolutionOverview(pres, slideSpec, theme);
    case "product_mapping":
      return renderProductMapping(pres, slideSpec, theme);
    case "architecture":
      return renderArchitecture(pres, spec, slideSpec, theme);
    case "roadmap":
      return renderRoadmap(pres, slideSpec, theme);
    case "summary_next_steps":
      return renderSummary(pres, slideSpec, theme);
    default:
      return renderSolutionOverview(pres, slideSpec, theme);
  }
}

function writeOutline(spec, outlinePath) {
  const lines = [];
  lines.push("# Deck Outline");
  lines.push("");
  lines.push(`主题：${spec.scenario.title || spec.slides[0].title}`);
  lines.push("");
  lines.push("默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。");
  lines.push("");
  spec.slides.forEach((slide) => {
    lines.push(`## ${slide.slide_no}. ${slide.title}`);
    lines.push(`- Key message: ${slide.key_message}`);
    points(slide.content_points, 6).forEach((point) => lines.push(`- ${point}`));
    if (slide.visual && slide.visual.type === "architecture_image") {
      lines.push(`- Visual: ${slide.visual.image_path}`);
    } else if (slide.visual && slide.visual.type) {
      lines.push(`- Visual: ${slide.visual.type}`);
    }
    lines.push("");
  });
  fs.writeFileSync(outlinePath, `${lines.join("\n")}\n`, "utf8");
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (!args["deck-spec"]) {
    throw new Error("Missing --deck-spec");
  }
  const deckSpecPath = path.resolve(args["deck-spec"]);
  const outputPath = path.resolve(args.output || path.join(path.dirname(deckSpecPath), "deck.pptx"));
  const outlinePath = path.resolve(args.outline || path.join(path.dirname(deckSpecPath), "deck_outline.md"));
  const spec = JSON.parse(fs.readFileSync(deckSpecPath, "utf8"));
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.author = "Codex";
  pres.subject = "AIDC workshop solution deck";
  pres.title = spec.scenario.title || (spec.slides[0] && spec.slides[0].title) || "AIDC deck";
  pres.company = "AIDC Workshop";
  pres.lang = spec.deck.language || "zh-CN";
  pres.theme = {
    headFontFace: (spec.deck.fonts && spec.deck.fonts.zh) || "Microsoft YaHei",
    bodyFontFace: (spec.deck.fonts && spec.deck.fonts.zh) || "Microsoft YaHei",
    lang: spec.deck.language || "zh-CN",
  };
  const theme = Object.assign({
    primary: "14213D",
    secondary: "0F766E",
    accent: "F59E0B",
    light: "E0F2F1",
    bg: "F8FAFC",
  }, spec.deck.theme || {});
  spec.slides.forEach((slideSpec) => renderSlide(pres, spec, slideSpec, theme));
  fs.mkdirSync(path.dirname(outputPath), { recursive: true });
  await pres.writeFile({ fileName: outputPath });
  writeOutline(spec, outlinePath);
  console.log(`deck written: ${outputPath}`);
  console.log(`outline written: ${outlinePath}`);
}

main().catch((error) => {
  console.error(error.stack || error.message);
  process.exit(1);
});
