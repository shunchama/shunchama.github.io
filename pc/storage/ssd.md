---
layout: default
title: SSDの仕組み（電子を閉じ込めて記録する）
parent: PCのストレージ（HDD・SSD）
grand_parent: PC・ハードウェア
nav_order: 2
date: 2026-12-07
---

# SSDの仕組み（電子を閉じ込めて記録する）

> **SSD（Solid State Drive）はフラッシュメモリ（NAND型）に、電気的にデータを記録する装置**です。**可動部分がなく、速く、衝撃に強い**のが特徴です。**一方で書き換えを繰り返すと、記憶素子が劣化する**という寿命があります。

## 1. 構造

| 部品 | 役割 |
| --- | --- |
| **NANDフラッシュメモリ** | **データを記録するチップ** |
| **コントローラ** | **読み書きを管理する頭脳**（**劣化の分散、エラー訂正など**） |
| **DRAMキャッシュ**（ないモデルもある） | **場所の対応表などを一時的に保持して、速くする** |
| **インターフェース** | **SATA（従来型）、NVMe（PCIe接続の高速な規格）** |
| **形状** | **2.5インチ（SATA）、M.2（基板型。NVMeが多い）** |

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 740 244" style="width:100%;max-width:740px;height:auto" role="img" aria-label="SSDの構成とNANDの構造">
<rect x="10" y="60" width="100" height="50" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="60" y="82" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">パソコン</text><text x="60" y="100" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">（ホスト）</text><rect x="150" y="40" width="110" height="90" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.12"/><text x="205" y="80" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">コントローラ</text><text x="205" y="100" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">劣化の分散</text><text x="205" y="116" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">エラー訂正など</text><polyline points="110,85 150,85" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="150,85 142.8,88.5 142.8,81.5" fill="currentColor" stroke="none"/><polyline points="150,95 110,95" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="110,95 117.2,91.5 117.2,98.5" fill="currentColor" stroke="none"/><text x="60" y="126" text-anchor="middle" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">（SATA／NVMeで接続）</text><rect x="150" y="150" width="110" height="34" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="205" y="171" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">DRAMキャッシュ</text><polyline points="205,130 205,150" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="205" y="200" text-anchor="middle" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">（ないモデルもある）</text><rect x="330" y="20" width="100" height="38" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.06"/><text x="380" y="44" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">NANDチップ1</text><polyline points="260,85 295,85 295,39 330,39" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><rect x="330" y="70" width="100" height="38" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.06"/><text x="380" y="94" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">NANDチップ2</text><polyline points="260,85 295,85 295,89 330,89" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><rect x="330" y="120" width="100" height="38" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.06"/><text x="380" y="144" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">NANDチップ3</text><polyline points="260,85 295,85 295,139 330,139" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><rect x="330" y="170" width="100" height="38" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.06"/><text x="380" y="194" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">NANDチップ4</text><polyline points="260,85 295,85 295,189 330,189" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="560" y="16" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">NANDの中身</text><rect x="480" y="26" width="170" height="170" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><rect x="488" y="34" width="154" height="18" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.1"/><text x="565" y="47" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">ページ（書き込み単位）</text><rect x="488" y="56" width="154" height="18" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.04"/><text x="565" y="69" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">ページ</text><rect x="488" y="78" width="154" height="18" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.1"/><text x="565" y="91" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">ページ</text><rect x="488" y="100" width="154" height="18" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.04"/><text x="565" y="113" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">ページ</text><rect x="488" y="122" width="154" height="18" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.1"/><text x="565" y="135" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">ページ</text><rect x="488" y="144" width="154" height="18" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.04"/><text x="565" y="157" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">ページ</text><rect x="488" y="166" width="154" height="18" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.1"/><text x="565" y="179" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">ページ</text><text x="565" y="214" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">1ブロック（消去単位）＝複数のページ</text><text x="565" y="232" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">ページ単位で書き、ブロック単位で消す</text><polyline points="430,45 480,45" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/>
</svg>
</figure>

## 2. 記録のしくみ（セル）
- **NANDの最小単位は「セル」**。**セルの中に電子を閉じ込め**、**電子の量（電圧）の違いで、0と1を記録**します。
- **電源を切っても、電子が閉じ込められている間はデータが残る**（**不揮発性**）。
- **書き込み（プログラム）**：**高い電圧をかけて、電子を薄い絶縁膜を通り抜けさせて、セルに閉じ込める**。
- **消去**：**反対の電圧で電子を抜く**。
- **読み込み**：**セルの電圧の状態を調べる**。

