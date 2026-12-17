---
layout: default
title: DEX（分散型取引所）とは
parent: 投資情報
nav_order: 14
date: 2026-12-05
---

# DEX（分散型取引所）とは

> **DEX（Decentralized Exchange、分散型取引所）は、ブロックチェーン上のプログラム（スマートコントラクト）で動く暗号資産の取引所**です。**運営会社が利用者の資産を預からず、利用者が自分のウォレットで資産を管理したまま、直接売買**できます。

## 1. CEXとの違い
**CEX（Centralized Exchange、中央集権型取引所）**は、**会社が運営する、一般的な取引所**（**日本の暗号資産交換業者など**）です。

| 項目 | CEX（中央集権型） | DEX（分散型） |
| --- | --- | --- |
| **運営** | **会社** | **プログラム（コード）。開発・運営の団体はあることが多い** |
| **資産の管理** | **取引所が預かる**（口座） | **利用者のウォレット（自己管理）** |
| **口座開設・本人確認** | **必要** | **一般に不要**（**ウォレットを接続するだけ**） |
| **取り扱い銘柄** | **取引所が審査して上場** | **誰でも上場（プール作成）できる**ため、**非常に多いが、危険な銘柄も混じる** |
| **手数料** | **取引手数料** | **スワップ手数料＋ブロックチェーンの手数料（ガス代）** |
| **主なリスク** | **取引所の破綻・ハッキング・出金停止** | **スマートコントラクトの欠陥、詐欺トークン、利用者の操作ミス** |
| **利用者保護** | **規制や登録のもとで運営されることが多い** | **規制の枠外のことが多く、自己責任** |

## 2. 仕組み：AMM（自動マーケットメーカー）
- **従来の取引所は、買い注文と売り注文を並べた「板」で価格が決まります**。
- **多くのDEXは、板の代わりに「流動性プール」と数式で価格を決める、AMM（Automated Market Maker）型**です。
- **代表的な式はx × y ＝ k**（**xとyは、プールにある2種類のトークンの量、kは一定の値**）。

**例**：**プールに「ETH 100個」と「USDC 20万個」があるとします（k＝2,000万）**。
1. **誰かがETHを買う（USDCを入れてETHを引き出す）とプールのETHが減り、USDCが増える**。
2. **kを保つため、ETHの価格が上がる**。**買う量が大きいほど、価格が不利に動く（スリッページ）**。

