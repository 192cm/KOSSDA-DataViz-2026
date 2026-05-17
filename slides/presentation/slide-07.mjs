import { addBackground, addChart, addFooter, addKicker, addMetric, addPanel, addTitle, fonts, palette } from "./deck_theme.mjs";

export async function slide07(presentation, ctx) {
  const slide = presentation.slides.add();
  ctx.fonts.title = fonts.title;
  ctx.fonts.body = fonts.body;
  ctx.fonts.mono = fonts.mono;

  addBackground(slide, ctx, palette.brick);
  addKicker(slide, ctx, "KGSS / SUCCESS & FAIRNESS");
  addTitle(slide, ctx, "성공 경로 인식은 노력 일변도가 아니다.\n보조 차트는 교육 단독 지표가 아니라 공정성 인식의 배경 축이다.", 98, 470, 23);

  await addChart(slide, ctx, "kgss_success_path_trends.svg", {
    left: 548,
    top: 118,
    width: 640,
    height: 288,
  });
  await addChart(slide, ctx, "kgss_education_fairness_trends.svg", {
    left: 548,
    top: 438,
    width: 640,
    height: 206,
  });

  addPanel(slide, ctx, { left: 84, top: 214, width: 378, height: 274, fill: palette.panel });
  ctx.addText(slide, {
    left: 110,
    top: 242,
    width: 320,
    height: 190,
    text: "• 메인 차트는 2009·2014·2021·2023 성공 경로 문항의 파동 비교다.\n• `노력` 76~86%, `능력` 75~78%는 높게 유지된다.\n• `정치적 연줄`도 26~34%로 완전히 사라지지 않는다.\n• 하단 차트는 교육기회, 사회 공정성, 재분배 태도를 함께 본 보조 축이며, 재분배 태도(`GOVEQINC`)는 2021까지만 이어진다.",
    fontSize: 18,
    color: palette.ink,
    face: fonts.body,
  });
  addMetric(slide, ctx, "76~86%", "노력", { left: 84, top: 516, width: 116 });
  addMetric(slide, ctx, "75~78%", "능력", { left: 212, top: 516, width: 116 });
  addMetric(slide, ctx, "26~34%", "정치적 연줄", { left: 340, top: 516, width: 122 });
  addFooter(slide, ctx, 7, "Main: success-path waves / Support: education-fairness trend");
  return slide;
}
