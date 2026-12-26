---
layout: default
title: 資金管理（ポジションサイジング・破産確率・ケリー基準）
parent: 投資情報
nav_order: 21
date: 2026-12-15
---

# 資金管理（ポジションサイジング・破産確率・ケリー基準）

**資金管理**は、「**何を買うか**」ではなく、「**1回の取引に、どれだけの金額を賭けるか**」を決める技術です。[リスクリワード計算機](./risk-reward.html)が損切り・利確の**値幅**を扱うのに対し、このページは、**数量・賭け金の大きさ**そのものを扱います。

## 1. なぜ資金管理が必要か

- **期待値がプラスの手法でも、賭け金の比率を誤ると資金を失います**。
- 理由は**損失が、資金に対する「割合」で効いてくる**ためです。資金が50%減ると**元に戻すには、残った資金を100%増やす必要**があります。

| 損失 | 元に戻すために必要な利益率 |
| --- | --- |
| −10% | ＋11.1% |
| −20% | ＋25.0% |
| −30% | ＋42.9% |
| −50% | ＋100.0% |
| −70% | ＋233.3% |
| −90% | ＋900.0% |

- **損失が大きくなるほど、回復に必要な利益率は加速度的に増えます**。これが、「1回の損失を小さく抑える」ことが重視される、数学的な理由です。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 600 296" style="width:100%;max-width:600px;height:auto" role="img" aria-label="損失率と、回復に必要な利益率の関係">
<line x1="70" y1="250.0" x2="560" y2="250.0" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/><text x="62" y="254" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">0%</text><line x1="70" y1="224.4" x2="560" y2="224.4" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/><text x="62" y="228.444" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">100%</text><line x1="70" y1="198.9" x2="560" y2="198.9" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/><text x="62" y="202.889" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">200%</text><line x1="70" y1="173.3" x2="560" y2="173.3" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/><text x="62" y="177.333" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">300%</text><line x1="70" y1="147.8" x2="560" y2="147.8" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/><text x="62" y="151.778" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">400%</text><line x1="70" y1="122.2" x2="560" y2="122.2" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/><text x="62" y="126.222" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">500%</text><line x1="70" y1="96.7" x2="560" y2="96.7" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/><text x="62" y="100.667" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">600%</text><line x1="70" y1="71.1" x2="560" y2="71.1" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/><text x="62" y="75.1111" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">700%</text><line x1="70" y1="45.6" x2="560" y2="45.6" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/><text x="62" y="49.5556" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">800%</text><line x1="70" y1="20.0" x2="560" y2="20.0" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/><text x="62" y="24" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">900%</text><text x="70" y="268" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">0%</text><text x="124.444" y="268" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">10%</text><text x="178.889" y="268" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">20%</text><text x="233.333" y="268" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">30%</text><text x="287.778" y="268" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">40%</text><text x="342.222" y="268" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">50%</text><text x="396.667" y="268" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">60%</text><text x="451.111" y="268" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">70%</text><text x="505.556" y="268" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">80%</text><text x="560" y="268" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">90%</text><polyline points="70,20 70,250 560,250" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="70,250 72.7222,249.872 75.4444,249.742 78.1667,249.611 80.8889,249.478 83.6111,249.345 86.3333,249.21 89.0556,249.073 91.7778,248.935 94.5,248.796 97.2222,248.655 99.9444,248.513 102.667,248.369 105.389,248.223 108.111,248.076 110.833,247.928 113.556,247.778 116.278,247.626 119,247.473 121.722,247.317 124.444,247.16 127.167,247.002 129.889,246.841 132.611,246.679 135.333,246.515 138.056,246.349 140.778,246.181 143.5,246.012 146.222,245.84 148.944,245.666 151.667,245.49 154.389,245.312 157.111,245.132 159.833,244.95 162.556,244.766 165.278,244.579 168,244.39 170.722,244.199 173.444,244.005 176.167,243.81 178.889,243.611 181.611,243.41 184.333,243.207 187.056,243.001 189.778,242.792 192.5,242.581 195.222,242.367 197.944,242.15 200.667,241.93 203.389,241.707 206.111,241.481 208.833,241.253 211.556,241.021 214.278,240.786 217,240.548 219.722,240.307 222.444,240.062 225.167,239.814 227.889,239.562 230.611,239.307 233.333,239.048 236.056,238.785 238.778,238.519 241.5,238.248 244.222,237.974 246.944,237.695 249.667,237.413 252.389,237.126 255.111,236.835 257.833,236.539 260.556,236.239 263.278,235.935 266,235.625 268.722,235.311 271.444,234.991 274.167,234.667 276.889,234.337 279.611,234.002 282.333,233.661 285.056,233.315 287.778,232.963 290.5,232.605 293.222,232.241 295.944,231.871 298.667,231.494 301.389,231.111 304.111,230.721 306.833,230.324 309.556,229.921 312.278,229.51 315,229.091 317.722,228.665 320.444,228.23 323.167,227.788 325.889,227.338 328.611,226.878 331.333,226.41 334.056,225.933 336.778,225.447 339.5,224.95 342.222,224.444 344.944,223.928 347.667,223.401 350.389,222.864 353.111,222.315 355.833,221.754 358.556,221.182 361.278,220.597 364,220 366.722,219.389 369.444,218.765 372.167,218.127 374.889,217.475 377.611,216.807 380.333,216.124 383.056,215.425 385.778,214.709 388.5,213.976 391.222,213.225 393.944,212.455 396.667,211.667 399.389,210.858 402.111,210.028 404.833,209.177 407.556,208.304 410.278,207.407 413,206.486 415.722,205.54 418.444,204.568 421.167,203.568 423.889,202.54 426.611,201.481 429.333,200.392 432.056,199.27 434.778,198.114 437.5,196.923 440.222,195.694 442.944,194.427 445.667,193.118 448.389,191.767 451.111,190.37 453.833,188.927 456.556,187.433 459.278,185.887 462,184.286 464.722,182.626 467.444,180.905 470.167,179.119 472.889,177.265 475.611,175.338 478.333,173.333 481.056,171.247 483.778,169.074 486.5,166.809 489.222,164.444 491.944,161.975 494.667,159.394 497.389,156.693 500.111,153.862 502.833,150.894 505.556,147.778 508.278,144.501 511,141.053 513.722,137.417 516.444,133.58 519.167,129.524 521.889,125.229 524.611,120.673 527.333,115.833 530.056,110.681 532.778,105.185 535.5,99.3103 538.222,93.0159 540.944,86.2551 543.667,78.9744 546.389,71.1111 549.111,62.5926 551.833,53.3333 554.556,43.2323 557.278,32.1693" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><circle cx="124.4" cy="247.2" r="4" fill="currentColor"/><text x="132.444" y="239.16" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">＋11.1%</text><circle cx="178.9" cy="243.6" r="4" fill="currentColor"/><text x="186.889" y="235.611" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">＋25%</text><circle cx="233.3" cy="239.0" r="4" fill="currentColor"/><text x="241.333" y="231.048" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">＋42.9%</text><circle cx="342.2" cy="224.4" r="4" fill="currentColor"/><text x="350.222" y="216.444" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">＋100%</text><circle cx="451.1" cy="190.4" r="4" fill="currentColor"/><text x="459.111" y="182.37" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">＋233.3%</text><circle cx="560.0" cy="20.0" r="4" fill="currentColor"/><text x="552" y="12" text-anchor="end" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">＋900%</text><text x="315" y="290" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">失った割合（資金の減少率）</text><text transform="rotate(-90 16 135)" x="16" y="135" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">回復に必要な利益率</text>
</svg>
</figure>


