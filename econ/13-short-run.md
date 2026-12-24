---
layout: default
title: 第13章 マクロ経済の短期モデル
parent: 経済学入門
nav_order: 14
date: 2026-12-24
---

{% raw %}
# 第13章　マクロ経済の短期モデル

> **短期では、価格や賃金がすぐには動かない**ので、**需要が不足すると生産が落ち、失業が増えます**。この章では、**景気変動を説明する、ケインズ的なモデル**を学びます。

## 1. 長期と短期の違い

| | 長期 | 短期 |
| --- | --- | --- |
| 価格・賃金 | **十分に調整される** | **硬直的**（すぐに変わらない） |
| 生産量を決めるもの | **供給側**（資本・労働・技術） | **総需要** |
| 景気の波 | 考えない | **景気循環**の主な分析対象 |
| 政策の効果 | 貨幣は中立 | **金融・財政政策**が実質に影響 |

## 2. 45度線モデル（ケインズ型の所得決定）

**総支出（AE）が国民所得（Y）を決める**と考えます。

`AE ＝ C ＋ I ＋ G`、 `C ＝ C0 ＋ c × (Y − T)`

| 記号 | 意味 | 例 |
| --- | --- | --- |
| C0 | 基礎的な消費 | 100 |
| **c** | **限界消費性向**（追加の所得のうち消費に回す割合） | 0.8 |
| T | 租税 | 100 |
| I | 投資 | 150 |
| G | 政府支出 | 100 |

**均衡**は、**Y ＝ AE**となる所得です。

`Y ＝ 100 ＋ 0.8(Y − 100) ＋ 150 ＋ 100` → `0.2Y ＝ 270` → **Y ＝ 1,350**

（確認：C ＝ 100 ＋ 0.8×1,250 ＝ 1,100。C ＋ I ＋ G ＝ 1,100 ＋ 150 ＋ 100 ＝ 1,350。）

<figure style="margin:1em 0;text-align:center"><svg viewBox="0 0 500 360" style="width:100%;max-width:500px;height:auto" role="img" aria-label="45度線モデル"><line x1="58" y1="18" x2="58" y2="316" stroke="currentColor" stroke-width="1.5"/><line x1="58" y1="316" x2="476" y2="316" stroke="currentColor" stroke-width="1.5"/><text x="476" y="348" text-anchor="end" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">国民所得 Y</text><text x="18" y="14" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">総支出 AE</text><line x1="58.0" y1="316.0" x2="476.0" y2="18.0" stroke="#888" stroke-width="2" stroke-dasharray="5,4"/><line x1="58.0" y1="271.3" x2="476.0" y2="32.9" stroke="#3a6ea5" stroke-width="3"/><line x1="58.0" y1="263.0" x2="476.0" y2="24.6" stroke="#d98a1b" stroke-width="2" stroke-dasharray="5,4"/><circle cx="371.5" cy="92.5" r="5" fill="#2e8b57"/><line x1="371.5" y1="316.0" x2="371.5" y2="92.5" stroke="currentColor" stroke-width="1" stroke-dasharray="5,4"/><line x1="58.0" y1="92.5" x2="371.5" y2="92.5" stroke="currentColor" stroke-width="1" stroke-dasharray="5,4"/><text x="371.5" y="332.0" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">1350</text><text x="52.0" y="96.5" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">1350</text><text x="71.9" y="27.9" text-anchor="start" font-size="12" font-family="sans-serif" fill="#888" stroke="none">灰点線：45度線 AE＝Y</text><text x="71.9" y="44.5" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="#3a6ea5" stroke="none">青：AE ＝ 270 ＋ 0.8Y</text><text x="71.9" y="61.0" text-anchor="start" font-size="12" font-family="sans-serif" fill="#d98a1b" stroke="none">橙点線：Gが10増えた場合</text><circle cx="383.1" cy="77.6" r="4" fill="#d98a1b"/><text x="367.1" y="105.6" text-anchor="start" font-size="12" font-family="sans-serif" fill="#d98a1b" stroke="none">新均衡 1400</text></svg><figcaption style="font-size:90%">総支出AEと45度線の交点で国民所得が決まる。Gが10増えると均衡Yは50増える（乗数5）</figcaption></figure>

### 乗数効果

政府支出が10増えると、**所得は10では済まず、50増えます**。

1. 政府が10支出 → 誰かの所得が10増える。
2. その人が8を消費 → 別の人の所得が8増える。
3. その人が6.4を消費 → さらに…と**波及して続く**。

`10 ＋ 8 ＋ 6.4 ＋ … ＝ 10 ÷ (1 − 0.8) ＝ 50`

| 乗数 | 式 | c ＝ 0.8のとき |
| --- | --- | --- |
| **政府支出乗数** | 1 ÷ (1 − c) | **5** |
| **租税乗数** | −c ÷ (1 − c) | **−4** |
| 均衡予算乗数 | 1 | 政府支出と増税を同額にしても、**所得は1だけ増える** |

