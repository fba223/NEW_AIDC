const pptxgen = require("pptxgenjs");
const { data, FONT_CN, FONT_EN, addTopRule, addPageBadge, addTitle, truncate } = require("./helpers");

const slideConfig = { type: "content", index: 10, title: "实施路线：五阶段推进" };

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopRule(slide, pres, theme, "ROADMAP");
  addTitle(slide, theme, slideConfig.title, "先做可验证 MVP，再扩到异常诊断和业务闭环。");

  const plan = (data.solution && data.solution.implementation_plan || []).slice(0, 5);
  slide.addShape(pres.ShapeType.line, {
    x: 0.9,
    y: 2.68,
    w: 8.1,
    h: 0,
    line: { color: "CAD7DC", width: 2.1 },
  });

  plan.forEach((phase, i) => {
    const x = 0.9 + i * 1.98;
    const color = i < 2 ? theme.secondary : i === 2 ? theme.accent : theme.primary;
    slide.addShape(pres.ShapeType.ellipse, {
      x: x - 0.18,
      y: 2.5,
      w: 0.36,
      h: 0.36,
      fill: { color },
      line: { color },
    });
    slide.addText(String(i + 1), {
      x: x - 0.18,
      y: 2.56,
      w: 0.36,
      h: 0.12,
      fontFace: FONT_EN,
      fontSize: 6.8,
      bold: true,
      color: "FFFFFF",
      align: "center",
      margin: 0,
      breakLine: false,
    });
    slide.addShape(pres.ShapeType.roundRect, {
      x: x - 0.72,
      y: i % 2 === 0 ? 1.42 : 3.08,
      w: 1.44,
      h: 0.8,
      fill: { color: "FFFFFF" },
      line: { color: "D6E0E4", width: 0.8 },
      radius: 0.07,
    });
    slide.addText(truncate(phase.phase || phase.name || phase.title || phase, 18), {
      x: x - 0.58,
      y: i % 2 === 0 ? 1.58 : 3.24,
      w: 1.16,
      h: 0.3,
      fontFace: FONT_CN,
      fontSize: 7.8,
      bold: true,
      color: color,
      align: "center",
      margin: 0,
      fit: "shrink",
      breakLine: false,
    });
    slide.addShape(pres.ShapeType.line, {
      x,
      y: 2.5,
      w: 0,
      h: i % 2 === 0 ? -0.28 : 0.28,
      line: { color: "CAD7DC", width: 1 },
    });
  });

  slide.addText("推进节奏", {
    x: 0.82,
    y: 4.52,
    w: 0.82,
    h: 0.2,
    fontFace: FONT_CN,
    fontSize: 8,
    bold: true,
    color: theme.accent,
    margin: 0,
    breakLine: false,
  });
  slide.addText("每阶段都交付可演示链路、明确成功指标，并把权限、审计、异常处理纳入验收。", {
    x: 1.72,
    y: 4.52,
    w: 6.8,
    h: 0.2,
    fontFace: FONT_CN,
    fontSize: 8,
    color: theme.primary,
    bold: true,
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });
  addPageBadge(slide, pres, theme, 10);
  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  createSlide(pres, { primary: "0B1F33", secondary: "0E7C7B", accent: "D9822B", light: "D9E8E4", bg: "F7F8FA" });
  pres.writeFile({ fileName: "slide-10-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
