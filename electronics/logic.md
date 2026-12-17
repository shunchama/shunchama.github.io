---
layout: default
title: 7. 論理回路
parent: 電子工作
nav_order: 7
date: 2026-12-17
---

# 7. 論理回路（ゲート・真理値表・加算器・フリップフロップ）

**論理回路**は、**0と1（偽と真）だけを扱う回路**で、**コンピュータの計算と記憶の土台**です。**ANDやORなどの「ゲート」を組み合わせて**、足し算やデータの保持ができる。

> このページの真理値表・計算例は**すべて、スクリプトで総当たりして確認**したものです（ド・モルガンの法則、加算器の全パターンなど）。

## デジタルとは

- **アナログ**：電圧が連続的に変わる（音量、温度のセンサー値など）。
- **デジタル**：**「低い（Low、0）」と「高い（High、1）」の2つの状態だけ**で扱う。**ノイズに強く、正確に、コピー・計算できる**。
- **電圧のしきい値**で0と1を判定する。**たとえば、3.3V系の回路では、おおむね0V付近を0、3.3V付近を1**とする（**境界の値は、ICの種類で決まっている**。**データシートで確認**）。

## 基本のゲート

ゲートは次のような**図記号（MIL記号）**で描きます。**出力側の小さな丸（○）は反転**を表します。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 640 240" style="width:100%;max-width:640px;height:auto" role="img" aria-label="基本ゲートの記号">
<path d="M40,20 L70,40 L40,60 Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="74" cy="40" r="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="22,40 40,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="78,40 96,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="59" y="86" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">NOT</text><text x="59" y="104" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">Y = !A</text><path d="M200,20 H220 A20,20 0 0 1 220,60 H200 Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="182,30 200,30" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="182,50 200,50" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="240,40 258,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="220" y="86" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">AND</text><text x="220" y="104" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">Y = A & B</text><path d="M360,20 C375,20 392,26 404,40 C392,54 375,60 360,60 C368,48 368,32 360,20Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="346.609,30 364.609,30" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="346.609,50 364.609,50" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="404,40 422,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="384.304" y="86" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">OR</text><text x="384.304" y="104" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">Y = A | B</text><path d="M520,20 C535,20 552,26 564,40 C552,54 535,60 520,60 C528,48 528,32 520,20Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M514,20 C522,32 522,48 514,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="500.609,30 518.609,30" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="500.609,50 518.609,50" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="564,40 582,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="541.304" y="86" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">XOR</text><text x="541.304" y="104" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">Y = A ^ B</text><path d="M40,130 H60 A20,20 0 0 1 60,170 H40 Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="84" cy="150" r="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="22,140 40,140" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="22,160 40,160" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="88,150 106,150" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="64" y="196" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">NAND</text><text x="64" y="214" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">Y = !(A & B)</text><path d="M200,130 C215,130 232,136 244,150 C232,164 215,170 200,170 C208,158 208,142 200,130Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="248" cy="150" r="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="186.609,140 204.609,140" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="186.609,160 204.609,160" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="252,150 270,150" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="228.304" y="196" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">NOR</text><text x="228.304" y="214" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">Y = !(A | B)</text><path d="M360,130 C375,130 392,136 404,150 C392,164 375,170 360,170 C368,158 368,142 360,130Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M354,130 C362,142 362,158 354,170" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="408" cy="150" r="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="340.609,140 358.609,140" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="340.609,160 358.609,160" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="412,150 430,150" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="385.304" y="196" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">XNOR</text><text x="385.304" y="214" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">Y = !(A ^ B)</text>
</svg>
</figure>


| 名前 | 式（記号） | 意味 |
| --- | --- | --- |
| **NOT** | `!A`、`¬A` | **反転**（0なら1、1なら0） |
| **AND** | `A & B`、`A・B` | **両方が1のときだけ、1** |
| **OR** | `A | B`、`A + B` | **どちらかが1なら、1** |

| A | B | AND | OR | XOR | NAND | NOR | XNOR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |

