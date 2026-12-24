---
layout: default
title: 第11章 長期モデル1：総生産の決定
parent: 経済学入門
nav_order: 12
date: 2026-12-24
---

{% raw %}
# 第11章　長期モデル1：総生産の決定

> **長期では、価格が十分に調整される**ので、**経済全体の生産量（GDP）は「どれだけ生産要素（資本・労働）があり、どんな技術で使うか」で決まります**。この章では、**古典派**のモデルを学びます。

## 1. 生産関数

**生産要素（資本K・労働L）から、生産量Yが決まる関係**を生産関数と呼びます。

`Y ＝ A × K^α × L^(1−α)`（コブ＝ダグラス型）

| 記号 | 意味 |
| --- | --- |
| A | 技術水準（全要素生産性） |
| K | 資本の量（機械・建物） |
| L | 労働の量 |
| α | **資本分配率**（日本では、おおむね0.3程度とされる） |

- **規模に関して収穫一定**：KとLを2倍にするとYも2倍。
- **各要素について収穫逓減**：**資本だけ増やすと追加の生産はだんだん小さくなる**。

<figure style="margin:1em 0;text-align:center"><svg viewBox="0 0 480 320" style="width:100%;max-width:480px;height:auto" role="img" aria-label="生産関数"><line x1="58" y1="18" x2="58" y2="276" stroke="currentColor" stroke-width="1.5"/><line x1="58" y1="276" x2="456" y2="276" stroke="currentColor" stroke-width="1.5"/><text x="456" y="308" text-anchor="end" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">資本・労働の量</text><text x="18" y="14" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">生産量 Y</text><polyline points="58.4,259.8 65.0,237.7 71.7,229.2 78.3,223.3 84.9,218.6 91.5,214.7 98.2,211.3 104.8,208.3 111.4,205.5 118.0,203.0 124.7,200.7 131.3,198.5 137.9,196.5 144.5,194.6 151.2,192.8 157.8,191.0 164.4,189.4 171.1,187.8 177.7,186.3 184.3,184.8 190.9,183.4 197.6,182.0 204.2,180.7 210.8,179.4 217.4,178.2 224.1,177.0 230.7,175.8 237.3,174.7 243.9,173.6 250.6,172.5 257.2,171.4 263.8,170.4 270.5,169.4 277.1,168.4 283.7,167.4 290.3,166.5 297.0,165.6 303.6,164.7 310.2,163.8 316.8,162.9 323.5,162.0 330.1,161.2 336.7,160.4 343.3,159.5 350.0,158.7 356.6,157.9 363.2,157.2 369.9,156.4 376.5,155.6 383.1,154.9 389.7,154.1 396.4,153.4 403.0,152.7 409.6,152.0 416.2,151.3 422.9,150.6 429.5,149.9 436.1,149.3 442.7,148.6 449.4,148.0 456.0,147.3" stroke="#3a6ea5" stroke-width="3" fill="none"/><text x="376.4" y="143.6" text-anchor="end" font-size="12" font-weight="bold" font-family="sans-serif" fill="#3a6ea5" stroke="none">Y ＝ K^0.3（労働を一定）</text><line x1="137.6" y1="196.6" x2="217.2" y2="178.2" stroke="#c0392b" stroke-width="1.5" stroke-dasharray="5,4"/></svg><figcaption style="font-size:90%">資本が増えるほど、追加の生産は小さくなる（収穫逓減）</figcaption></figure>

## 2. 長期の総生産

**長期では、資本・労働が完全に利用される**（完全雇用）と考え、**Y ＝ A K^α L^(1−α)** で**潜在GDP（完全雇用のGDP）**が決まります。**総需要が変わっても、長期の生産量は変わりません**（短期との違い）。

## 3. 要素価格と所得分配

**完全競争**の下では、**企業は限界生産物が、要素価格に等しくなるまで雇う**ので、次の式が成り立ちます。

| 要素 | 要素価格 | 内容 |
| --- | --- | --- |
| 労働 | **実質賃金 w ＝ 労働の限界生産物（MPL）** | 追加の1人が生む生産量 |
| 資本 | **実質レンタル価格 R ＝ 資本の限界生産物（MPK）** | 追加の1単位の資本が生む生産量 |

コブ＝ダグラス型では、**所得の分配は固定の割合**になります。

- **労働への分配 ＝ (1 − α) × Y**
- **資本への分配 ＝ α × Y**

**α ＝ 0.3なら、所得の70%が、労働者に分配**され、**30%が資本の所有者に分配**されます。

## 4. 総需要の側：消費・投資・政府支出

| 項目 | 決まり方 |
| --- | --- |
| **消費 C** | **可処分所得**（Y − T）に応じて増える |
| **投資 I** | **実質金利が低いほど、増える**（借りやすい） |
| **政府支出 G** | 政策で決まる |

## 5. 貸付資金市場：金利の決まり方

**貯蓄**（資金の供給）と**投資**（資金の需要）が、**実質金利**で調整されます。

`国民貯蓄 S ＝ Y − C − G`（長期では、Yは固定）

**例**：投資 I ＝ 30 − 2r（rは%）、国民貯蓄 S ＝ 20（金利に依存しない）

| | 均衡 |
| --- | --- |
| 元の均衡 | 30 − 2r ＝ 20 → **r ＝ 5%**、I ＝ **20** |
| 政府支出が4増えた | S ＝ 16 → 30 − 2r ＝ 16 → **r ＝ 7%**、I ＝ **16** |

