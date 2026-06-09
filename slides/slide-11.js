const pptxgen = require("pptxgenjs");
const { data, FONT_CN, FONT_EN, addTopRule, addPageBadge, addTitle, truncate } = require("./helpers");

const slideConfig = { type: "content", index: 11, title: "成功指标与风险控制" };

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopRule(slide, pres, theme, "METRICS & RISKS");
  addTitle(slide, theme, slideConfig.title, "指标证明价值，风险定义边界。");

  const metrics = (data.solution && data.solution.success_metrics || []).slice(0, 7);
  const risks = (data.risks || []).slice(0, 6);

  slide.addText("成功指标", {
    x: 0.76,
    y: 1.46,
    w: 1.5,
    h: 0.26,
    fontFace: FONT_CN,
    fontSize: 13,
    bold: true,
    color: theme.secondary,
    margin: 0,
    breakLine: false,
  });
  metrics.forEach((m, i) => {
    const y = 1.9 + i * 0.35;
    slide.addShape(pres.ShapeType.rect, {
      x: 0.82,
      y: y + 0.07,
      w: 0.1,
      h: 0.1,
      fill: { color: theme.secondary },
      line: { color: theme.secondary },
    });
    slide.addText(truncate(m.metric || m.name || m.title || m, 34), {
      x: 1.04,
      y,
      w: 3.1,
      h: 0.18,
      fontFace: FONT_CN,
      fontSize: 7.8,
      color: theme.primary,
      margin: 0,
      breakLine: false,
      fit: "shrink",
    });
  });

  slide.addShape(pres.ShapeType.rect, {
    x: 4.72,
    y: 1.35,
    w: 0.02,
    h: 3.7,
    fill: { color: "D6E0E4" },
    line: { color: "D6E0E4" },
  });
  slide.addText("风险与控制点", {
    x: 5.08,
    y: 1.46,
    w: 1.9,
    h: 0.26,
    fontFace: FONT_CN,
    fontSize: 13,
    bold: true,
    color: theme.accent,
    margin: 0,
    breakLine: false,
  });
  risks.forEach((r, i) => {
    const y = 1.9 + i * 0.4;
    slide.addText(`R${i + 1}`, {
      x: 5.12,
      y,
      w: 0.34,
      h: 0.18,
      fontFace: FONT_EN,
      fontSize: 7.2,
      bold: true,
      color: theme.accent,
      margin: 0,
      breakLine: false,
    });
    slide.addText(truncate(r.risk || r.title || r.name || r, 45), {
      x: 5.55,
      y,
      w: 3.26,
      h: 0.18,
      fontFace: FONT_CN,
      fontSize: 7.6,
      color: theme.primary,
      margin: 0,
      breakLine: false,
      fit: "shrink",
    });
  });

  slide.addShape(pres.ShapeType.roundRect, {
    x: 0.76,
    y: 4.66,
    w: 8.22,
    h: 0.38,
    fill: { color: theme.primary },
    line: { color: theme.primary },
    radius: 0.06,
  });
  slide.addText("验收建议：把“自动动作越权”“错误意图触发动作”“工单链路断点”作为优先压测场景。", {
    x: 0.98,
    y: 4.78,
    w: 7.72,
    h: 0.14,
    fontFace: FONT_CN,
    fontSize: 7.8,
    color: "FFFFFF",
    bold: true,
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });
  addPageBadge(slide, pres, theme, 11);
  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  createSlide(pres, { primary: "0B1F33", secondary: "0E7C7B", accent: "D9822B", light: "D9E8E4", bg: "F7F8FA" });
  pres.writeFile({ fileName: "slide-11-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