| 派生ゲート | 意味 |
| --- | --- |
| **NAND** | **ANDの反転**（両方が1のときだけ0） |
| **NOR** | **ORの反転**（どちらも0のときだけ1） |
| **XOR**（排他的論理和） | **2つが、異なるときだけ1** |
| **XNOR** | **XORの反転**（2つが、同じときだけ1） |

- **NOT**は入力が1つ、他は入力が2つ（それ以上のものもある）。
- 2入力の論理関数は**全部で16種類**（2の（2の2乗）乗）。3入力なら256種類。

## ブール代数の法則

| 法則 | 式 |
| --- | --- |
| 交換 | `A & B = B & A`、`A | B = B | A` |
| 分配 | `A & (B | C) = (A & B) | (A & C)`、`A | (B & C) = (A | B) & (A | C)` |
| 吸収 | `A | (A & B) = A`、`A & (A | B) = A` |
| **ド・モルガンの法則** | **`!(A & B) = !A | !B`**、**`!(A | B) = !A & !B`** |

- **ド・モルガンの法則**は、**「全体の否定は各項を否定して、ANDとORを入れ替える」**。**条件式の整理**（プログラミングの`if`の書き換えなど）でも、よく使う。
- XORは、`A ^ B = (A & !B) | (!A & B)`、あるいは、`(A | B) & !(A & B)`とも書ける。

## NANDだけですべてを作れる

**NAND（またはNOR）だけで、NOT・AND・ORをすべて作れる**（**万能ゲート**）。

| 作るもの | NANDだけでの作り方 |
| --- | --- |
| NOT | `NAND(A, A)` |
| AND | `NAND(NAND(A, B), NAND(A, B))` |
| OR | `NAND(NAND(A, A), NAND(B, B))` |
| XOR | **NAND4個**：`n = NAND(A, B)`、`NAND(NAND(A, n), NAND(B, n))` |

**XORをNAND4個で作る回路**（`n = NAND(A, B)`を2つのゲートで共有）：

<figure style="margin:1em 0;text-align:center">
<svg viewBox="-20 0 580 205" style="width:100%;max-width:580px;height:auto" role="img" aria-label="NANDゲート4個で作るXOR">
<path d="M110,90 H130 A20,20 0 0 1 130,130 H110 Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="154" cy="110" r="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M230,30 H250 A20,20 0 0 1 250,70 H230 Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="274" cy="50" r="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M230,150 H250 A20,20 0 0 1 250,190 H230 Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="274" cy="170" r="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M350,90 H370 A20,20 0 0 1 370,130 H350 Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="394" cy="110" r="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="14" y="44" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">A</text><text x="14" y="184" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">B</text><polyline points="20,40 230,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="60" cy="40" r="3.5" fill="currentColor"/><polyline points="60,40 60,100 110,100" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="20,180 230,180" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="80" cy="180" r="3.5" fill="currentColor"/><polyline points="80,180 80,120 110,120" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="158,110 185,110" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="185" cy="110" r="3.5" fill="currentColor"/><polyline points="185,110 185,60 230,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="185,110 185,160 230,160" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="278,50 310,50 310,100 350,100" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="278,170 325,170 325,120 350,120" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="398,110 450,110" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="460" y="115" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Y = A ^ B</text><text x="132" y="82" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">NAND</text><text x="252" y="22" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">NAND</text><text x="252" y="142" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">NAND</text><text x="372" y="82" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">NAND</text><text x="197" y="104" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">n</text>
</svg>
</figure>

- **NORについても同様**に、NOT・AND・ORを作れる。
- **実際のICの設計では、NANDで統一すると、部品の種類を減らせる**ことがある。

## 組合せ回路：出力が現在の入力だけで決まる

### 半加算器（1ビットの足し算）

| A | B | 和（Sum） | 桁上げ（Carry） |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