### 2-1. 1つのセルに何ビット入れるか

| 方式 | 1セルのビット数 | 書き換え回数の目安 | 特徴 |
| --- | --- | --- | --- |
| **SLC** | 1 | 数万回 | **速く、寿命が長い。高価（企業向け）** |
| **MLC** | 2 | 数千〜1万回程度 | **中間** |
| **TLC** | 3 | **数百〜数千回** | **現在の主流。バランスがよい** |
| **QLC** | 4 | **数百回** | **大容量・低価格。書き換え寿命は短め** |

- **書き換え回数の数字は、方式・世代・メーカーで大きく違う、大まかな目安**です。
- **3D NAND**：**セルを縦に何層にも積み重ねて、容量を増やす技術**。**現在の製品は100層を超える**。

## 3. 書き込みと消去の単位が違う（上書きできない）
- **書き込みは「ページ」（数KB〜十数KB）単位**。
- **消去は「ブロック」（複数のページ。数MB）単位**。
- **すでに書いた場所には、そのまま上書きできない**ため、**変更するときは、新しい場所に書いて、古い場所を「無効」にする**。
- **無効なデータがたまったブロックを有効なデータだけ別の場所に移して、まとめて消去する（ガベージコレクション）**。
- **この作業のため、実際の書き込み量が、パソコンから見た書き込み量より多くなる（書き込み増幅）**。

## 4. コントローラの仕事

| 機能 | 内容 |
| --- | --- |
| **FTL（フラッシュ変換層）** | **パソコンから見た場所（論理アドレス）と実際のチップの場所（物理アドレス）を対応づける** |
| **ウェアレベリング** | **特定のセルに書き込みが集中しないよう、書き込む場所を分散して、劣化を均等にする** |
| **ガベージコレクション** | **無効なデータをまとめて消去して、空き領域を作る** |
| **TRIM** | **OSが「このデータは不要」と通知して、ガベージコレクションを効率よくする** |
| **オーバープロビジョニング** | **予備の領域を確保して、速度と寿命を保つ** |
| **エラー訂正（ECC）** | **読み出し時のエラーを訂正する** |
| **SLCキャッシュ** | **一部のセルをSLCのように使って、書き込みを速くする**（**大量に書くと、速度が落ちることがある**） |

## 5. 速度（目安）

| 接続 | 連続読み出しの目安 |
| --- | --- |
| **SATA SSD** | **毎秒約550MB（SATAの上限）** |
| **NVMe（PCIe 3.0）** | **毎秒約3,500MB** |
| **NVMe（PCIe 4.0）** | **毎秒約7,000MB** |
| **NVMe（PCIe 5.0）** | **毎秒1万MB超（製品による）** |

- **HDDの毎秒100〜250MB程度に比べて、ずっと速い**。
- **細かいデータを大量に読み書きする性能（ランダムアクセス）**で、**特に大きな差**が出る。

## 6. 劣化の理由
- **書き込みと消去を繰り返すと電子が通る絶縁膜が少しずつ傷む**。
- **電子が漏れやすくなり、データを保持する力が落ちる**。
- **電源を長期間入れないと電子が少しずつ抜けて、データが消えることがある**（**特に劣化した素子や、高温の環境で起こりやすい**）。
- **コントローラの不具合や突然の電源断で、突然使えなくなることもある**（**予兆なく故障することがある**）。

## 7. 特徴のまとめ

| 利点 | 欠点 |
| --- | --- |
| **速い（起動・読み込みが早い）** | **書き換え回数に上限がある** |
| **衝撃・振動に強い** | **容量あたりの価格がHDDより高い** |
| **静か、発熱・消費電力が低め** | **故障時に、データの復旧が難しい場合がある** |

## 関連ページ
- [PCのストレージ（HDD・SSD）](./)
- [HDDの仕組み](./hdd.html)
- [ストレージの寿命と確認・バックアップ](./lifespan.html)

[← PCのストレージに戻る](./)

> 書き換え回数・速度などの数字は一般的な目安です。製品によって違います。

---

© 2026 shunchama. Built with GitHub Pages.

