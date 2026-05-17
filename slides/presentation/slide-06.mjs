import { addBackground, addBody, addChart, addFooter, addKicker, addMetric, addTitle, fonts, palette } from "./deck_theme.mjs";

export async function slide06(presentation, ctx) {
  const slide = presentation.slides.add();
  ctx.fonts.title = fonts.title;
  ctx.fonts.body = fonts.body;
  ctx.fonts.mono = fonts.mono;

  addBackground(slide, ctx, palette.pine);
  addKicker(slide, ctx, "KGSS / STABILITY");
  addTitle(slide, ctx, "장기적으로 더 안정적인 근거는\n'좋은 일자리 일반론'보다 현재 일자리 안정성 인식이다.", 98, 450, 26);
  addBody(slide, ctx, [
    "`WGSTAB`은 2003, 2004, 2006-2014, 2016, 2018, 2021, 2023까지 이어진다.",
    "취업자 응답 기준 긍정 비율은 대체로 82~89% 범위에 머문다.",
    "이 슬라이드는 대학원 진학 동기를 직접 재는 자료가 아니라, 취업자 기준 노동시장 안정성 인식을 보여주는 배경 근거다.",
  ], { top: 216, width: 320, height: 232, fontSize: 17 });
  addMetric(slide, ctx, "82~89%", "긍정 응답 범위", { left: 84, top: 500, width: 154 });
  addMetric(slide, ctx, "15개", "사용 시점", { left: 252, top: 500, width: 138 });
  addMetric(slide, ctx, "취업자", "응답 대상", { left: 404, top: 500, width: 138 });
  await addChart(slide, ctx, "kgss_job_preference_trends.svg", {
    left: 548,
    top: 132,
    width: 640,
    height: 470,
  });
  addFooter(slide, ctx, 6, "KGSS WGSTAB positive share by usable years");
  return slide;
}