- **和 ＝ A XOR B**、**桁上げ ＝ A AND B**。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="-20 0 480 190" style="width:100%;max-width:480px;height:auto" role="img" aria-label="半加算器の回路図：XORとANDゲート">
<path d="M170,20 C185,20 202,26 214,40 C202,54 185,60 170,60 C178,48 178,32 170,20Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M164,20 C172,32 172,48 164,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M170,110 H190 A20,20 0 0 1 190,150 H170 Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="14" y="34" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">A</text><text x="14" y="144" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">B</text><polyline points="20,30 168.609,30" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="90,30 90,120 170,120" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="90" cy="30" r="3.5" fill="currentColor"/><polyline points="20,140 170,140" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="120,140 120,50 168.609,50" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="120" cy="140" r="3.5" fill="currentColor"/><polyline points="214,40 330,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="340" y="45" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">S（和）</text><polyline points="210,130 330,130" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="340" y="135" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">C（桁上げ）</text><text x="192" y="12" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">XOR</text><text x="190" y="176" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">AND</text>
</svg>
</figure>


### 全加算器（下の桁からの桁上げも、足す）

| A | B | 下からの桁上げ（Cin） | 和（Sum） | 上への桁上げ（Cout） |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

- **和 ＝ A XOR B XOR Cin**
- **Cout ＝ (A AND B) OR (Cin AND (A XOR B))**

<figure style="margin:1em 0;text-align:center">
<svg viewBox="-30 0 680 200" style="width:100%;max-width:680px;height:auto" role="img" aria-label="全加算器のブロック図：半加算器2つとORゲート">
<rect x="120" y="30" width="100" height="80" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="170" y="75" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">半加算器</text><text x="126" y="59" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">A</text><text x="126" y="89" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">B</text><text x="214" y="59" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">S</text><text x="214" y="89" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">C</text><rect x="290" y="30" width="100" height="80" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="340" y="75" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">半加算器</text><text x="296" y="59" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">Cin</text><text x="296" y="89" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">S1</text><text x="384" y="59" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">S</text><text x="384" y="89" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">C</text><path d="M440,130 C455,130 472,136 484,150 C472,164 455,170 440,170 C448,158 448,142 440,130Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="14" y="59" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">A</text><text x="14" y="89" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">B</text><text x="14" y="14" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Cin</text><polyline points="20,55 120,55" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="20,85 120,85" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="20,10 270,10 270,55 290,55" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="220,55 245,55 245,85 290,85" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="220,85 232,85 232,160 444.609,160" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="390,85 415,85 415,140 444.609,140" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="390,55 520,55" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="530" y="60" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Sum（和）</text><polyline points="484,150 520,150" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="530" y="155" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Cout（桁上げ）</text><text x="462" y="124" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">OR</text>
</svg>
</figure>


### 4ビットの加算器

- **全加算器を4つ、桁上げでつなぐ**（**リップルキャリー加算器**）。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 770 216" style="width:100%;max-width:770px;height:auto" role="img" aria-label="4ビットのリップルキャリー加算器">
<rect x="540" y="60" width="110" height="70" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="595" y="100" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">全加算器</text><polyline points="570,20 570,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="620,20 620,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="570" y="14" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">A0</text><text x="620" y="14" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">B0</text><polyline points="595,130 595,170" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="595" y="188" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">S0</text><text x="546" y="92" text-anchor="start" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">Cout</text><text x="644" y="92" text-anchor="end" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">Cin</text><rect x="390" y="60" width="110" height="70" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="445" y="100" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">全加算器</text><polyline points="420,20 420,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="470,20 470,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="420" y="14" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">A1</text><text x="470" y="14" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">B1</text><polyline points="445,130 445,170" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="445" y="188" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">S1</text><text x="396" y="92" text-anchor="start" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">Cout</text><text x="494" y="92" text-anchor="end" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">Cin</text><rect x="240" y="60" width="110" height="70" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="295" y="100" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">全加算器</text><polyline points="270,20 270,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="320,20 320,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="270" y="14" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">A2</text><text x="320" y="14" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">B2</text><polyline points="295,130 295,170" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="295" y="188" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">S2</text><text x="246" y="92" text-anchor="start" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">Cout</text><text x="344" y="92" text-anchor="end" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">Cin</text><rect x="90" y="60" width="110" height="70" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="145" y="100" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">全加算器</text><polyline points="120,20 120,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="170,20 170,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="120" y="14" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">A3</text><text x="170" y="14" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">B3</text><polyline points="145,130 145,170" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="145" y="188" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">S3</text><text x="96" y="92" text-anchor="start" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">Cout</text><text x="194" y="92" text-anchor="end" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">Cin</text><polyline points="540,95 500,95" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="390,95 350,95" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="240,95 200,95" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="650,95 670,95" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="676" y="100" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Cin = 0</text><polyline points="90,95 60,95" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="54" y="100" text-anchor="end" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Cout</text><text x="595" y="206" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">（最下位ビット）</text><text x="145" y="206" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">（最上位ビット）</text>
</svg>
</figure>

