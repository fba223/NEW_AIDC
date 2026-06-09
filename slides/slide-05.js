const pptxgen = require("pptxgenjs");
const { data, FONT_CN, FONT_EN, addTopRule, addPageBadge, addTitle, pickList, truncate } = require("./helpers");

const slideConfig = { type: "content", index: 5, title: "能力地图：七类能力协同" };

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopRule(slide, pres, theme, "CAPABILITY MAP");
  addTitle(slide, theme, slideConfig.title, "从输入、数据、理解、编排到执行，每一段都有明确能力边界。");

  const caps = pickList(data.solution && data.solution.key_capabilities, 7);
  const coords = [
    [0.72, 1.58],
    [3.35, 1.28],
    [6.02, 1.58],
    [1.12, 3.1],
    [3.72, 3.42],
    [6.45, 3.1],
    [4.72, 2.32],
  ];

  caps.forEach((cap, i) => {
    const [x, y] = coords[i];
    const hot = i === 6;
    slide.addShape(pres.ShapeType.roundRect, {
      x,
      y,
      w: hot ? 1.88 : 2.08,
      h: 0.72,
      fill: { color: hot ? theme.primary : "FFFFFF" },
      line: { color: hot ? theme.primary : "D5E0E4", width: 0.8 },
      radius: 0.08,
    });
    slide.addText(String(i + 1).padStart(2, "0"), {
      x: x + 0.16,
      y: y + 0.17,
      w: 0.34,
      h: 0.22,
      fontFace: FONT_EN,
      fontSize: 8.2,
      bold: true,
      color: hot ? theme.accent : theme.secondary,
      margin: 0,
      breakLine: false,
    });
    slide.addText(truncate(cap, hot ? 22 : 26), {
      x: x + 0.54,
      y: y + 0.15,
      w: (hot ? 1.22 : 1.44),
      h: 0.32,
      fontFace: FONT_CN,
      fontSize: 8.4,
      bold: true,
      color: hot ? "FFFFFF" : theme.primary,
      margin: 0,
      fit: "shrink",
      breakLine: false,
      valign: "mid",
    });
  });

  [
    [2.8, 1.74, 0.48, 0.38],
    [5.42, 1.74, 0.45, 0.38],
    [2.46, 3.34, 0.95, -0.48],
    [5.58, 3.34, -0.02, -0.48],
  ].forEach((line) => {
    slide.addShape(pres.ShapeType.line, {
      x: line[0],
      y: line[1],
      w: line[2],
      h: line[3],
      line: { color: "B8C9CE", width: 1.1, beginArrowType: "none", endArrowType: "triangle" },
    });
  });

  slide.addShape(pres.ShapeType.rect, {
    x: 0.72,
    y: 4.78,
    w: 8.35,
    h: 0.02,
    fill: { color: "D6E0E4" },
    line: { color: "D6E0E4" },
  });
  slide.addText("核心判断：能力不是堆产品，而是让每个交互都留下状态、依据、动作和结果。", {
    x: 0.72,
    y: 4.98,
    w: 7.85,
    h: 0.24,
    fontFace: FONT_CN,
    fontSize: 8.5,
    color: theme.primary,
    bold: true,
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });
  addPageBadge(slide, pres, theme, 5);
  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  createSlide(pres, { primary: "0B1F33", secondary: "0E7C7B", accent: "D9822B", light: "D9E8E4", bg: "F7F8FA" });
  pres.writeFile({ fileName: "slide-05-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
