const pptxgen = require("pptxgenjs");

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9";
pres.author = "Codex";
pres.subject = "智能终端闭环升级方案";
pres.title = "智能终端从听得懂到能执行的闭环升级方案";
pres.company = "Workshop";
pres.lang = "zh-CN";
pres.theme = {
  headFontFace: "Microsoft YaHei",
  bodyFontFace: "Microsoft YaHei",
  lang: "zh-CN",
};

const theme = {
  primary: "0B1F33",
  secondary: "0E7C7B",
  accent: "D9822B",
  light: "D9E8E4",
  bg: "F7F8FA",
};

for (let i = 1; i <= 12; i += 1) {
  const num = String(i).padStart(2, "0");
  const slideModule = require(`./slide-${num}.js`);
  slideModule.createSlide(pres, theme);
}

pres.writeFile({ fileName: "./output/smart-terminal-closed-loop-upgrade.pptx" });
