const pptxgen = require("pptxgenjs");
const { data, FONT_CN, FONT_EN, addTopRule, addPageBadge, addTitle, splitProducts, productName, truncate } = require("./helpers");

const slideConfig = { type: "content", index: 8, title: "产品组合：智能体中枢 + 设备数据底座" };

function createSlide(pres, theme) {
  const slide = pres.addSlide();
  slide.background = { color: theme.bg };
  addTopRule(slide, pres, theme, "PRODUCT MAPPING");
  addTitle(slide, theme, slideConfig.title, "产品映射按职责分组，支撑可讲解、可落地、可扩展的方案。");

  const { azure, device } = splitProducts();
  const groups = [
    ["AI 与智能体", azure.filter((p) => /AI|Copilot|Bot|Language|Speech|Search|Machine/i.test(productName(p))).slice(0, 7), theme.secondary],
    ["设备与数据", data.products.filter((p) => /IoT|EMQX|FlowMQ|DataLayers|Fabric|Digital|Azure Data/i.test(productName(p))).slice(0, 7), theme.accent],
    ["业务与运维", azure.filter((p) => /Dynamics|Teams|Sentinel|Monitor|Power/i.test(productName(p))).slice(0, 6), theme.primary],
  ];

  groups.forEach((group, gi) => {
    const x = 0.64 + gi * 3.08;
    slide.addShape(pres.ShapeType.roundRect, {
      x,
      y: 1.46,
      w: 2.68,
      h: 3.78,
      fill: { color: "FFFFFF" },
      line: { color: "D6E0E4", width: 0.8 },
      radius: 0.08,
    });
    slide.addShape(pres.ShapeType.rect, {
      x,
      y: 1.46,
      w: 2.68,
      h: 0.48,
      fill: { color: group[2] },
      line: { color: group[2] },
    });
    slide.addText(group[0], {
      x: x + 0.18,
      y: 1.59,
      w: 2.22,
      h: 0.17,
      fontFace: FONT_CN,
      fontSize: 9,
      bold: true,
      color: "FFFFFF",
      margin: 0,
      breakLine: false,
    });
    group[1].forEach((p, i) => {
      const y = 2.14 + i * 0.39;
      slide.addShape(pres.ShapeType.rect, {
        x: x + 0.2,
        y: y + 0.08,
        w: 0.09,
        h: 0.09,
        fill: { color: group[2] },
        line: { color: group[2] },
      });
      slide.addText(truncate(productName(p), 26), {
        x: x + 0.38,
        y,
        w: 2.14,
        h: 0.18,
        fontFace: FONT_CN,
        fontSize: 7.4,
        color: theme.primary,
        margin: 0,
        fit: "shrink",
        breakLine: false,
      });
    });
  });

  slide.addText(`${data.products.length} 个识别产品进入方案映射`, {
    x: 6.68,
    y: 0.68,
    w: 2.4,
    h: 0.22,
    fontFace: FONT_CN,
    fontSize: 8,
    bold: true,
    color: theme.accent,
    align: "right",
    margin: 0,
    breakLine: false,
  });

  addPageBadge(slide, pres, theme, 8);
  return slide;
}

if (require.main === module) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  createSlide(pres, { primary: "0B1F33", secondary: "0E7C7B", accent: "D9822B", light: "D9E8E4", bg: "F7F8FA" });
  pres.writeFile({ fileName: "slide-08-preview.pptx" });
}

module.exports = { createSlide, slideConfig };