## 2. 連敗シミュレーション

- 1回のリスクを**資金の一定割合**に固定した場合、連敗が続くと、資金はどう減るかを示します。

| 1回のリスク | 5連敗後 | 10連敗後 | 20連敗後 |
| --- | --- | --- | --- |
| 1% | −4.9% | −9.6% | −18.2% |
| 2% | −9.6% | −18.3% | −33.2% |
| 5% | −22.6% | −40.1% | −64.2% |
| 10% | −41.0% | −65.1% | −87.8% |

- [リスクリワード計算機](./risk-reward.html)でも、入力した条件での連敗シミュレーションが見られます。
- **勝率50%の手法でも、10回に1回程度、7〜8連敗が起こり得ます**（二項分布の性質上、珍しいことではありません）。**連敗を前提に、資金配分を決める**のが基本です。

## 3. ケリー基準：数学的に最適な比率

- **ケリー基準**（Kelly Criterion、1956年）は、**資産の長期的な成長率を最大化する、賭け金比率**を導く式です。

```
f* = (b × p − q) / b
```

- `f*`：資金に対する、最適な賭け金比率
- `b`：リスクリワード（RR）
- `p`：勝率
- `q`：負ける確率（1 − p）

**計算例**：勝率40%、RR 1:2(b=2)の場合

```
f* = (2 × 0.4 − 0.6) / 2 = (0.8 − 0.6) / 2 = 0.1 → 資金の10%
```

- ケリー基準どおりに賭けると**理論上、長期的な資産成長率が最大**になります。
- ただし、**次の問題があります**。
  - **勝率・RRは推定値**であり、真の値ではない。**推定を誤るとf\*も誤る**。
  - **ケリー基準どおりの比率は変動（ドローダウン）が大きい**。数学的には最適でも、**精神的に耐えられる水準とは限らない**。