**例の価格の動き**（`x × y ＝ k`の曲線の上を取引で動く）：

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 640 300" style="width:100%;max-width:640px;height:auto" role="img" aria-label="AMMの曲線 x×y=k と、取引による価格の変化">
<line x1="70" y1="250.0" x2="400" y2="250.0" stroke="currentColor" stroke-opacity="0.15"/><text x="64" y="254" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">120k</text><line x1="70" y1="208.2" x2="400" y2="208.2" stroke="currentColor" stroke-opacity="0.15"/><text x="64" y="212.182" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">160k</text><line x1="70" y1="166.4" x2="400" y2="166.4" stroke="currentColor" stroke-opacity="0.15"/><text x="64" y="170.364" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">200k</text><line x1="70" y1="124.5" x2="400" y2="124.5" stroke="currentColor" stroke-opacity="0.15"/><text x="64" y="128.545" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">240k</text><line x1="70" y1="82.7" x2="400" y2="82.7" stroke="currentColor" stroke-opacity="0.15"/><text x="64" y="86.7273" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">280k</text><line x1="70" y1="40.9" x2="400" y2="40.9" stroke="currentColor" stroke-opacity="0.15"/><text x="64" y="44.9091" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">320k</text><text x="70" y="266" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">60</text><text x="152.5" y="266" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">80</text><text x="235" y="266" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">100</text><text x="317.5" y="266" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">120</text><text x="400" y="266" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">140</text><polyline points="70,20 70,250 400,250" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="70,26.9697 72.0625,29.8497 74.125,32.6826 76.1875,35.4693 78.25,38.2111 80.3125,40.9091 82.375,43.5642 84.4375,46.1775 86.5,48.75 88.5625,51.2826 90.625,53.7762 92.6875,56.2318 94.75,58.6501 96.8125,61.0321 98.875,63.3786 100.938,65.6902 103,67.9679 105.062,70.2123 107.125,72.4242 109.188,74.6043 111.25,76.7532 113.312,78.8717 115.375,80.9603 117.438,83.0197 119.5,85.0505 121.562,87.0533 123.625,89.0286 125.688,90.9771 127.75,92.8993 129.812,94.7956 131.875,96.6667 133.938,98.5129 136,100.335 138.062,102.133 140.125,103.908 142.188,105.66 144.25,107.389 146.312,109.097 148.375,110.783 150.438,112.447 152.5,114.091 154.562,115.714 156.625,117.318 158.688,118.901 160.75,120.466 162.812,122.011 164.875,123.538 166.938,125.046 169,126.537 171.062,128.01 173.125,129.465 175.188,130.904 177.25,132.326 179.312,133.731 181.375,135.12 183.438,136.494 185.5,137.851 187.562,139.194 189.625,140.521 191.688,141.833 193.75,143.131 195.812,144.415 197.875,145.684 199.938,146.94 202,148.182 204.062,149.41 206.125,150.626 208.188,151.828 210.25,153.017 212.312,154.194 214.375,155.359 216.438,156.511 218.5,157.652 220.562,158.78 222.625,159.897 224.688,161.002 226.75,162.096 228.812,163.18 230.875,164.252 232.938,165.313 235,166.364 237.062,167.404 239.125,168.434 241.188,169.454 243.25,170.463 245.312,171.463 247.375,172.454 249.438,173.434 251.5,174.406 253.562,175.368 255.625,176.32 257.688,177.264 259.75,178.199 261.812,179.125 263.875,180.042 265.938,180.951 268,181.852 270.062,182.744 272.125,183.628 274.188,184.504 276.25,185.372 278.312,186.232 280.375,187.084 282.438,187.929 284.5,188.766 286.562,189.596 288.625,190.418 290.688,191.233 292.75,192.041 294.812,192.842 296.875,193.636 298.938,194.423 301,195.204 303.062,195.977 305.125,196.744 307.188,197.505 309.25,198.259 311.312,199.007 313.375,199.748 315.438,200.483 317.5,201.212 319.562,201.935 321.625,202.652 323.688,203.363 325.75,204.069 327.812,204.768 329.875,205.462 331.938,206.15 334,206.833 336.062,207.51 338.125,208.182 340.188,208.848 342.25,209.509 344.312,210.165 346.375,210.816 348.438,211.462 350.5,212.102 352.562,212.738 354.625,213.369 356.688,213.994 358.75,214.615 360.812,215.232 362.875,215.843 364.938,216.45 367,217.052 369.062,217.65 371.125,218.243 373.188,218.832 375.25,219.417 377.312,219.997 379.375,220.572 381.438,221.144 383.5,221.711 385.562,222.274 387.625,222.833 389.688,223.388 391.75,223.939 393.812,224.486 395.875,225.029 397.938,225.569 400,226.104" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polyline points="229,164.364 201.75,145.131" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="201.75,145.131 209.6,146.4 205.6,152.1" fill="currentColor" stroke="none"/><circle cx="235.0" cy="166.4" r="5" fill="currentColor"/><circle cx="193.8" cy="143.1" r="5" fill="#e5484d"/><text x="241" y="192.364" text-anchor="end" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">取引前：ETH 100個・USDC 20万</text><text x="205.75" y="131.131" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">取引後：ETH 90個・USDC 約22.2万</text><text x="235" y="288" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">プール内のETHの量（x）</text><text transform="rotate(-90 14 135)" x="14" y="135" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">USDCの量（y）</text><text x="430" y="60" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">x × y ＝ k（一定）</text><text x="430" y="86" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ETHを10個買うと</text><text x="430" y="106" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">約22,222 USDC を支払う</text><text x="430" y="126" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">（平均 約2,222／個）</text><text x="430" y="146" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none"></text><text x="430" y="166" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">取引前の価格：2,000／個</text><text x="430" y="186" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">取引後の価格：約2,469／個</text><text x="430" y="206" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">→ 価格が不利に動く</text><text x="430" y="226" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">　（スリッページ）</text>
</svg>
</figure>

