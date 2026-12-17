---
layout: default
title: HDDの仕組み（磁気で記録する）
parent: PCのストレージ（HDD・SSD）
grand_parent: PC・ハードウェア
nav_order: 1
date: 2026-12-07
---

# HDDの仕組み（磁気で記録する）

> **HDD（Hard Disk Drive、ハードディスク）は回転する円盤に、磁気でデータを記録する装置**です。**ヘッドが円盤の上を動いて、読み書き**をします。**機械的な動きがあるため、SSDより遅く、衝撃に弱い**一方、**容量あたりの価格が安い**のが特徴です。

## 1. 構造

| 部品 | 役割 |
| --- | --- |
| **プラッタ（円盤）** | **磁性体を塗った円盤**。**複数枚を重ねる**ことが多い。**毎分5,400回転や7,200回転**（製品による）で回る |
| **スピンドルモーター** | **プラッタを回す** |
| **ヘッド** | **磁気で読み書きをする**。**円盤の表面から、ごくわずかな隙間（ナノメートル単位）で浮いて動く** |
| **アクチュエータ（アーム）** | **ヘッドを円盤の外側と内側の間で動かす** |
| **制御基板** | **全体を制御し、パソコンとやり取りする** |
| **キャッシュメモリ** | **読み書きを一時的に溜めて、速度を補う** |

- **ヘッドは、円盤の回転でできる空気の流れによって浮いています**（**円盤が止まっているときは、安全な位置に退避する**）。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 720 300" style="width:100%;max-width:720px;height:auto" role="img" aria-label="HDDの内部構造（上から見た図）">
<circle cx="150" cy="150" r="120" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.05"/><circle cx="150" cy="150" r="95" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.5"/><circle cx="150" cy="150" r="70" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.5"/><circle cx="150" cy="150" r="45" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.5"/><circle cx="150" cy="150" r="18" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.3"/><line x1="330" y1="250" x2="222" y2="176" stroke="currentColor" stroke-width="9" stroke-linecap="round"/><circle cx="330" cy="250" r="14" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.25"/><rect x="213" y="169" width="18" height="14" rx="2" fill="#e5484d" stroke="none"/><polyline points="210,46 442,30" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="450" y="34" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">プラッタ（円盤）</text><text x="450" y="50" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">磁性体を塗った円盤。高速で回る</text><polyline points="166,144 442,88" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="450" y="92" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">スピンドル（回転軸）</text><text x="450" y="108" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">モーターで、プラッタを回す</text><polyline points="239,118 442,146" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="450" y="150" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">トラック</text><text x="450" y="166" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">円盤上の同心円状の記録位置</text><polyline points="231,173 442,204" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="450" y="208" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ヘッド（赤）</text><text x="450" y="224" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">磁気で読み書き。円盤に触れず、わずかに浮く</text><polyline points="344,250 442,262" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="450" y="266" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アーム（アクチュエータ）</text><text x="450" y="282" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">ヘッドを円盤の内外へ動かす</text>
</svg>
</figure>

## 2. 記録のしくみ
- **磁性体の小さな領域の磁石の向き（N極・S極）**で、**0と1**を記録します。
- **書き込み**：**ヘッドが電流で磁界を作り、その部分の磁化の向きを変える**。
- **読み込み**：**ヘッドが、通過する部分の磁界の向きを検出する**。
- **記録の方式**：**現在は垂直磁気記録（磁石の向きを円盤に垂直にする。高密度にできる）が一般的**。

### 2-1. 円盤上の配置
- **トラック**：**円盤の同心円の記録の列**。
- **セクタ**：**トラックを細かく区切った記録の単位**（**4KBなど**）。
- **シリンダ**：**複数のプラッタの同じ位置のトラックの集まり**。

## 3. 読み書きの流れと速度
1. **目的のデータの位置まで、アームでヘッドを動かす（シーク）**。
2. **円盤が回って、目的のセクタがヘッドの下に来るのを待つ（回転待ち）**。
3. **データを読む、または書く**。

- **この機械的な動き（シークと回転待ち）に、数ミリ秒かかる**ため、**細かいデータをたくさん読むときに遅くなる**。
- **連続した大きなデータなら、速度が出る**（**目安：毎秒100〜250MB程度**）。
- **回転数が高いほど、回転待ちが短く、速い**（**7,200回転のほうが5,400回転より速い。消費電力・音は大きい**）。

## 4. 種類・技術

| 項目 | 内容 |
| --- | --- |
| **CMRとSMR** | **CMRは、トラックを重ねずに書く方式**。**SMR（瓦記録）は、トラックを瓦のように重ねて、容量を増やす方式で、書き換えが遅くなることがある** |
| **ヘリウム封入** | **空気より軽いヘリウムを封入して、抵抗を減らし、プラッタを増やせる（大容量機）** |
| **接続方式** | **SATA（一般向け）、SAS（サーバー向け）** |
| **2.5インチと3.5インチ** | **3.5インチはデスクトップ用で大容量、2.5インチはノートPC・外付け用** |

## 5. 壊れる原因と予兆
- **衝撃・振動**：**動作中に落とす・ぶつけるとヘッドが円盤に接触（ヘッドクラッシュ）して、傷がつく**。
- **熱・ほこり・湿気**：**部品の劣化や故障の原因**。
- **摩耗**：**モーターの軸受け、ヘッドの動きなど、長時間使うと劣化する**。
- **予兆**：**異音（カチカチ、ガリガリ、キーン）、読み込みが遅くなる、ファイルが開けない、フリーズする、S.M.A.R.T.の警告**。

## 6. 特徴のまとめ

| 利点 | 欠点 |
| --- | --- |
| **容量あたりの価格が安い** | **SSDより遅い** |
| **大容量（数十TBクラスもある）** | **衝撃・振動に弱い** |
| **データを書き換えても、書き込み回数の上限がない** | **音・熱・消費電力がある** |

## 関連ページ
- [PCのストレージ（HDD・SSD）](./)
- [SSDの仕組み](./ssd.html)
- [ストレージの寿命と確認・バックアップ](./lifespan.html)

[← PCのストレージに戻る](./)

> 回転数・速度などの数字は一般的な目安です。製品によって違います。

---

© 2026 shunchama. Built with GitHub Pages.