- このため、実務では、**ケリー基準の1/4〜1/2程度に抑える「フラクショナルケリー」**がよく使われます。上の例なら、**資金の2.5〜5%程度**に抑える、という考え方です。

**ケリー基準の曲線**（勝率40%・RR 1:2の例）。**頂点（10%）が、成長率が最も高い比率**で、**それを大きく超えると成長率は下がり、やがてマイナスになります**：

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 600 250" style="width:100%;max-width:600px;height:auto" role="img" aria-label="ケリー基準：賭ける割合と資産の成長率">
<line x1="70" y1="78.6" x2="540" y2="78.6" stroke="currentColor" stroke-width="1.5"/><polyline points="70,30 70,200" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="64" y="204" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">-3%</text><text x="64" y="163.524" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">-2%</text><text x="64" y="123.048" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">-1%</text><text x="64" y="82.5714" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">0%</text><text x="64" y="42.0952" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">+1%</text><line x1="70.0" y1="75.6" x2="70.0" y2="81.6" stroke="currentColor"/><text x="70" y="216" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">0%</text><line x1="148.3" y1="75.6" x2="148.3" y2="81.6" stroke="currentColor"/><text x="148.333" y="216" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">5%</text><line x1="226.7" y1="75.6" x2="226.7" y2="81.6" stroke="currentColor"/><text x="226.667" y="216" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">10%</text><line x1="305.0" y1="75.6" x2="305.0" y2="81.6" stroke="currentColor"/><text x="305" y="216" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">15%</text><line x1="383.3" y1="75.6" x2="383.3" y2="81.6" stroke="currentColor"/><text x="383.333" y="216" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">20%</text><line x1="461.7" y1="75.6" x2="461.7" y2="81.6" stroke="currentColor"/><text x="461.667" y="216" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">25%</text><line x1="540.0" y1="75.6" x2="540.0" y2="81.6" stroke="currentColor"/><text x="540" y="216" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">30%</text><polyline points="70,78.5714 73.1333,76.9702 76.2667,75.4043 79.4,73.8738 82.5333,72.3784 85.6667,70.918 88.8,69.4924 91.9333,68.1014 95.0667,66.7449 98.2,65.4228 101.333,64.1349 104.467,62.8811 107.6,61.6612 110.733,60.4751 113.867,59.3226 117,58.2037 120.133,57.1181 123.267,56.0657 126.4,55.0465 129.533,54.0603 132.667,53.107 135.8,52.1864 138.933,51.2984 142.067,50.443 145.2,49.6199 148.333,48.8291 151.467,48.0705 154.6,47.344 157.733,46.6494 160.867,45.9867 164,45.3557 167.133,44.7564 170.267,44.1886 173.4,43.6523 176.533,43.1473 179.667,42.6735 182.8,42.231 185.933,41.8195 189.067,41.439 192.2,41.0894 195.333,40.7706 198.467,40.4825 201.6,40.2251 204.733,39.9982 207.867,39.8019 211,39.6359 214.133,39.5003 217.267,39.3949 220.4,39.3197 223.533,39.2747 226.667,39.2597 229.8,39.2747 232.933,39.3196 236.067,39.3943 239.2,39.4988 242.333,39.6331 245.467,39.7971 248.6,39.9906 251.733,40.2137 254.867,40.4663 258,40.7483 261.133,41.0598 264.267,41.4005 267.4,41.7706 270.533,42.1699 273.667,42.5984 276.8,43.0561 279.933,43.5428 283.067,44.0587 286.2,44.6035 289.333,45.1774 292.467,45.7802 295.6,46.4118 298.733,47.0724 301.867,47.7618 305,48.48 308.133,49.227 311.267,50.0027 314.4,50.8072 317.533,51.6403 320.667,52.5021 323.8,53.3925 326.933,54.3115 330.067,55.2592 333.2,56.2353 336.333,57.2401 339.467,58.2733 342.6,59.3351 345.733,60.4254 348.867,61.5441 352,62.6913 355.133,63.867 358.267,65.0711 361.4,66.3036 364.533,67.5646 367.667,68.854 370.8,70.1718 373.933,71.518 377.067,72.8925 380.2,74.2955 383.333,75.7269 386.467,77.1867 389.6,78.6749 392.733,80.1914 395.867,81.7364 399,83.3098 402.133,84.9116 405.267,86.5418 408.4,88.2004 411.533,89.8875 414.667,91.603 417.8,93.347 420.933,95.1195 424.067,96.9204 427.2,98.7499 430.333,100.608 433.467,102.494 436.6,104.409 439.733,106.353 442.867,108.325 446,110.326 449.133,112.356 452.267,114.414 455.4,116.501 458.533,118.616 461.667,120.761 464.8,122.934 467.933,125.136 471.067,127.366 474.2,129.626 477.333,131.915 480.467,134.232 483.6,136.579 486.733,138.954 489.867,141.359 493,143.793 496.133,146.256 499.267,148.748 502.4,151.269 505.533,153.82 508.667,156.399 511.8,159.009 514.933,161.648 518.067,164.316 521.2,167.014 524.333,169.741 527.467,172.498 530.6,175.285 533.733,178.101 536.867,180.948 540,183.824" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><circle cx="226.7" cy="39.3" r="5" fill="#2fa84f"/><text x="226.667" y="65.2597" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ケリー基準：10%</text><circle cx="383.3" cy="75.7" r="4" fill="#e5484d"/><text x="391.333" y="66.5714" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">約20%（ケリー基準の約2倍）を</text><text x="391.333" y="100.571" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">超えると、資産は減っていく</text><text x="305" y="238" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">1回に賭ける資金の割合 f</text><text transform="rotate(-90 14 115)" x="14" y="115" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">1回あたりの資産の成長率（対数）</text><text x="310" y="16" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">勝率40%・RR 1:2 の場合（期待値はプラス）</text>
</svg>
</figure>