- **流動性提供者（LP）**：**2種類のトークンをプールに預け、取引手数料の一部を受け取る人**。
- **非永続的損失（インパーマネント・ロス）**：**預けたトークンの価格比が変わると、単に持っていた場合より価値が減る現象**。**LPのリスク**。
- **集中流動性**：**価格帯を指定して資金を集中させ、効率を上げる仕組み**（Uniswap v3で導入）。

**板（オーダーブック）型のDEX**もあります（**注文をブロックチェーン上または近い仕組みで処理**）。**パーペチュアル（無期限先物）に特化したDEXも登場**しています。

## 3. 代表的なDEX

| 名称 | 特徴 |
| --- | --- |
| **Uniswap（ユニスワップ）** | **最大手の一つのAMM型DEX**。**v3で集中流動性、2025年1月のv4で「hooks（カスタマイズ可能な機能）」を導入** |
| **PancakeSwap** | **BNBチェーンを中心とするDEX** |
| **Curve** | **ステーブルコイン同士の交換に強いDEX** |
| **Raydium、Jupiter** | **Solana（ソラナ）上のDEX・集約サービス** |
| **Hyperliquid、dYdXなど** | **板型・無期限先物に特化したDEX** |

- **取引高**：**第三者の集計では、Uniswapが取引量で1位とされる**（**30日間の取引量が約375億ドルとの集計もある**）。**集計サイトや期間によって数字が違います**。**最新値は、DefiLlamaなどの集計サイトで確認してください**。

## 4. 使い方の流れ（概要）
1. **ウォレット（例：MetaMask）を作る**（**秘密鍵・シードフレーズは絶対に他人に教えない**）。
2. **使うブロックチェーンのトークン（ETHなど）をガス代用に用意する**。
3. **DEXのサイトにウォレットを接続する**。
4. **交換するトークンと数量を選ぶ**。**スリッページ、手数料、レートを確認して、承認（署名）する**。

## 5. リスクと注意点
- **スマートコントラクトの欠陥・ハッキング**：**プログラムにバグがあると、資金が失われる可能性**。
- **詐欺トークン（ラグプルなど）**：**誰でもプールを作れるため、価値のない・売れないトークンがある**。
- **フィッシング・偽サイト**：**本物そっくりのサイトに、ウォレットを接続させて資産を抜く手口**。**「承認（approve）」の内容をよく確認する**。
- **スリッページ・MEV（サンドイッチ攻撃）**：**注文が見られて、不利な価格で約定させられることがある**。
- **ガス代**：**混雑すると高くなる**。
- **規制・税**：**日本では、暗号資産の売買益は課税の対象**（**取り扱いは、国税庁や最新の税制を確認**）。**DEXの法的な位置づけは、国によって議論の途中**。
- **元本保証はありません**。**価格の変動は大きい**。

## 6. DEXの利点
- **自分で資産を管理できる**（**取引所の破綻の影響を受けにくい**）。
- **新しいトークンにも、すぐアクセスできる**。
- **24時間365日、取引できる**。
- **ほかのDeFi（貸借・運用）のサービスと組み合わせられる**。

> **注意**：**本記事は一般的な解説で、投資の勧誘や助言ではありません**。**暗号資産は価格変動・詐欺・技術のリスクが大きい**ため、**自己責任・少額から**が原則です。**数字は第三者の集計にもとづきます**。

## 出典・参考
- [DEXとは：分散型取引所完全ガイド（DEXTools）](https://www.dextools.io/tutorials/what-is-a-dex-decentralized-exchange-complete-guide-2026-ja)
- [Uniswap：世界最大の分散型取引所の仕組み（Plisio）](https://plisio.net/ja/crypto/uniswap)
- [DeFiLlama（取引量の集計サイト）](https://defillama.com/dexs)

## 関連ページ
- [ETFとは・日銀のETF買い入れ](./etf.html)
- [投資用語集](./glossary/)

[← 投資情報に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