- **例**：`1011`（11）＋ `0110`（6）＝ **`1 0001`（17）**。**4ビットに収まらない最上位の桁上げ（キャリー）が1になる**。
- **例**：`1111`（15）＋ `0001`（1）＝ `1 0000`（16）。**4ビットだけを見ると0に戻る**（**桁あふれ**）。
- **0〜15の全組合せ（桁上げ入力が0と1の場合を含めた、512通り）で、正しく加算できる**ことを確認済み。

### マルチプレクサとデコーダ

| 回路 | 役割 | 式・動作 |
| --- | --- | --- |
| **マルチプレクサ**（2入力） | **選択信号Sで、AかBを選んで出力** | `Y = (!S & A) | (S & B)`（S=0ならA、S=1ならB） |
| **デコーダ**（2→4） | **2ビットの入力を4本のうち1本の出力に変換** | 下の表 |

| A1 | A0 | Y0 | Y1 | Y2 | Y3 |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 0 | 1 |

- **デコーダは、メモリのアドレス選択などに使う**。

## 順序回路：過去の状態も、出力に影響する

**状態を記憶できる回路**。**フィードバック（出力を入力に戻す）**で実現する。

### SRラッチ（NORゲート2個）

| S（セット） | R（リセット） | 動作 | Q |
| --- | --- | --- | --- |
| 0 | 0 | **前の状態を保持** | 変わらない |
| 1 | 0 | **セット** | 1 |
| 0 | 1 | **リセット** | 0 |
| 1 | 1 | **禁止**（QとQ̄が、両方0になり、矛盾。**0, 0に戻したとき、状態が不定**になる） | — |

**NORゲート2個を出力と入力で、たすき掛けにつなぐ**と状態を保持できます。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 360 180" style="width:100%;max-width:360px;height:auto" role="img" aria-label="NORゲート2個で作るSRラッチ">
<path d="M120,20 C135,20 152,26 164,40 C152,54 135,60 120,60 C128,48 128,32 120,20Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="168" cy="40" r="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M120,100 C135,100 152,106 164,120 C152,134 135,140 120,140 C128,128 128,112 120,100Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="168" cy="120" r="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="14" y="34" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">R</text><text x="14" y="134" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">S</text><polyline points="20,30 124.609,30" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="20,130 124.609,130" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="172,40 300,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="205" cy="40" r="3.5" fill="currentColor"/><text x="310" y="45" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Q</text><polyline points="172,120 300,120" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="225" cy="120" r="3.5" fill="currentColor"/><text x="310" y="125" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Q̄</text><polyline points="205,40 205,90 100,90 100,110 124.609,110" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="225,120 225,70 90,70 90,50 124.609,50" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="146" y="16" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">NOR</text><text x="146" y="166" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">NOR</text>
</svg>
</figure>

- **シミュレーションでの確認**：S=1,R=0 → Q=1。S=0,R=0 → Q=1のまま（保持）。S=0,R=1 → Q=0。S=0,R=0 → Q=0のまま（保持）。S=1,R=1 → Q=0、Q̄=0（禁止状態）。

### Dフリップフロップ

