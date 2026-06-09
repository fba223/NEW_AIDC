const pptxgen = require("pptxgenjs");
const { FONT_CN, FONT_EN, addTopRule, addPageBadge, addTitle } = require("./helpers");

const slideConfig = { type: "toc", index: 2, title: "汇报路径" };

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopRule(slide, pres, theme, "AGENDA");
  addTitle(slide, theme, slideConfig.title, "从业务问题进入，再落到能力、架构、产品、路线与风险控制。");

  const agenda = [
    ["01", "为什么升级", "语音交互无法天然形成业务闭环"],
    ["02", "闭环是什么", "从用户表达、系统理解到自动执行"],
    ["03", "怎么落地", "分层架构、数据流与产品映射"],
    ["04", "如何推进", "实施路线、指标与风险治理"],
  ];

  agenda.forEach((item, i) => {
    const y = 1.62 + i * 0.82;
    slide.addText(item[0], {
      x: 0.72,
      y,
      w: 0.62,
      h: 0.34,
      fontFace: FONT_EN,
      fontSize: 16,
      bold: true,
      color: theme.accent,
      margin: 0,
      breakLine: false,
    });
    slide.addShape(pres.ShapeType.line, {
      x: 1.42,
      y: y + 0.18,
      w: 0.55,
      h: 0,
      line: { color: theme.light, width: 2 },
    });
    slide.addText(item[1], {
      x: 2.08,
      y: y - 0.02,
      w: 2.05,
      h: 0.32,
      fontFace: FONT_CN,
      fontSize: 15,
      bold: true,
      color: theme.primary,
      margin: 0,
      breakLine: false,
    });
    slide.addText(item[2], {
      x: 4.18,
      y: y + 0.03,
      w: 4.6,
      h: 0.26,
      fontFace: FONT_CN,
      fontSize: 9.2,
      color: theme.secondary,
      margin: 0,
      breakLine: false,
      fit: "shrink",
    });
  });

  slide.addShape(pres.ShapeType.rect, {
    x: 0.72,
    y: 4.75,
    w: 8.35,
    h: 0.02,
    fill: { color: "D8E4E8" },
    line: { color: "D8E4E8" },
  });
  slide.addText("目标：让智能终端不止“听得懂”，还可以在安全规则内“能执行、可追踪、可运营”。", {
    x: 0.72,
    y: 4.95,
    w: 7.95,
    h: 0.28,
    fontFace: FONT_CN,
    fontSize: 9,
    color: theme.primary,
    bold: true,
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });
  addPageBadge(slide, pres, theme, 2);
  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  createSlide(pres, { primary: "0B1F33", secondary: "0E7C7B", accent: "D9822B", light: "D9E8E4", bg: "F7F8FA" });
  pres.writeFile({ fileName: "slide-02-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
