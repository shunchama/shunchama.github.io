---
layout: default
title: 1. 電気の基本
parent: 電子工作
nav_order: 1
date: 2026-12-17
---

# 1. 電気の基本（電圧・電流・抵抗・オームの法則）

## 3つの量

| 量 | 単位 | 意味（水の流れでたとえると） |
| --- | --- | --- |
| **電圧**（V） | ボルト（V） | 電気を押し出す力（**水圧、高低差**） |
| **電流**（I） | アンペア（A） | 流れる電気の量（**水の流量**） |
| **抵抗**（R） | オーム（Ω） | 電気の流れにくさ（**細い管**） |

- **電流は電源の＋から、回路を通って、−へ**流れる、と約束されている（電流の向きの約束）。
- **電圧は2点の間の差**を表す。「どこを基準（GND＝0V）にするか」が重要。

## オームの法則

```
V = I × R      （電圧 ＝ 電流 × 抵抗）
```

**例**：5Vの電源に、330Ωの抵抗をつなぐと電流は、5 ÷ 330 ≒ 0.0152A（約15.2mA）。

- 3つのうち2つが分かれば、残りが計算できる。[計算機](./calc.html)で確認できる。

## 電力

```
P = V × I = I² × R = V² ÷ R      （単位：ワット W）
```

- **抵抗は、電力を熱に変えて消費**する。上の例では、5V × 0.0152A ≒ 0.0758W（約76mW）。
- **一般的な小型の抵抗は1/4W（0.25W）や1/8W（0.125W）の定格**が多い。**定格を超える電力を流すと過熱して、壊れる・燃える**ことがある。**余裕を持って選ぶ**（目安として、定格の半分以下）。

## 直列と並列

| つなぎ方 | 抵抗の合成 | 電流・電圧 |
| --- | --- | --- |
| **直列** | **R = R1 + R2 + …** | **電流はどこも同じ**。電圧は、各抵抗で**分かれる** |
| **並列** | **1/R = 1/R1 + 1/R2 + …** | **電圧はどこも同じ**。電流は各枝に**分かれる** |

**直列と並列の回路図**（左が電池、V＝電源電圧）：

<figure style="margin:1em 0;text-align:center">
<svg viewBox="-20 0 360 180" style="width:100%;max-width:360px;height:auto" role="img" aria-label="抵抗の直列接続">
<polyline points="36,70 64,70" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="43,79 57,79" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="30" y="76" text-anchor="end" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">V</text><text x="72" y="68" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">＋</text><polyline points="50,70 50,30 100,30" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="100,30 112,30" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><rect x="112" y="23" width="36" height="14" rx="2" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="148,30 160,30" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="130" y="18" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">R1</text><polyline points="160,30 200,30" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="200,30 212,30" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><rect x="212" y="23" width="36" height="14" rx="2" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="248,30 260,30" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="230" y="18" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">R2</text><polyline points="260,30 310,30 310,140 50,140 50,79" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="120,55 150,55" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="150,55 143.7,58.0 143.7,52.0" fill="currentColor" stroke="none"/><text x="135" y="72" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">I（同じ）</text><text x="180" y="166" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">合成抵抗　R ＝ R1 ＋ R2</text>
</svg>
</figure>

<figure style="margin:1em 0;text-align:center">
<svg viewBox="-20 0 380 190" style="width:100%;max-width:380px;height:auto" role="img" aria-label="抵抗の並列接続">
<polyline points="36,70 64,70" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="43,79 57,79" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="30" y="76" text-anchor="end" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">V</text><text x="72" y="68" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">＋</text><polyline points="50,70 50,30 300,30" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="50,79 50,150 300,150" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="150,30 150,45" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="150,45 150,57" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><rect x="143" y="57" width="14" height="36" rx="2" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="150,93 150,105" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="150,105 150,150" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="164" y="82" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">R1</text><circle cx="150" cy="30" r="3.5" fill="currentColor"/><circle cx="150" cy="150" r="3.5" fill="currentColor"/><polyline points="250,30 250,45" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="250,45 250,57" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><rect x="243" y="57" width="14" height="36" rx="2" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="250,93 250,105" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="250,105 250,150" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="264" y="82" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">R2</text><circle cx="250" cy="30" r="3.5" fill="currentColor"/><circle cx="250" cy="150" r="3.5" fill="currentColor"/><text x="160" y="176" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">1/R ＝ 1/R1 ＋ 1/R2</text><text x="200" y="16" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">電圧は同じ、電流は分かれる</text>
</svg>
</figure>

- **並列にすると合成抵抗は最も小さい抵抗より、さらに小さくなる**（例：100Ωを2つ並列で50Ω）。
- **直列の2つの抵抗で、電圧を分ける回路**が**分圧回路**：**Vout = Vin × R2 ÷ (R1 + R2)**。センサーの値を読むときなどに使う（[計算機](./calc.html)）。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="-10 0 620 216" style="width:100%;max-width:620px;height:auto" role="img" aria-label="分圧回路">
<text x="70" y="16" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Vin</text><polyline points="75,12 110,12 110,40" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="110,40 110,52" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><rect x="103" y="52" width="14" height="36" rx="2" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="110,88 110,100" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="126" y="70" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">R1</text><circle cx="110" cy="100" r="3.5" fill="currentColor"/><polyline points="110,100 190,100" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="198" y="105" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Vout</text><polyline points="110,100 110,112" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><rect x="103" y="112" width="14" height="36" rx="2" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="110,148 110,160" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="126" y="130" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">R2</text><polyline points="110,160 110,172" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="110,172 110,180" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="98,180 122,180" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="102,185 118,185" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="106,190 114,190" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="110" y="208" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">GND（0V）</text><text x="330" y="70" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Vout ＝ Vin × R2 ÷ (R1 ＋ R2)</text><text x="330" y="96" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">例：5V、R1＝1kΩ、R2＝2kΩ</text><text x="330" y="116" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">　→ Vout ＝ 3.33V</text>
</svg>
</figure>


## 直流と交流

- **直流（DC）**：電圧の向きが一定。**電池、USB、ACアダプターの出力**。**電子工作のほとんどは直流**（3.3V、5V、12Vなど）。
- **交流（AC）**：電圧の向きが、周期的に入れ替わる。**家庭のコンセント（日本は100V、東日本50Hz・西日本60Hz）**。
- **コンセントの電気（AC100V）は、感電・火災の危険が大きい**。**初心者の電子工作は、電池やACアダプターで動く、低い電圧の範囲**で行う（[道具・安全・ルール](./tools-safety.html)）。

## 次に読む

[2. 主な部品](./parts.html)

[← 電子工作に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