- **クロック信号の「立ち上がり（0→1）」の瞬間のD入力の値をQに記憶する**。**次の立ち上がりまで保持**する。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 740 218" style="width:100%;max-width:740px;height:auto" role="img" aria-label="Dフリップフロップの記号とタイミングチャート">
<rect x="70" y="20" width="80" height="80" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="110" y="66" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">D-FF</text><polyline points="50,45 70,45" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="44" y="49" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">D</text><polyline points="50,80 70,80" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="44" y="84" text-anchor="end" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">CLK</text><path d="M70,72 L82,80 L70,88" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="150,45 170,45" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="176" y="49" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Q</text><text x="278" y="48" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">CLK</text><polyline points="290,60 330,60 330,30 370,30 370,60 410,60 410,30 450,30 450,60 490,60 490,30 530,30 530,60 570,60 570,30 610,30 610,60 650,60 650,30 690,30 690,60 720,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="278" y="108" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">D</text><polyline points="290,120 320,120 320,90 440,90 440,120 540,120 540,90 620,90 620,120 720,120" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="278" y="168" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Q</text><polyline points="290,180 330,180 330,150 490,150 490,180 570,180 570,150 650,150 650,180 720,180" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><line x1="330" y1="22" x2="330" y2="190" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="330" y="16" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">↑</text><line x1="410" y1="22" x2="410" y2="190" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="410" y="16" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">↑</text><line x1="490" y1="22" x2="490" y2="190" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="490" y="16" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">↑</text><line x1="570" y1="22" x2="570" y2="190" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="570" y="16" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">↑</text><line x1="650" y1="22" x2="650" y2="190" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="650" y="16" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">↑</text><text x="505" y="208" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">立ち上がり（↑）の瞬間のDの値が、Qに記憶される</text>
</svg>
</figure>

- **クロックに同期して動く**ため、**回路全体のタイミングをそろえられる**。**CPUのレジスタやメモリの基本部品**。

### カウンタ

- **フリップフロップを複数つなぎ、クロックの数を2進数で数える**回路。
- **3ビットカウンタの出力**：`000 → 001 → 010 → 011 → 100 → 101 → 110 → 111 → 000`（8でひと回り）。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 630 276" style="width:100%;max-width:640px;height:auto" role="img" aria-label="3ビット非同期カウンタのタイミングチャート">
<text x="48" y="42" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">CLK</text><polyline points="60,50 90,50 90,24 120,24 120,50 150,50 150,24 180,24 180,50 210,50 210,24 240,24 240,50 270,50 270,24 300,24 300,50 330,50 330,24 360,24 360,50 390,50 390,24 420,24 420,50 450,50 450,24 480,24 480,50 510,50 510,24 540,24 540,50 570,50 570,24 600,24 600,50 600,50" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="48" y="97" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Q0</text><polyline points="60,105 90,105 90,79 150,79 150,105 210,105 210,79 270,79 270,105 330,105 330,79 390,79 390,105 450,105 450,79 510,79 510,105 570,105 570,79 600,79" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="48" y="152" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Q1</text><polyline points="60,160 150,160 150,134 270,134 270,160 390,160 390,134 510,134 510,160 600,160" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="48" y="207" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Q2</text><polyline points="60,215 270,215 270,189 510,189 510,215 600,215" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><line x1="90.0" y1="14" x2="90.0" y2="240" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="120" y="260" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">001</text><line x1="150.0" y1="14" x2="150.0" y2="240" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="180" y="260" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">010</text><line x1="210.0" y1="14" x2="210.0" y2="240" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="240" y="260" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">011</text><line x1="270.0" y1="14" x2="270.0" y2="240" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="300" y="260" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">100</text><line x1="330.0" y1="14" x2="330.0" y2="240" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="360" y="260" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">101</text><line x1="390.0" y1="14" x2="390.0" y2="240" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="420" y="260" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">110</text><line x1="450.0" y1="14" x2="450.0" y2="240" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="480" y="260" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">111</text><line x1="510.0" y1="14" x2="510.0" y2="240" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="540" y="260" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">000</text><line x1="570.0" y1="14" x2="570.0" y2="240" stroke="currentColor" stroke-width="1" stroke-dasharray="4 4"/><text x="600" y="260" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">001</text><text x="75" y="260" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">000</text><text x="48" y="260" text-anchor="end" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">値</text>
</svg>
</figure>

