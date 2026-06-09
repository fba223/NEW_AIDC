const pptxgen = require("pptxgenjs");
const { data, FONT_CN, FONT_EN, addTopRule, addPageBadge, addTitle, truncate } = require("./helpers");

const slideConfig = { type: "content", index: 4, title: "目标闭环：从表达，到理解，再到执行" };

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopRule(slide, pres, theme, "TARGET LOOP");
  addTitle(slide, theme, slideConfig.title, "闭环不是一个 AI 组件，而是一条端到端业务链。");

  const steps = [
    ["用户表达", "语音命令、自然语言问题、使用意图"],
    ["系统理解", "语音识别、意图分类、知识检索、设备上下文"],
    ["自动回答", "结合知识库与设备状态，给出可解释结果"],
    ["安全执行", "在规则、权限和审计约束内触发控制动作"],
    ["运营闭环", "告警、工单、团队协作和统一运维回流"],
  ];

  steps.forEach((step, i) => {
    const x = 0.62 + i * 1.82;
    const y = 2.18;
    slide.addShape(pres.ShapeType.roundRect, {
      x,
      y,
      w: 1.36,
      h: 0.82,
      fill: { color: i === 3 ? theme.accent : "FFFFFF" },
      line: { color: i === 3 ? theme.accent : "C9D6DA", width: 0.9 },
      radius: 0.09,
    });
    slide.addText(step[0], {
      x: x + 0.12,
      y: y + 0.14,
      w: 1.12,
      h: 0.22,
      fontFace: FONT_CN,
      fontSize: 10.5,
      bold: true,
      color: i === 3 ? "FFFFFF" : theme.primary,
      align: "center",
      margin: 0,
      breakLine: false,
    });
    slide.addText(step[1], {
      x: x + 0.12,
      y: y + 0.42,
      w: 1.12,
      h: 0.27,
      fontFace: FONT_CN,
      fontSize: 6.2,
      color: i === 3 ? "FFFFFF" : theme.secondary,
      align: "center",
      margin: 0,
      fit: "shrink",
      breakLine: false,
    });
    if (i < steps.length - 1) {
      slide.addShape(pres.ShapeType.chevron, {
        x: x + 1.42,
        y: y + 0.27,
        w: 0.42,
        h: 0.28,
        fill: { color: theme.light },
        line: { color: theme.light },
      });
    }
  });

  slide.addShape(pres.ShapeType.arc, {
    x: 2.05,
    y: 3.1,
    w: 5.4,
    h: 1.28,
    line: { color: theme.secondary, width: 2.2, beginArrowType: "none", endArrowType: "triangle" },
    adjustPoint: 0.28,
  });
  slide.addText("设备状态、执行结果、工单处理结果持续回流，提升下一次理解和决策质量", {
    x: 2.15,
    y: 4.28,
    w: 5.28,
    h: 0.28,
    fontFace: FONT_CN,
    fontSize: 8.2,
    color: theme.secondary,
    bold: true,
    align: "center",
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });

  slide.addText(truncate(data.solution && data.solution.one_sentence_solution, 118), {
    x: 0.78,
    y: 1.46,
    w: 8.35,
    h: 0.35,
    fontFace: FONT_CN,
    fontSize: 9.6,
    color: theme.primary,
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });

  addPageBadge(slide, pres, theme, 4);
  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  createSlide(pres, { primary: "0B1F33", secondary: "0E7C7B", accent: "D9822B", light: "D9E8E4", bg: "F7F8FA" });
  pres.writeFile({ fileName: "slide-04-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
