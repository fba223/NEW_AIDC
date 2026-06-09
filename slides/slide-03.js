const pptxgen = require("pptxgenjs");
const { data, FONT_CN, FONT_EN, addTopRule, addPageBadge, addTitle, pickList, truncate } = require("./helpers");

const slideConfig = { type: "content", index: 3, title: "业务痛点：会听，不等于会办" };

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopRule(slide, pres, theme, "PAIN POINTS");
  addTitle(slide, theme, slideConfig.title, "终端升级的关键，不是单点识别率，而是跨系统闭环能力。");

  const pains = pickList(data.context && data.context.pain_points, 4);
  pains.forEach((pain, i) => {
    const x = 0.68 + (i % 2) * 4.55;
    const y = 1.55 + Math.floor(i / 2) * 1.45;
    slide.addShape(pres.ShapeType.roundRect, {
      x,
      y,
      w: 3.92,
      h: 1.08,
      fill: { color: "FFFFFF" },
      line: { color: "D6E0E4", width: 0.8 },
      radius: 0.07,
    });
    slide.addShape(pres.ShapeType.rect, {
      x,
      y,
      w: 0.1,
      h: 1.08,
      fill: { color: i % 2 === 0 ? theme.secondary : theme.accent },
      line: { color: i % 2 === 0 ? theme.secondary : theme.accent },
    });
    slide.addText(`0${i + 1}`, {
      x: x + 0.26,
      y: y + 0.18,
      w: 0.42,
      h: 0.22,
      fontFace: FONT_EN,
      fontSize: 9,
      bold: true,
      color: i % 2 === 0 ? theme.secondary : theme.accent,
      margin: 0,
      breakLine: false,
    });
    slide.addText(truncate(pain, 62), {
      x: x + 0.82,
      y: y + 0.16,
      w: 2.95,
      h: 0.72,
      fontFace: FONT_CN,
      fontSize: 9.2,
      color: theme.primary,
      margin: 0,
      fit: "shrink",
      breakLine: false,
      valign: "top",
    });
  });

  slide.addShape(pres.ShapeType.rect, {
    x: 0.68,
    y: 4.37,
    w: 8.45,
    h: 0.56,
    fill: { color: theme.light, transparency: 10 },
    line: { color: theme.light },
  });
  slide.addText("判断标准", {
    x: 0.92,
    y: 4.53,
    w: 0.85,
    h: 0.22,
    fontFace: FONT_CN,
    fontSize: 8,
    bold: true,
    color: theme.secondary,
    margin: 0,
    breakLine: false,
  });
  slide.addText("用户意图、设备状态、业务规则、执行动作、告警工单必须进入同一条可观测链路。", {
    x: 1.9,
    y: 4.52,
    w: 6.65,
    h: 0.24,
    fontFace: FONT_CN,
    fontSize: 8.4,
    color: theme.primary,
    bold: true,
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });
  addPageBadge(slide, pres, theme, 3);
  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  createSlide(pres, { primary: "0B1F33", secondary: "0E7C7B", accent: "D9822B", light: "D9E8E4", bg: "F7F8FA" });
  pres.writeFile({ fileName: "slide-03-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