- **ビットが増えるほど、最上位の桁がゆっくり変わる**。**クロックの周波数を2分の1、4分の1…に分ける「分周」にも使う**。

### シフトレジスタ

- **クロックのたびにデータを1ビットずつ、横にずらす**。
- **4ビットのシフトレジスタに、1,0,1,1,0,0,0,0を順に入力**したときの各段階の中身（**左端が最新の入力**）：

```
1000 → 0100 → 1010 → 1101 → 0110 → 0011 → 0001 → 0000
```

**4ビットのシフトレジスタ**（クロックを全段で共有する）：

<figure style="margin:1em 0;text-align:center">
<svg viewBox="-30 0 600 180" style="width:100%;max-width:600px;height:auto" role="img" aria-label="4ビットのシフトレジスタ">
<rect x="80" y="30" width="70" height="70" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="115" y="62" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">D-FF</text><path d="M80,82 L90,90 L80,98" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="88" y="54" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">D</text><text x="142" y="54" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">Q</text><text x="115" y="126" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Q0</text><polyline points="150,50 190,50" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="190" y="30" width="70" height="70" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="225" y="62" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">D-FF</text><path d="M190,82 L200,90 L190,98" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="198" y="54" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">D</text><text x="252" y="54" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">Q</text><text x="225" y="126" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Q1</text><polyline points="260,50 300,50" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="300" y="30" width="70" height="70" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="335" y="62" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">D-FF</text><path d="M300,82 L310,90 L300,98" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="308" y="54" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">D</text><text x="362" y="54" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">Q</text><text x="335" y="126" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Q2</text><polyline points="370,50 410,50" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="410" y="30" width="70" height="70" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="445" y="62" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">D-FF</text><path d="M410,82 L420,90 L410,98" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="418" y="54" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">D</text><text x="472" y="54" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">Q</text><text x="445" y="126" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Q3</text><polyline points="30,160 500,160" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="68,160 68,90 80,90" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="68" cy="160" r="3.5" fill="currentColor"/><polyline points="178,160 178,90 190,90" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="178" cy="160" r="3.5" fill="currentColor"/><polyline points="288,160 288,90 300,90" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="288" cy="160" r="3.5" fill="currentColor"/><polyline points="398,160 398,90 410,90" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="398" cy="160" r="3.5" fill="currentColor"/><text x="24" y="164" text-anchor="end" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">CLK</text><polyline points="20,50 80,50" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="14" y="54" text-anchor="end" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">入力</text><polyline points="480,50 520,50" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="526" y="54" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">出力</text>
</svg>
</figure>

- **シリアル（1本の線）の信号をパラレル（複数の線）に変換する**ときなどに使う。**ESP32やArduinoで、ピン数を増やす「74HC595」**も、この仲間。

## 真理値表ジェネレータ

**式を入力すると真理値表**が出ます。**式を2つ入れると、等価かどうか**を判定します。

- **変数**：`A`〜`F`（**最大6個**）、**定数**：`0`、`1`
- **演算子**：`!`（NOT。`~`も可）、`&`（AND）、`^`（XOR）、`|`（OR）、**括弧**
- **優先順位**：**`!` ＞ `&` ＞ `^` ＞ `|`**（C言語と同じ）

