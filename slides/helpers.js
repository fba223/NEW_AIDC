const path = require("path");

const DATA_PATH = path.join(__dirname, "..", "artifacts", "solution.json");
const data = require(DATA_PATH);

const W = 10;
const H = 5.625;
const FONT_CN = "Microsoft YaHei";
const FONT_EN = "Arial";

function text(value, fallback = "") {
  if (value === null || value === undefined) return fallback;
  if (Array.isArray(value)) return value.filter(Boolean).join("；");
  if (typeof value === "object") {
    return value.name || value.title || value.summary || value.description || JSON.stringify(value);
  }
  return String(value);
}

function truncate(value, max = 48) {
  const s = text(value);
  return s.length > max ? `${s.slice(0, max - 1)}...` : s;
}

function pickList(value, max = 5) {
  if (!value) return [];
  const arr = Array.isArray(value) ? value : Object.values(value);
  return arr.map((item) => text(item)).filter(Boolean).slice(0, max);
}

function addTopRule(slide, pres, theme, label) {
  slide.addShape(pres.ShapeType.rect, {
    x: 0,
    y: 0,
    w: W,
    h: 0.12,
    fill: { color: theme.secondary },
    line: { color: theme.secondary },
  });
  if (label) {
    slide.addText(label, {
      x: 0.55,
      y: 0.26,
      w: 3.4,
      h: 0.22,
      fontFace: FONT_EN,
      fontSize: 7.5,
      bold: true,
      color: theme.accent,
      charSpace: 0,
      breakLine: false,
    });
  }
}

function addPageBadge(slide, pres, theme, n) {
  slide.addShape(pres.ShapeType.ellipse, {
    x: 9.3,
    y: 5.1,
    w: 0.4,
    h: 0.4,
    fill: { color: theme.accent },
    line: { color: theme.accent },
  });
  slide.addText(String(n), {
    x: 9.3,
    y: 5.1,
    w: 0.4,
    h: 0.4,
    fontSize: 11,
    fontFace: FONT_EN,
    color: "FFFFFF",
    bold: true,
    align: "center",
    valign: "mid",
    breakLine: false,
  });
}

function addTitle(slide, theme, title, subtitle) {
  slide.addText(title, {
    x: 0.55,
    y: 0.55,
    w: 8.6,
    h: 0.48,
    fontFace: FONT_CN,
    fontSize: 23,
    bold: true,
    color: theme.primary,
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });
  if (subtitle) {
    slide.addText(subtitle, {
      x: 0.57,
      y: 1.04,
      w: 8.5,
      h: 0.25,
      fontFace: FONT_CN,
      fontSize: 8.5,
      color: theme.secondary,
      margin: 0,
      breakLine: false,
      fit: "shrink",
    });
  }
}

function addBulletList(slide, items, opts = {}) {
  const {
    x,
    y,
    w,
    h,
    color,
    fontSize = 10.5,
    bulletColor,
    gap = 0.38,
    max = items.length,
  } = opts;
  items.slice(0, max).forEach((item, i) => {
    const yy = y + i * gap;
    slide.addShape("ellipse", {
      x,
      y: yy + 0.08,
      w: 0.08,
      h: 0.08,
      fill: { color: bulletColor || color },
      line: { color: bulletColor || color },
    });
    slide.addText(truncate(item, 62), {
      x: x + 0.18,
      y: yy,
      w: w - 0.18,
      h,
      fontFace: FONT_CN,
      fontSize,
      color,
      margin: 0,
      fit: "shrink",
      breakLine: false,
    });
  });
}

function addCard(slide, pres, theme, cfg) {
  const { x, y, w, h, title, body, fill = "FFFFFF", accent = theme.secondary, index } = cfg;
  slide.addShape(pres.ShapeType.roundRect, {
    x,
    y,
    w,
    h,
    fill: { color: fill, transparency: 0 },
    line: { color: "D9E2E7", width: 0.8 },
    radius: 0.08,
  });
  slide.addShape(pres.ShapeType.rect, {
    x,
    y,
    w: 0.08,
    h,
    fill: { color: accent },
    line: { color: accent },
  });
  if (index !== undefined) {
    slide.addText(String(index), {
      x: x + 0.18,
      y: y + 0.17,
      w: 0.36,
      h: 0.28,
      fontFace: FONT_EN,
      fontSize: 11,
      bold: true,
      color: accent,
      margin: 0,
      breakLine: false,
    });
  }
  slide.addText(title, {
    x: x + 0.22 + (index !== undefined ? 0.42 : 0),
    y: y + 0.14,
    w: w - 0.38 - (index !== undefined ? 0.42 : 0),
    h: 0.26,
    fontFace: FONT_CN,
    fontSize: 10.5,
    bold: true,
    color: theme.primary,
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });
  slide.addText(body, {
    x: x + 0.22,
    y: y + 0.52,
    w: w - 0.38,
    h: h - 0.62,
    fontFace: FONT_CN,
    fontSize: 7.8,
    color: theme.secondary,
    margin: 0,
    breakLine: false,
    fit: "shrink",
    valign: "top",
  });
}

function addFooterSource(slide, theme) {
  slide.addText("Source: artifacts/solution.json", {
    x: 0.55,
    y: 5.18,
    w: 3,
    h: 0.18,
    fontFace: FONT_EN,
    fontSize: 6.8,
    color: "6B7C85",
    margin: 0,
    breakLine: false,
  });
}

function splitProducts() {
  const products = Array.isArray(data.products) ? data.products : [];
  const azure = products.filter((p) => /Azure|Microsoft|Dynamics|Teams|Copilot|Fabric|Power/i.test(text(p.name || p)));
  const device = products.filter((p) => !azure.includes(p));
  return { azure, device };
}

function productName(p) {
  return text(p && (p.name || p.product || p.product_name || p));
}

function productPurpose(p) {
  return text(p && (p.role || p.purpose || p.description || p.reason || p.value || ""));
}

function addStandalone(moduleFn, fileName, pptxgen) {
  if (require.main === module.parent) return;
  if (require.main === module) {
    const pres = new pptxgen();
    pres.layout = "LAYOUT_16x9";
    const theme = {
      primary: "0B1F33",
      secondary: "0E7C7B",
      accent: "D9822B",
      light: "D9E8E4",
      bg: "F7F8FA",
    };
    moduleFn(pres, theme);
    pres.writeFile({ fileName });
  }
}

module.exports = {
  data,
  W,
  H,
  FONT_CN,
  FONT_EN,
  text,
  truncate,
  pickList,
  addTopRule,
  addPageBadge,
  addTitle,
  addBulletList,
  addCard,
  addFooterSource,
  splitProducts,
  productName,
  productPurpose,
  addStandalone,
};
