const pptxgen = require("pptxgenjs");
const { data, FONT_CN, FONT_EN, addTopRule, addPageBadge, addTitle, truncate } = require("./helpers");

const slideConfig = { type: "content", index: 6, title: "分层架构：从终端到业务闭环" };

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopRule(slide, pres, theme, "REFERENCE ARCHITECTURE");
  addTitle(slide, theme, slideConfig.title, "五层架构把交互、接入、数据、AI、执行业务拆清楚。");

  const layers = (data.architecture && data.architecture.layers) || [];
  const palette = [theme.secondary, "397367", theme.primary, "7A6C4F", theme.accent];
  layers.slice(0, 5).forEach((layer, i) => {
    const y = 1.34 + i * 0.78;
    const color = palette[i];
    slide.addShape(pres.ShapeType.rect, {
      x: 0.78,
      y,
      w: 8.35,
      h: 0.55,
      fill: { color: i === 2 ? "FFFFFF" : color, transparency: i === 2 ? 0 : 4 },
      line: { color: i === 2 ? "C9D6DA" : color, width: 0.8 },
    });
    slide.addText(`L${i + 1}`, {
      x: 0.98,
      y: y + 0.15,
      w: 0.35,
      h: 0.18,
      fontFace: FONT_EN,
      fontSize: 7.8,
      bold: true,
      color: i === 2 ? theme.accent : "FFFFFF",
      margin: 0,
      breakLine: false,
    });
    slide.addText(truncate(layer.name || layer.title || layer, 28), {
      x: 1.48,
      y: y + 0.11,
      w: 2.15,
      h: 0.24,
      fontFace: FONT_CN,
      fontSize: 10,
      bold: true,
      color: i === 2 ? theme.primary : "FFFFFF",
      margin: 0,
      fit: "shrink",
      breakLine: false,
    });
    const desc = layer.description || layer.responsibility || layer.components || layer.products || "";
    slide.addText(truncate(desc, 74), {
      x: 3.88,
      y: y + 0.13,
      w: 4.65,
      h: 0.22,
      fontFace: FONT_CN,
      fontSize: 7.4,
      color: i === 2 ? theme.secondary : "FFFFFF",
      margin: 0,
      fit: "shrink",
      breakLine: false,
    });
  });

  slide.addShape(pres.ShapeType.rightArrow, {
    x: 8.12,
    y: 1.18,
    w: 0.8,
    h: 4.15,
    rotate: 90,
    fill: { color: theme.light, transparency: 16 },
    line: { color: theme.light, transparency: 16 },
  });
  slide.addText("数据、决策、动作\n持续回流", {
    x: 8.1,
    y: 2.52,
    w: 0.88,
    h: 0.55,
    fontFace: FONT_CN,
    fontSize: 7.6,
    color: theme.secondary,
    bold: true,
    align: "center",
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });
  addPageBadge(slide, pres, theme, 6);
  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  createSlide(pres, { primary: "0B1F33", secondary: "0E7C7B", accent: "D9822B", light: "D9E8E4", bg: "F7F8FA" });
  pres.writeFile({ fileName: "slide-06-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
