const pptxgen = require("pptxgenjs");
const { data, FONT_CN, FONT_EN, addTopRule, addPageBadge, addTitle, truncate } = require("./helpers");

const slideConfig = { type: "summary", index: 12, title: "总结：把智能终端升级成可运营系统" };

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopRule(slide, pres, theme, "SUMMARY");
  addTitle(slide, theme, slideConfig.title, "最终目标是让每次交互都能被理解、被执行、被追踪、被改进。");

  const takeaways = [
    ["一句话方案", data.solution && data.solution.one_sentence_solution],
    ["核心闭环", "语音命令 + 设备遥测 + 知识检索 + 智能体编排 + 业务执行"],
    ["落地抓手", "先做语音意图 MVP，再建设设备数据底座，最后接入异常诊断和工单协同"],
  ];

  takeaways.forEach((item, i) => {
    const y = 1.55 + i * 1.02;
    const color = i === 0 ? theme.secondary : i === 1 ? theme.accent : theme.primary;
    slide.addShape(pres.ShapeType.roundRect, {
      x: 0.82,
      y,
      w: 8.25,
      h: 0.72,
      fill: { color: i === 2 ? theme.primary : "FFFFFF" },
      line: { color: i === 2 ? theme.primary : "D6E0E4", width: 0.8 },
      radius: 0.08,
    });
    slide.addText(item[0], {
      x: 1.1,
      y: y + 0.2,
      w: 1.24,
      h: 0.18,
      fontFace: FONT_CN,
      fontSize: 8,
      bold: true,
      color: i === 2 ? theme.accent : color,
      margin: 0,
      breakLine: false,
    });
    slide.addText(truncate(item[1], 82), {
      x: 2.55,
      y: y + 0.17,
      w: 5.95,
      h: 0.26,
      fontFace: FONT_CN,
      fontSize: 8.7,
      bold: i === 0,
      color: i === 2 ? "FFFFFF" : theme.primary,
      margin: 0,
      fit: "shrink",
      breakLine: false,
    });
  });

  slide.addShape(pres.ShapeType.line, {
    x: 0.82,
    y: 4.72,
    w: 8.25,
    h: 0,
    line: { color: "D6E0E4", width: 1.2 },
  });
  slide.addText("下一步", {
    x: 0.82,
    y: 4.94,
    w: 0.7,
    h: 0.18,
    fontFace: FONT_CN,
    fontSize: 8,
    bold: true,
    color: theme.accent,
    margin: 0,
    breakLine: false,
  });
  slide.addText("用本 deck 对齐业务目标，再输出详细架构图、接口清单和阶段 MVP 验收表。", {
    x: 1.65,
    y: 4.94,
    w: 6.8,
    h: 0.18,
    fontFace: FONT_CN,
    fontSize: 8,
    color: theme.primary,
    bold: true,
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });
  addPageBadge(slide, pres, theme, 12);
  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  createSlide(pres, { primary: "0B1F33", secondary: "0E7C7B", accent: "D9822B", light: "D9E8E4", bg: "F7F8FA" });
  pres.writeFile({ fileName: "slide-12-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
