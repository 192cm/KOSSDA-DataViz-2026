import { addBackground, addFooter, addKicker, addMetric, addPanel, addTitle, fonts, palette } from "./deck_theme.mjs";

export async function slide10(presentation, ctx) {
  const slide = presentation.slides.add();
  ctx.fonts.title = fonts.title;
  ctx.fonts.body = fonts.body;
  ctx.fonts.mono = fonts.mono;

  addBackground(slide, ctx, palette.brick);
  addKicker(slide, ctx, "DISCUSSION & EVALUATION");
  addTitle(slide, ctx, "대학원 진학은 하나의 동일한 선택이 아니다.\n공학·자연과학에서는 전문성 투자에 가깝고, 인문사회·예체능에서는 더 분산된 대응 경로로 나타난다.", 98, 900, 25);
  addPanel(slide, ctx, { left: 84, top: 248, width: 1044, height: 218, fill: palette.panel });
  ctx.addText(slide, {
    left: 116,
    top: 284,
    width: 972,
    height: 120,
    text: "이 시각화가 보여주는 대답은 구체적이다. 공학·자연과학은 취업률과 대학원진학률이 함께 높아 고숙련 경로로 읽힌다. 반대로 인문사회·예체능은 낮은 취업률 안에서도 진학률 조합이 갈려, 진학을 단일한 성장이나 유예로 부르기 어렵다.",
    fontSize: 22,
    color: palette.ink,
    face: fonts.body,
  });
  addMetric(slide, ctx, "분포", "전공별 결과 차이 확인", { left: 84, top: 516, width: 176, height: 86 });
  addMetric(slide, ctx, "인식", "사회적 배경 조건 확인", { left: 280, top: 516, width: 176, height: 86 });
  addMetric(slide, ctx, "구분", "단일 설명 대신 경로 구분", { left: 476, top: 516, width: 176, height: 86 });
  ctx.addText(slide, {
    left: 700,
    top: 520,
    width: 428,
    height: 92,
    text: "전반적 평가는 다음과 같다.\n진학은 하나의 성격이 아니라, 전공별 기회 구조와 사회 인식의 맥락에 따라 서로 다른 경로로 해석해야 한다.",
    fontSize: 18,
    color: palette.white,
    face: fonts.body,
  });
  ctx.addText(slide, {
    left: 84,
    top: 640,
    width: 1044,
    height: 32,
    text: "Kim, Jibum. Korean General Social Survey, 2003-2023 [Cumulative File] [Dataset]. Survey Research Center, Sungkyunkwan University [Producers]. Korea Social Science Data Archive (KOSSDA) [Distributors], 2025-04-22.",
    fontSize: 10,
    color: palette.muted,
    face: fonts.body,
  });
  addFooter(slide, ctx, 10, "DOI: https://doi.org/10.22687/KOSSDA-A1-CUM-0062-V3");
  return slide;
}