> 乗数の大きさは、**現実には、もっと小さい**（輸入・貯蓄・金利の上昇による投資の減少などで効果が弱まる）とされ、**推定の幅も大きい**です。

## 3. IS-LMモデル

**金利を取り入れて、財市場と貨幣市場を同時に見る**枠組みです。

| 曲線 | 意味 | 傾き |
| --- | --- | --- |
| **IS** | **財市場が均衡する（Y, r）の組合せ**（貯蓄＝投資） | 右下がり（金利が下がると投資が増えて、Yが増える） |
| **LM** | **貨幣市場が均衡する（Y, r）の組合せ** | 右上がり（Yが増えると貨幣需要が増え、金利が上がる） |

<figure style="margin:1em 0;text-align:center"><svg viewBox="0 0 480 340" style="width:100%;max-width:480px;height:auto" role="img" aria-label="IS-LM"><line x1="58" y1="18" x2="58" y2="296" stroke="currentColor" stroke-width="1.5"/><line x1="58" y1="296" x2="456" y2="296" stroke="currentColor" stroke-width="1.5"/><text x="456" y="328" text-anchor="end" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">国民所得 Y</text><text x="18" y="14" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">金利 r</text><line x1="97.8" y1="45.8" x2="416.2" y2="268.2" stroke="#3a6ea5" stroke-width="3"/><line x1="97.8" y1="268.2" x2="416.2" y2="45.8" stroke="#c0392b" stroke-width="3"/><text x="111.8" y="45.8" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="#3a6ea5" stroke="none">IS</text><text x="410.2" y="59.8" text-anchor="end" font-size="13" font-weight="bold" font-family="sans-serif" fill="#c0392b" stroke="none">LM</text><circle cx="257.0" cy="157.0" r="5" fill="#2e8b57"/><line x1="257.0" y1="296.0" x2="257.0" y2="157.0" stroke="currentColor" stroke-width="1" stroke-dasharray="5,4"/><line x1="58.0" y1="157.0" x2="257.0" y2="157.0" stroke="currentColor" stroke-width="1" stroke-dasharray="5,4"/><text x="257.0" y="312.0" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">Y*</text><text x="52.0" y="161.0" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">r*</text><line x1="177.4" y1="45.8" x2="456.0" y2="240.4" stroke="#3a6ea5" stroke-width="2" stroke-dasharray="5,4"/><text x="171.4" y="45.8" text-anchor="end" font-size="12" font-weight="bold" font-family="sans-serif" fill="#3a6ea5" stroke="none">IS′</text><circle cx="296.8" cy="129.2" r="5" fill="#d98a1b"/><text x="306.8" y="121.2" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="#d98a1b" stroke="none">財政拡張後</text></svg><figcaption style="font-size:90%">IS（財市場の均衡）とLM（貨幣市場の均衡）の交点。財政拡張でISが右へ動く</figcaption></figure>

| 政策 | 動く曲線 | 結果 |
| --- | --- | --- |
| **財政拡張**（G↑・減税） | ISが右へ | **Y↑、金利↑**（一部の民間投資を押し出す） |
| **金融緩和**（貨幣供給↑） | LMが右へ | **Y↑、金利↓** |

> **流動性の罠**：金利が**ゼロ近く**に下がると、**LMが水平**になり、**金融緩和の効果が弱く**なります。このとき、**財政政策の効果は大きい**（クラウディング・アウトが起きない）と考えられます。

## 4. 総需要・総供給（AD-AS）モデル

**物価（縦軸）と国民所得（横軸）**で、短期と長期を一つの図に表します。

<figure style="margin:1em 0;text-align:center"><svg viewBox="0 0 480 340" style="width:100%;max-width:480px;height:auto" role="img" aria-label="AD-ASモデル"><line x1="58" y1="18" x2="58" y2="296" stroke="currentColor" stroke-width="1.5"/><line x1="58" y1="296" x2="456" y2="296" stroke="currentColor" stroke-width="1.5"/><text x="456" y="328" text-anchor="end" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">国民所得 Y</text><text x="18" y="14" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">物価 P</text><line x1="58.0" y1="18.0" x2="456.0" y2="296.0" stroke="#3a6ea5" stroke-width="3"/><line x1="257.0" y1="296.0" x2="257.0" y2="18.0" stroke="#2e8b57" stroke-width="2.5"/><polyline points="58.0,268.2 62.6,268.1 67.3,268.0 71.9,267.7 76.6,267.2 81.2,266.7 85.9,266.0 90.5,265.2 95.1,264.3 99.8,263.3 104.4,262.1 109.1,260.9 113.7,259.5 118.4,258.0 123.0,256.3 127.7,254.6 132.3,252.7 136.9,250.7 141.6,248.6 146.2,246.3 150.9,244.0 155.5,241.5 160.2,238.9 164.8,236.2 169.4,233.3 174.1,230.4 178.7,227.3 183.4,224.1 188.0,220.7 192.7,217.3 197.3,213.7 201.9,210.0 206.6,206.2 211.2,202.3 215.9,198.2 220.5,194.0 225.2,189.7 229.8,185.3 234.4,180.8 239.1,176.1 243.7,171.3 248.4,166.4 253.0,161.4 257.7,156.3 262.3,151.0 266.9,145.6 271.6,140.1 276.2,134.5 280.9,128.7 285.5,122.8 290.2,116.8 294.8,110.7 299.5,104.5 304.1,98.1 308.7,91.7 313.4,85.1 318.0,78.3 322.7,71.5 327.3,64.5 332.0,57.5 336.6,50.2" stroke="#c0392b" stroke-width="3" fill="none"/><text x="440.1" y="286.4" text-anchor="end" font-size="13" font-weight="bold" font-family="sans-serif" fill="#3a6ea5" stroke="none">AD</text><text x="287.0" y="35.6" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="#2e8b57" stroke="none">LRAS</text><text x="342.6" y="46.2" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="#c0392b" stroke="none">SRAS</text><circle cx="257.0" cy="157.0" r="5" fill="#888"/></svg><figcaption style="font-size:90%">総需要AD、短期総供給SRAS、長期総供給LRAS（完全雇用の水準で垂直）</figcaption></figure>

