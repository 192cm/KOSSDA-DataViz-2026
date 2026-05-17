import { addBackground, addFooter, addKicker, addPanel, addTitle, fonts, palette } from "./deck_theme.mjs";

export async function slide08(presentation, ctx) {
  const slide = presentation.slides.add();
  ctx.fonts.title = fonts.title;
  ctx.fonts.body = fonts.body;
  ctx.fonts.mono = fonts.mono;

  addBackground(slide, ctx, palette.gold);
  addKicker(slide, ctx, "SYNTHESIS");
  addTitle(slide, ctx, "진학은 취업 회피라는 단일 설명보다,\n전공별 기회 구조와 사회 인식이 맞물린 결과로 읽는 편이 더 정확하다.", 98, 760, 26);

  const cards = [
    {
      left: 84,
      title: "KEDI가 말하는 것",
      body: "전공별로 취업률과 대학원진학률의 조합이 다르다. 즉 같은 진학이라도 먼저 결과 분포 자체가 다르다.",
      fill: palette.panel,
    },
    {
      left: 432,
      title: "KGSS가 보완하는 것",
      body: "안정성, 공정성, 성공 경로 인식은 그 결과가 놓인 사회적 배경을 보여준다. 다만 직접 동기를 측정한 것은 아니다.",
      fill: palette.white,
    },
    {
      left: 780,
      title: "통합 해석",
      body: "따라서 같은 진학도 어떤 전공에서는 성장 투자, 다른 전공에서는 진입 지연 대응처럼 서로 다른 의미를 갖는다.",
      fill: palette.panel,
    },
  ];

  cards.forEach((card) => {
    addPanel(slide, ctx, { left: card.left, top: 266, width: 264, height: 258, fill: card.fill });
    ctx.addText(slide, {
      left: card.left + 22,
      top: 294,
      width: 208,
      height: 54,
      text: card.title,
      fontSize: 21,
      color: palette.ink,
      face: fonts.title,
      bold: true,
    });
    ctx.addText(slide, {
      left: card.left + 22,
      top: 372,
      width: 216,
      height: 108,
      text: card.body,
      fontSize: 17,
      color: palette.subink,
      face: fonts.body,
    });
  });

  ctx.addText(slide, {
    left: 84,
    top: 576,
    width: 970,
    height: 40,
    text: "핵심은 두 자료를 섞어 인과를 주장하는 것이 아니라, KEDI가 보여주는 결과 차이를 KGSS의 배경 인식과 나란히 읽어 진학의 의미를 구분하는 데 있다.",
    fontSize: 17,
    color: palette.ink,
    face: fonts.body,
  });
  addFooter(slide, ctx, 8, "Integrated reading without causal claim");
  return slide;
}