<figure style="margin:1em 0;text-align:center"><svg viewBox="0 0 480 320" style="width:100%;max-width:480px;height:auto" role="img" aria-label="貸付資金市場"><line x1="58" y1="18" x2="58" y2="276" stroke="currentColor" stroke-width="1.5"/><line x1="58" y1="276" x2="456" y2="276" stroke="currentColor" stroke-width="1.5"/><text x="456" y="308" text-anchor="end" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">貸付資金量（貯蓄・投資）</text><text x="18" y="14" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">実質金利 r（%）</text><line x1="257.0" y1="276.0" x2="257.0" y2="18.0" stroke="#3a6ea5" stroke-width="3"/><line x1="217.2" y1="276.0" x2="217.2" y2="18.0" stroke="#3a6ea5" stroke-width="2" stroke-dasharray="5,4"/><line x1="157.5" y1="18.0" x2="356.5" y2="276.0" stroke="#c0392b" stroke-width="3"/><text x="263.0" y="36.0" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="#3a6ea5" stroke="none">S（貯蓄）</text><text x="211.2" y="36.0" text-anchor="end" font-size="12" font-weight="bold" font-family="sans-serif" fill="#3a6ea5" stroke="none">S′</text><text x="322.7" y="211.5" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="#c0392b" stroke="none">I（投資）</text><circle cx="257.0" cy="147.0" r="5" fill="#2e8b57"/><circle cx="217.2" cy="95.4" r="5" fill="#d98a1b"/><text x="265.0" y="143.0" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="#2e8b57" stroke="none">均衡 r=5%</text><text x="209.2" y="91.4" text-anchor="end" font-size="12" font-weight="bold" font-family="sans-serif" fill="#d98a1b" stroke="none">赤字後 r=7%</text><line x1="257.0" y1="276.0" x2="257.0" y2="147.0" stroke="currentColor" stroke-width="1" stroke-dasharray="5,4"/><line x1="58.0" y1="147.0" x2="257.0" y2="147.0" stroke="currentColor" stroke-width="1" stroke-dasharray="5,4"/><text x="257.0" y="292.0" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">20</text><text x="52.0" y="151.0" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">5</text><line x1="217.2" y1="276.0" x2="217.2" y2="95.4" stroke="currentColor" stroke-width="1" stroke-dasharray="5,4"/><line x1="58.0" y1="95.4" x2="217.2" y2="95.4" stroke="currentColor" stroke-width="1" stroke-dasharray="5,4"/><text x="217.2" y="292.0" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">16</text><text x="52.0" y="99.4" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">7</text></svg><figcaption style="font-size:90%">政府の赤字で国民貯蓄が減る（S→S′）と金利が上がり、投資が減る（クラウディング・アウト）</figcaption></figure>

**政府が借りると民間の投資が減る**。これを**クラウディング・アウト**と呼びます（**政府支出4の増加で投資が4減る**）。

### 政策の効果

| 政策 | 国民貯蓄 | 金利 | 投資 |
| --- | --- | --- | --- |
| 政府支出の増加（増税なし） | 減る | **上がる** | **減る** |
| 増税（政府支出は一定） | 増える | 下がる | 増える |
| 貯蓄の増加（家計の貯蓄意欲↑） | 増える | 下がる | 増える |
| 投資意欲の高まり | 変わらない | 上がる | 変わらない（貯蓄が決める） |

> **長期モデルでは、貯蓄の総量が投資を決める**、という考え方です。**短期（需要不足）の現実とは、結論が異なる**ことに注意してください。

## 6. 完全雇用と失業

長期の古典派モデルでは、**賃金が調整**されて、**労働市場は均衡し、失業は摩擦的・構造的なものだけ**になります。**賃金が硬直的**な場合（最低賃金・労働組合・効率賃金）には、**均衡より高い賃金**となり、**失業が生じます**。

## この章の用語

| 用語 | 英語 | 意味 |
| --- | --- | --- |
| **生産関数** | production function | 生産要素から生産量が決まる関係 |
| **コブ＝ダグラス型** | Cobb-Douglas | Y＝A K^α L^(1−α) の形の生産関数 |
| **全要素生産性** | total factor productivity（TFP） | 資本・労働で説明できない、技術などの生産性 |
| **資本分配率** | capital share | 所得のうち、資本に分配される割合（α） |
| **潜在GDP** | potential GDP | 資源が完全に利用されたときのGDP |
| **完全雇用** | full employment | 自然失業率の水準で、労働が利用されている状態 |
| **限界生産物** | marginal product | 完全競争では、要素価格（賃金・レンタル価格）に等しくなる |
| **実質賃金** | real wage | 賃金を物価で割ったもの |
| **貸付資金市場** | loanable funds market | 貯蓄と投資が、実質金利で調整される市場 |
| **実質金利** | real interest rate | 名目金利からインフレ率を引いたもの |
| **クラウディング・アウト** | crowding out | 政府の借入が、民間の投資を押し出すこと |
| **古典派** | classical | 価格が十分に調整されると考える立場 |

（全章の用語は[用語集](./glossary.html)にまとめています。）

## 練習問題

1. Y ＝ K^0.3 × L^0.7 で労働者への分配割合は。
2. S ＝ 20、I ＝ 30 − 2r で政府が増税して、国民貯蓄が24になった。新しい均衡金利は。
3. 技術水準Aが上がると、潜在GDPはどうなるか。

**答え**：1. **70%**。2. 30 − 2r ＝ 24 → **r ＝ 3%**。3. **増える**（同じ資本・労働でより多く生産できる）。

[← 前へ](./10-gdp-related.html)　[次：長期モデル2 →](./12-long-run-price.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
