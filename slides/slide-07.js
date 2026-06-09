const pptxgen = require("pptxgenjs");
const { data, FONT_CN, FONT_EN, addTopRule, addPageBadge, addTitle, truncate } = require("./helpers");

const slideConfig = { type: "content", index: 7, title: "关键数据流：两条链路跑通闭环" };

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopRule(slide, pres, theme, "DATA FLOWS");
  addTitle(slide, theme, slideConfig.title, "语音意图链路负责理解，设备事件链路负责状态和动作。");

  const flows = ((data.architecture && data.architecture.data_flows) || []).slice(0, 6);
  const left = flows.slice(0, 3);
  const right = flows.slice(3, 6);

  function lane(x, title, items, color) {
    slide.addShape(pres.ShapeType.roundRect, {
      x,
      y: 1.38,
      w: 4.05,
      h: 3.88,
      fill: { color: "FFFFFF" },
      line: { color: "D6E0E4", width: 0.8 },
      radius: 0.08,
    });
    slide.addText(title, {
      x: x + 0.22,
      y: 1.58,
      w: 3.45,
      h: 0.28,
      fontFace: FONT_CN,
      fontSize: 13,
      bold: true,
      color,
      margin: 0,
      breakLine: false,
    });
    items.forEach((flow, i) => {
      const y = 2.1 + i * 0.82;
      slide.addShape(pres.ShapeType.ellipse, {
        x: x + 0.28,
        y: y + 0.03,
        w: 0.33,
        h: 0.33,
        fill: { color },
        line: { color },
      });
      slide.addText(String(i + 1), {
        x: x + 0.28,
        y: y + 0.085,
        w: 0.33,
        h: 0.13,
        fontFace: FONT_EN,
        fontSize: 6.8,
        bold: true,
        color: "FFFFFF",
        align: "center",
        margin: 0,
        breakLine: false,
      });
      slide.addText(truncate(flow.name || flow.title || flow, 34), {
        x: x + 0.78,
        y: y,
        w: 2.95,
        h: 0.2,
        fontFace: FONT_CN,
        fontSize: 9,
        bold: true,
        color: theme.primary,
        margin: 0,
        breakLine: false,
        fit: "shrink",
      });
      slide.addText(truncate(flow.description || flow.steps || flow.value || "", 54), {
        x: x + 0.78,
        y: y + 0.26,
        w: 2.95,
        h: 0.18,
        fontFace: FONT_CN,
        fontSize: 6.8,
        color: theme.secondary,
        margin: 0,
        breakLine: false,
        fit: "shrink",
      });
    });
  }

  lane(0.68, "理解链路", left, theme.secondary);
  lane(5.08, "执行链路", right, theme.accent);

  slide.addShape(pres.ShapeType.line, {
    x: 4.78,
    y: 3.24,
    w: 0.32,
    h: 0,
    line: { color: theme.primary, width: 1.2, endArrowType: "triangle" },
  });
  slide.addText("共享上下文", {
    x: 4.35,
    y: 3.42,
    w: 0.9,
    h: 0.18,
    fontFace: FONT_CN,
    fontSize: 6.8,
    color: theme.primary,
    bold: true,
    align: "center",
    margin: 0,
    breakLine: false,
  });

  addPageBadge(slide, pres, theme, 7);
  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  createSlide(pres, { primary: "0B1F33", secondary: "0E7C7B", accent: "D9822B", light: "D9E8E4", bg: "F7F8FA" });
  pres.writeFile({ fileName: "slide-07-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