| 曲線 | 内容 |
| --- | --- |
| **AD（総需要）** | 物価が上がると実質の購買力が下がり、**総需要は減る**（右下がり） |
| **SRAS（短期総供給）** | 物価が上がると、**企業が生産を増やす**（賃金が硬直的）。右上がり |
| **LRAS（長期総供給）** | **潜在GDP**の水準で**垂直**（第11章） |

### ショックの影響

| ショック | 短期 | 長期 |
| --- | --- | --- |
| **需要ショック**（需要の減少） | **Y↓、P↓**（不況） | 物価・賃金が下がり、**元のYに戻る** |
| **供給ショック**（原油高） | **Y↓、P↑**（**スタグフレーション**） | 調整後、元のYへ |

## 5. 安定化政策

| 政策 | 担い手 | 手段 |
| --- | --- | --- |
| **金融政策** | 中央銀行（日本銀行） | 政策金利・資産の買い入れ・量的緩和 |
| **財政政策** | 政府 | 政府支出・税 |

### 財政の自動安定化装置（ビルトイン・スタビライザー）

**景気が悪くなると税収が自動で減り、失業給付が増える**ため、**需要の落ち込みを和らげる**。

### 政策の限界

- **ラグ**：認識・決定・実行・効果が出るまでに**時間がかかる**。
- **財政赤字**の累積、**インフレ**、**期待への影響**。
- **ゼロ金利制約**：金利をゼロ（またはその付近）より下げにくい。

## この章の用語

| 用語 | 英語 | 意味 |
| --- | --- | --- |
| **価格の硬直性** | sticky prices | 価格や賃金が、すぐには調整されないこと |
| **総支出** | aggregate expenditure（AE） | C＋I＋Gの合計 |
| **限界消費性向** | marginal propensity to consume | 追加の所得のうち、消費に回る割合（c） |
| **乗数効果** | multiplier effect | 支出の増加が、所得を何倍にも増やす効果 |
| **租税乗数** | tax multiplier | 増税・減税が所得に与える効果の倍率 |
| **IS曲線** | IS curve | 財市場が均衡する、所得と金利の組合せ |
| **LM曲線** | LM curve | 貨幣市場が均衡する、所得と金利の組合せ |
| **流動性の罠** | liquidity trap | 金利が下限に近く、金融緩和が効きにくい状態 |
| **総需要** | aggregate demand（AD） | 物価水準ごとの経済全体の需要 |
| **短期総供給** | short-run aggregate supply（SRAS） | 短期の物価と生産の関係 |
| **長期総供給** | long-run aggregate supply（LRAS） | 潜在GDPの水準で垂直な曲線 |
| **スタグフレーション** | stagflation | 不況とインフレの同時発生 |
| **金融政策** | monetary policy | 中央銀行が行う、金利や貨幣量の調整 |
| **財政政策** | fiscal policy | 政府支出と税による、需要の調整 |
| **自動安定化装置** | automatic stabilizer | 景気の変動を自動的に和らげる制度（累進課税・失業給付） |
| **景気循環** | business cycle | 景気の拡大と後退の繰り返し |

（全章の用語は[用語集](./glossary.html)にまとめています。）

## 練習問題

1. c ＝ 0.75のとき、政府支出乗数と租税乗数は。
2. 流動性の罠で財政政策が、より有効だと考えられる理由は。
3. 原油価格の高騰は、ADとASのどちらのショックか。結果として、物価と生産は。

**答え**：1. 1÷0.25＝**4**、−0.75÷0.25＝**−3**。2. **LMが水平**で**金利が上がらず、民間投資を押し出さない**ため。3. **供給ショック**。**物価は上がり、生産は減る**（スタグフレーション）。

[← 前へ](./12-long-run-price.html)　[次：インフレ・デフレと為替レート →](./14-inflation-exchange.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