<div id="tt" style="border:1px solid #bbb;border-radius:8px;padding:14px;max-width:760px;background:#fff;color:#222">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px 14px">
<label>式1<br><input id="tt-e1" type="text" value="!(A&B)" style="width:100%;padding:4px;background:#fff;color:#222;font-family:monospace"></label>
<label>式2（任意。比較したいとき）<br><input id="tt-e2" type="text" value="!A|!B" style="width:100%;padding:4px;background:#fff;color:#222;font-family:monospace"></label>
</div>
<p style="margin:10px 0 0"><button id="tt-x1" type="button" style="padding:4px 10px">ド・モルガン</button> <button id="tt-x2" type="button" style="padding:4px 10px">XORの別の式</button> <button id="tt-x3" type="button" style="padding:4px 10px">全加算器の和</button> <button id="tt-x4" type="button" style="padding:4px 10px">多数決</button> <button id="tt-x5" type="button" style="padding:4px 10px">吸収則</button> <button id="tt-x6" type="button" style="padding:4px 10px">等価でない例</button></p>
<div id="tt-out" style="margin-top:12px;border-top:1px solid #ddd;padding-top:10px;line-height:1.8"></div>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i);};
  function parse(src){
    var s=src.replace(/\s+/g,'').toUpperCase(), i=0, vars={};
    function fail(m){throw new Error(m);}
    function primary(){
      var c=s.charAt(i);
      if(c==='') fail('式が途中で終わっています。');
      if(c==='('){ i++; var n=orExpr(); if(s.charAt(i)!==')') fail('括弧が閉じていません。'); i++; return n; }
      if(c==='!'||c==='~'){ i++; return {t:'not',a:primary()}; }
      if(c==='0'||c==='1'){ i++; return {t:'const',v:+c}; }
      if(c>='A'&&c<='F'){ i++; vars[c]=1; return {t:'var',n:c}; }
      fail("使えない文字があります：'"+c+"'（使えるのは A〜F、0、1、! ~ & ^ | と括弧）");
    }
    function andExpr(){ var n=primary(); while(s.charAt(i)==='&'){ i++; n={t:'and',a:n,b:primary()}; } return n; }
    function xorExpr(){ var n=andExpr(); while(s.charAt(i)==='^'){ i++; n={t:'xor',a:n,b:andExpr()}; } return n; }
    function orExpr(){ var n=xorExpr(); while(s.charAt(i)==='|'){ i++; n={t:'or',a:n,b:xorExpr()}; } return n; }
    if(s==='') fail('式が空です。');
    var ast=orExpr();
    if(i<s.length) fail("予期しない文字があります：'"+s.charAt(i)+"'（演算子が足りないか、括弧が多すぎます）");
    return {ast:ast,vars:Object.keys(vars)};
  }
  function ev(n,env){
    switch(n.t){
      case 'const': return n.v;
      case 'var': return env[n.n];
      case 'not': return 1-ev(n.a,env);
      case 'and': return ev(n.a,env)&ev(n.b,env);
      case 'or': return ev(n.a,env)|ev(n.b,env);
      case 'xor': return ev(n.a,env)^ev(n.b,env);
    }
  }
  function run(){
    var out=$('tt-out'), t1=$('tt-e1').value, t2=$('tt-e2').value, p1, p2=null;
    try{
      p1=parse(t1);
      if(t2.trim()!=='') p2=parse(t2);
    }catch(e){ out.innerHTML='<span style="color:#c0201a">⚠ '+e.message+'</span>'; return; }
    var set={}; p1.vars.forEach(function(v){set[v]=1;}); if(p2) p2.vars.forEach(function(v){set[v]=1;});
    var vars=Object.keys(set).sort(), n=vars.length;
    if(n>6){ out.innerHTML='<span style="color:#c0201a">⚠ 変数は最大6個までです。</span>'; return; }
    var rows=1<<n, h='<table style="border-collapse:collapse"><thead><tr>', diff=0, ones1=0;
    vars.forEach(function(v){h+='<th style="padding:2px 10px;border:1px solid #ccc">'+v+'</th>';});
    h+='<th style="padding:2px 10px;border:1px solid #ccc">式1</th>'+(p2?'<th style="padding:2px 10px;border:1px solid #ccc">式2</th>':'')+'</tr></thead><tbody>';
    for(var r=0;r<rows;r++){
      var env={}; vars.forEach(function(v,k){env[v]=(r>>(n-1-k))&1;});
      var a=ev(p1.ast,env), b=p2?ev(p2.ast,env):null;
      if(a===1) ones1++;
      var bad=p2&&a!==b; if(bad) diff++;
      h+='<tr'+(bad?' style="background:#ffe0e0"':'')+'>';
      vars.forEach(function(v){h+='<td style="padding:2px 10px;border:1px solid #ccc;text-align:center">'+env[v]+'</td>';});
      h+='<td style="padding:2px 10px;border:1px solid #ccc;text-align:center"><b>'+a+'</b></td>';
      if(p2) h+='<td style="padding:2px 10px;border:1px solid #ccc;text-align:center"><b>'+b+'</b></td>';
      h+='</tr>';
    }
    h+='</tbody></table>';
    var msg='変数 '+n+' 個、全 '+rows+' 通り。式1が1になる行：<b>'+ones1+'</b> 行。';
    if(p2) msg+='<br>'+(diff===0?'<b style="color:#0a7d2c">2つの式は、すべての入力で一致します（等価）。</b>':'<b style="color:#c0201a">2つの式は、等価ではありません（結果が異なる行：'+diff+' 行。赤く表示）。</b>');
    out.innerHTML=msg+'<div style="margin-top:8px">'+h+'</div>';
  }
  $('tt-e1').addEventListener('input',run); $('tt-e2').addEventListener('input',run);
  function ex(a,b){ $('tt-e1').value=a; $('tt-e2').value=b; run(); }
  $('tt-x1').addEventListener('click',function(){ex('!(A&B)','!A|!B');});
  $('tt-x2').addEventListener('click',function(){ex('A^B','(A|B)&!(A&B)');});
  $('tt-x3').addEventListener('click',function(){ex('A^B^C','');});
  $('tt-x4').addEventListener('click',function(){ex('(A&B)|(B&C)|(A&C)','');});
  $('tt-x5').addEventListener('click',function(){ex('A|(A&B)','A');});
  $('tt-x6').addEventListener('click',function(){ex('A&B','A|B');});
  run();
})();
</script>

