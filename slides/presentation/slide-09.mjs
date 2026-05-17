import { addBackground, addFooter, addKicker, addPanel, addTitle, fonts, palette } from "./deck_theme.mjs";

export async function slide09(presentation, ctx) {
  const slide = presentation.slides.add();
  ctx.fonts.title = fonts.title;
  ctx.fonts.body = fonts.body;
  ctx.fonts.mono = fonts.mono;

  addBackground(slide, ctx, palette.pine);
  addKicker(slide, ctx, "LIMITS");
  addTitle(slide, ctx, "이 분석은 개인 수준 인과를 입증하지 않는다.\n대신 구조 차이와 배경 인식을 함께 읽는 해석 범위를 제시한다.", 98, 760, 26);

  addPanel(slide, ctx, { left: 84, top: 244, width: 500, height: 318, fill: palette.panel });
  addPanel(slide, ctx, { left: 626, top: 244, width: 500, height: 318, fill: palette.white });

  ctx.addText(slide, {
    left: 114,
    top: 278,
    width: 180,
    height: 24,
    text: "What This Shows",
    fontSize: 18,
    color: palette.pine,
    face: fonts.body,
    bold: true,
  });
  ctx.addText(slide, {
    left: 114,
    top: 320,
    width: 424,
    height: 170,
    text: "• 전공별 취업·진학 분포의 구조적 차이\n• 노동시장 안정성·공정성·성공 경로에 대한 배경 인식\n• 진학의 의미가 전공과 조건에 따라 달라진다는 해석 범위",
    fontSize: 19,
    color: palette.ink,
    face: fonts.body,
  });

  ctx.addText(slide, {
    left: 656,
    top: 278,
    width: 200,
    height: 24,
    text: "What This Does Not Show",
    fontSize: 18,
    color: palette.brick,
    face: fonts.body,
    bold: true,
  });
  ctx.addText(slide, {
    left: 656,
    top: 320,
    width: 420,
    height: 170,
    text: "• 실제 대학원 진학의 개인 수준 동기\n• KEDI와 KGSS를 결합한 인과 추정\n• 모든 연도에 반복된 단일 KGSS 문항 추세\n• 개별 전공이나 집단에 대한 동기 단정",
    fontSize: 19,
    color: palette.ink,
    face: fonts.body,
  });

  ctx.addText(slide, {
    left: 84,
    top: 596,
    width: 1040,
    height: 44,
    text: "KGSS는 직접 동기를 측정한 자료가 아니라 구조적 배경 인식을 보여주는 자료이며, 성공 경로 문항은 반복 관측 파동 비교 범위에서만 해석했다.",
    fontSize: 16,
    color: palette.subink,
    face: fonts.body,
  });
  addFooter(slide, ctx, 9, "Limits: no merged microdata, no causal proof");
  return slide;
}