## 4. 「破産確率」という考え方

- **破産確率（Risk of Ruin）**は、**資金が、ある水準まで減ってしまう確率**を表す概念です。
- 大まかには、**勝率・RR・1回のリスク(%)の組み合わせ**で決まります。**1回のリスクを大きくするほど、破産確率は急激に上がります**。
- 目安として、**勝率50%、RR1:1の手法で、1回のリスクを資金の10%にすると、資金が半分になる確率は、無視できない水準**になるとされます（具体的な数値は前提条件で変わるため、ここでは概念のみ示します）。
- **「期待値がプラスだから、いくら賭けても最終的には勝つ」というのは誤り**です。**賭け金が大きすぎれば、期待値がプラスでも、破産する確率は0にはなりません**。

## 5. 実務的な資金管理のルール（目安）

| ルール | 内容 |
| --- | --- |
| **1回のリスクを資金の1〜2%に抑える** | シミュレーション研究で、連敗時の資金の減り方が、現実的な範囲に収まる水準とされる目安 |
| **1日・1週間の損失上限を決める** | 例：1日の損失が資金の3%、1週間で6%に達したら、それ以上は取引しない |
| **連敗時は賭け金を減らす** | 例：3連敗したら、1回のリスクを半分にする |
| **資金が増えたら、賭け金も見直す（複利）** | 固定額ではなく、**その時点の資金に対する割合**で数量を決める |
| **証拠金維持率に余裕を持たせる**（FX・CFD・レバレッジ商品） | 実効レバレッジを抑え、ロスカットまでの余裕を確保する（[FX損益計算機](./fx-calc.html)、[CFD損益計算機](./cfd-calc.html)） |

## 6. 固定額 vs 固定比率

| 方式 | 内容 | 特徴 |
| --- | --- | --- |
| **固定額** | 毎回、同じ金額をリスクにする | 資金が減っても、賭け金が変わらないため、**連敗時に、相対的なリスクが増える** |
| **固定比率**（推奨） | 毎回、**その時点の資金に対する一定割合**をリスクにする | 資金が減れば、賭け金も自動的に減る。**理論上、資金がゼロに近づいても、ゼロにはならない**（複利的な減り方） |

- 多くの資金管理の考え方は、**固定比率方式**を基本にしています。

## 注意

- 上記は、**数学的な性質・一般的な目安**であり、**特定の手法の成果を保証するものではありません**。
- **勝率・RRの推定を誤れば、どのルールも前提から崩れます**。[リスクリワード計算機](./risk-reward.html)で自分の手法を記録し、実測値から見直すことが基本です。

## 関連ページ
- [ATRを使った資金管理（機械的なポジションサイズと損切り）](./atr-sizing.html)
- [リスクリワード計算機（数量・必要勝率・期待値）](./risk-reward.html)
- [投資心理学（認知バイアス一覧と対策）](./psychology.html)
- [NISAの出口戦略（いつ売るか・取り崩し方）](./nisa-exit.html)
- [FX損益計算機](./fx-calc.html)
- [CFD損益計算機](./cfd-calc.html)

> **注意**：本ページは、計算の学習・確認用の整理で、投資の勧誘や助言ではありません。投資は、元本を超える損失につながる可能性があります。

[← 投資情報に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
