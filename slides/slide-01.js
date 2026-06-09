const pptxgen = require("pptxgenjs");
const { data, FONT_CN, FONT_EN, text, truncate } = require("./helpers");

const slideConfig = {
  type: "cover",
  index: 1,
  title: data.title || "智能终端闭环升级方案",
};

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };

  slide.addShape(pres.ShapeType.rect, {
    x: 0,
    y: 0,
    w: 10,
    h: 5.625,
    fill: { color: theme.bg },
    line: { color: theme.bg },
  });
  slide.addShape(pres.ShapeType.rect, {
    x: 0,
    y: 0,
    w: 0.22,
    h: 5.625,
    fill: { color: theme.secondary },
    line: { color: theme.secondary },
  });
  slide.addShape(pres.ShapeType.rect, {
    x: 0.22,
    y: 0,
    w: 0.08,
    h: 5.625,
    fill: { color: theme.accent },
    line: { color: theme.accent },
  });
  slide.addShape(pres.ShapeType.arc, {
    x: 6.9,
    y: -0.5,
    w: 2.9,
    h: 2.9,
    line: { color: theme.light, width: 7, transparency: 8 },
    adjustPoint: 0.18,
  });
  slide.addShape(pres.ShapeType.arc, {
    x: 7.35,
    y: 0.02,
    w: 2,
    h: 2,
    line: { color: theme.accent, width: 4, transparency: 15 },
    adjustPoint: 0.25,
  });

  slide.addText("WORKSHOP SOLUTION DECK", {
    x: 0.78,
    y: 0.72,
    w: 4.2,
    h: 0.22,
    fontFace: FONT_EN,
    fontSize: 8,
    bold: true,
    color: theme.accent,
    margin: 0,
    breakLine: false,
  });
  slide.addText(slideConfig.title, {
    x: 0.78,
    y: 1.28,
    w: 7.55,
    h: 1.18,
    fontFace: FONT_CN,
    fontSize: 31,
    bold: true,
    color: theme.primary,
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });
  slide.addText(truncate(data.summary, 94), {
    x: 0.8,
    y: 2.62,
    w: 7.85,
    h: 0.58,
    fontFace: FONT_CN,
    fontSize: 11.5,
    color: theme.secondary,
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });

  const meta = [
    ["行业", text(data.context && data.context.industry)],
    ["场景", text(data.context && data.context.scenario)],
    ["目标", text(data.context && data.context.workshop_goal)],
  ];
  meta.forEach((row, i) => {
    const y = 3.72 + i * 0.38;
    slide.addText(row[0], {
      x: 0.82,
      y,
      w: 0.56,
      h: 0.22,
      fontFace: FONT_CN,
      fontSize: 8,
      bold: true,
      color: theme.accent,
      margin: 0,
      breakLine: false,
    });
    slide.addText(truncate(row[1], 56), {
      x: 1.45,
      y,
      w: 6.5,
      h: 0.22,
      fontFace: FONT_CN,
      fontSize: 8,
      color: theme.primary,
      margin: 0,
      fit: "shrink",
      breakLine: false,
    });
  });
  slide.addText("Generated from artifacts/solution.json", {
    x: 0.8,
    y: 5.04,
    w: 3.4,
    h: 0.2,
    fontFace: FONT_EN,
    fontSize: 7,
    color: "6B7C85",
    margin: 0,
    breakLine: false,
  });
  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  createSlide(pres, { primary: "0B1F33", secondary: "0E7C7B", accent: "D9822B", light: "D9E8E4", bg: "F7F8FA" });
  pres.writeFile({ fileName: "slide-01-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