## 実際の回路で試す

- **汎用ロジックIC（74シリーズ）**を使うと**ブレッドボードで、ゲートを確かめられる**。**74HC00**（**NAND×4個入り**）、**74HC04**（NOT×6）、**74HC08**（AND×4）、**74HC32**（OR×4）、**74HC86**（XOR×4）など。
- **74HCシリーズはおおむね2〜6V、74LSシリーズは5V専用**（**データシートで電源電圧を確認**）。
- **入力はスイッチ＋プルダウン抵抗（10kΩ程度）**で**0と1を与え**、**出力は、抵抗を入れたLEDで確認**する（[部品](./parts.html)、[LEDの抵抗の計算](./calc.html)）。
- **未使用の入力ピンは浮かせず、GNDか電源につなぐ**（**フローティングだと値が不安定**になり、**発熱や誤動作**の原因になる）。
- **出力から流せる電流は小さい**（数mA程度）。**LEDは抵抗を入れて、小さい電流で光らせる**。**大きな負荷は、トランジスタで駆動**する（[部品](./parts.html)）。

## プログラミングとの対応

- **C言語やJavaScriptのビット演算は論理ゲートと同じ**：`&`（AND）、`|`（OR）、`^`（XOR）、`~`（NOT）。
- **例**：`1100 & 1010 = 1000`、`1100 | 1010 = 1110`、`1100 ^ 1010 = 0110`、`~1100`（4ビットで）`= 0011`。
- 詳しくは、[ビット操作とデータ表現](../prog/c/advanced/bit-tricks.html)を参照。

## まとめ

| 種類 | 出力の決まり方 | 例 |
| --- | --- | --- |
| **組合せ回路** | **現在の入力だけ** | ゲート、加算器、マルチプレクサ、デコーダ |
| **順序回路** | **現在の入力＋過去の状態** | ラッチ、フリップフロップ、カウンタ、シフトレジスタ |

- **基本ゲート（AND・OR・NOT）の組合せで足し算ができ、さらにフリップフロップで記憶ができる**。**CPUは、これらを大量に組み合わせたもの**。

[← 電子工作に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
