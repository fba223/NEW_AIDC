const pptxgen = require("pptxgenjs");
const { data, FONT_CN, FONT_EN, addTopRule, addPageBadge, addTitle, truncate } = require("./helpers");

const slideConfig = { type: "content", index: 9, title: "集成视图：四类接口优先打通" };

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopRule(slide, pres, theme, "INTEGRATION VIEW");
  addTitle(slide, theme, slideConfig.title, "先把高价值、强依赖接口打通，再扩展更多场景。");

  const integrations = (data.architecture && data.architecture.integrations || []).slice(0, 4);
  const centers = [
    [1.65, 2.15],
    [3.95, 3.28],
    [6.2, 2.15],
    [8.1, 3.28],
  ];
  slide.addShape(pres.ShapeType.roundRect, {
    x: 4.22,
    y: 2.25,
    w: 1.65,
    h: 0.86,
    fill: { color: theme.primary },
    line: { color: theme.primary },
    radius: 0.08,
  });
  slide.addText("闭环编排\n中枢", {
    x: 4.4,
    y: 2.42,
    w: 1.28,
    h: 0.36,
    fontFace: FONT_CN,
    fontSize: 11,
    color: "FFFFFF",
    bold: true,
    align: "center",
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });

  integrations.forEach((item, i) => {
    const [x, y] = centers[i];
    const color = i % 2 === 0 ? theme.secondary : theme.accent;
    slide.addShape(pres.ShapeType.roundRect, {
      x: x - 1.05,
      y: y - 0.36,
      w: 2.1,
      h: 0.72,
      fill: { color: "FFFFFF" },
      line: { color, width: 1.1 },
      radius: 0.08,
    });
    slide.addText(truncate(item.name || item.title || item, 24), {
      x: x - 0.88,
      y: y - 0.15,
      w: 1.76,
      h: 0.2,
      fontFace: FONT_CN,
      fontSize: 8.5,
      bold: true,
      color: theme.primary,
      align: "center",
      margin: 0,
      fit: "shrink",
      breakLine: false,
    });
    slide.addShape(pres.ShapeType.line, {
      x: x < 5 ? x + 1.05 : 5.05,
      y,
      w: x < 5 ? 4.22 - (x + 1.05) : x - 6.0,
      h: x < 5 ? 2.68 - y : y - 2.68,
      line: { color: "B7C8CE", width: 1.1, endArrowType: "triangle" },
    });
  });

  slide.addShape(pres.ShapeType.rect, {
    x: 0.82,
    y: 4.66,
    w: 8.18,
    h: 0.34,
    fill: { color: theme.light, transparency: 12 },
    line: { color: theme.light },
  });
  slide.addText("集成原则：终端协议、实时消息、业务协作、安全运营分别定义清楚数据契约和审计边界。", {
    x: 1.02,
    y: 4.75,
    w: 7.5,
    h: 0.15,
    fontFace: FONT_CN,
    fontSize: 7.8,
    color: theme.primary,
    bold: true,
    margin: 0,
    fit: "shrink",
    breakLine: false,
  });
  addPageBadge(slide, pres, theme, 9);
  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  createSlide(pres, { primary: "0B1F33", secondary: "0E7C7B", accent: "D9822B", light: "D9E8E4", bg: "F7F8FA" });
  pres.writeFile({ fileName: "slide-09-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
