---
layout: default
title: 2. 主な部品
parent: 電子工作
nav_order: 2
date: 2026-12-17
---

# 2. 主な部品（抵抗・コンデンサ・LED・トランジスタなど）

## 抵抗

**電流を制限したり、電圧を分けたり**する部品。**極性（向き）はない**。

### カラーコード（4本線の場合）

| 色 | 数字（1・2本目） | 倍率（3本目） |
| --- | --- | --- |
| 黒 | 0 | ×1 |
| 茶 | 1 | ×10 |
| 赤 | 2 | ×100 |
| 橙 | 3 | ×1k（1,000） |
| 黄 | 4 | ×10k |
| 緑 | 5 | ×100k |
| 青 | 6 | ×1M |
| 紫 | 7 | — |
| 灰 | 8 | — |
| 白 | 9 | — |

- **4本目は誤差**：**金＝±5%、銀＝±10%**。
- **読み方**：1・2本目が上位2桁、3本目が倍率。

| 抵抗値 | 色（1〜3本目） |
| --- | --- |
| 220Ω | 赤・赤・茶 |
| 330Ω | 橙・橙・茶 |
| 1kΩ | 茶・黒・赤 |
| 4.7kΩ | 黄・紫・赤 |
| 10kΩ | 茶・黒・橙 |

- **5本線（高精度の金属皮膜抵抗など）**は、**上位3桁＋倍率＋誤差**。
- 最近は、**テスターで測る**のが確実。

## コンデンサ

**電気を一時的に蓄える部品**。

| 種類 | 極性 | 特徴 |
| --- | --- | --- |
| **セラミック** | **なし** | 小容量（pF〜µF）。小型。**ICの電源のノイズ除去（バイパス）に使う** |
| **電解** | **あり** | 大容量（µF〜）。**足の長い方が＋、本体の帯（線）がある側が−** |

- **電解コンデンサを逆向きにつなぐと、破裂・発熱の危険**がある。**極性を必ず確認する**。
- **定格電圧**に余裕を持つ（使う電圧より、十分に高いものを選ぶ）。
- **セラミックの表記**：`104`は、10 × 10⁴ pF ＝ 100nF ＝ **0.1µF**。
- **ICの電源ピンの近くに、0.1µF程度のセラミックコンデンサを入れる**（**バイパスコンデンサ**）のが、定番。

## LED（発光ダイオード）

- **極性がある**。**足の長い方が＋（アノード）、短い方が−（カソード）**。本体の縁が平らになっている側が−。
- **必ず、電流制限抵抗を直列に入れる**（入れないとLEDが壊れる）。
- **順方向電圧（Vf）は、色・品種で違う**：目安として、**赤で約2V、青・白で約3V**。**データシートで確認**する。
- 抵抗の計算は[計算機](./calc.html)で行える。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="-10 0 560 196" style="width:100%;max-width:560px;height:auto" role="img" aria-label="LEDと電流制限抵抗の回路">
<text x="60" y="16" text-anchor="end" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">5V</text><polyline points="66,12 110,12 110,36" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="110,36 110,48" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="103" y="48" width="14" height="36" rx="2" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="110,84 110,96" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="124" y="70" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">R</text><text x="124" y="86" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">330Ω</text><polyline points="110,96 110,112" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M100,112 L120,112 L110,130 Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="100,130 120,130" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="124,116 136,106" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="136,106 133.5,111.5 130.2,107.5" fill="currentColor" stroke="none"/><polyline points="128,124 140,114" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="140,114 137.5,119.5 134.2,115.5" fill="currentColor" stroke="none"/><text x="148" y="124" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">LED</text><polyline points="110,130 110,150" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="110,150 110,158" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="98,158 122,158" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="102,163 118,163" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="106,168 114,168" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="110" y="186" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">GND</text><polyline points="80,40 80,70" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="80,70 77.0,63.7 83.0,63.7" fill="currentColor" stroke="none"/><text x="72" y="60" text-anchor="end" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">I</text><text x="250" y="50" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">R ＝（電源電圧 − Vf）÷ 電流</text><text x="250" y="74" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">5V、Vf＝2.0V、10mA → 300Ω</text><text x="250" y="94" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">→ E12系列で330Ω（安全側）</text><text x="250" y="128" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">足の長い方（＋）を抵抗側（上）に</text>
</svg>
</figure>


## ダイオード

- **電流を一方向にしか流さない**部品。
- **整流用（1N4007など）**、**ショットキーバリア（順方向の電圧降下が小さい）**、など。
- **フライバックダイオード**：**モーターやリレーのコイル（誘導性の負荷）に、逆向きに並列に入れ**、スイッチを切った瞬間に発生する**高い逆起電力から、トランジスタなどを守る**。

## トランジスタとMOSFET（スイッチとして使う）

- **マイコンのピンは大きな電流（数十mA以上）を流せない**。**モーター・LEDテープ・リレーなどは、トランジスタやMOSFETでオン・オフ**する。

| 種類 | 使い方（Nチャネル／NPNの場合） |
| --- | --- |
| **NPNトランジスタ** | **ベースに抵抗（1kΩ程度）を通して信号**を入れる。エミッタをGNDに、負荷を電源とコレクタの間に入れる |
| **Nチャネル MOSFET** | **ゲートに信号**。ソースをGND、ドレインに負荷。**ゲートの電圧でオン・オフ** |

**NPNトランジスタで、モーターをオン・オフする回路**（フライバックダイオードは、モーターと並列に逆向きに入れる）：

<figure style="margin:1em 0;text-align:center">
<svg viewBox="-60 0 480 236" style="width:100%;max-width:480px;height:auto" role="img" aria-label="NPNトランジスタでモーターをオン・オフする回路">
<circle cx="200" cy="120" r="22" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="164,120 192,120" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="192,108 192,132" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="192,114 208,104 208,86" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="192,126 208,136 208,154" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="208,136 200.5,135 204,128" fill="currentColor" stroke="none"/><text x="250" y="16" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">＋V（モーター電源）</text><polyline points="210,22 330,22" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="260,22 260,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="260" cy="58" r="16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="260" y="63" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">M</text><polyline points="260,74 260,86" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="260,86 208,86" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="208,86 208,86" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="330,22 330,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M321,56 L339,56 L330,40 Z" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="321,40 339,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="330,56 330,86" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="330,86 260,86" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="260" cy="86" r="3.5" fill="currentColor"/><circle cx="260" cy="22" r="3.5" fill="currentColor"/><text x="345" y="52" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">フライバック</text><text x="345" y="68" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ダイオード</text><polyline points="208,154 208,190" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="208,190 208,198" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="196,198 220,198" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="200,203 216,203" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="204,208 212,208" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="208" y="226" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">GND</text><polyline points="30,120 50,120" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="50,120 62,120" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="62" y="113" width="36" height="14" rx="2" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="98,120 110,120" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="80" y="104" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">1kΩ</text><polyline points="110,120 164,120" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="24" y="116" text-anchor="end" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">マイコン</text><text x="24" y="132" text-anchor="end" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">のピン</text><text x="160" y="150" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">NPN</text>
</svg>
</figure>

- **3.3Vのマイコン（ESP32など）で、MOSFETを駆動するときは、「ロジックレベル対応」（3.3V程度で十分にオンになるもの）を選ぶ**。
- **モーターなどには、フライバックダイオードを並列に入れる**。

## プルアップ・プルダウン抵抗

- **スイッチをマイコンの入力ピンにつなぐとき**、**何もつながない（フローティング）状態では、値が不安定**になる。
- **プルアップ抵抗（10kΩ程度で電源側へ）**または**プルダウン抵抗（GND側へ）**で、**押していないときの値を決める**。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="-10 0 720 256" style="width:100%;max-width:720px;height:auto" role="img" aria-label="プルアップとプルダウン抵抗">
<text x="60" y="16" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">3.3V</text><polyline points="30,22 90,22" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="60,22 60,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="60,40 60,52" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="53" y="52" width="14" height="36" rx="2" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="60,88 60,100" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="76" y="70" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">10kΩ</text><polyline points="60,100 60,112" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="60" cy="112" r="3.5" fill="currentColor"/><polyline points="60,112 130,112" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="136" y="117" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">マイコンの入力ピン</text><polyline points="60,112 60,128" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="60,128 60,138" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="60,138 48,160" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="60,158 60,168" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="60" cy="138" r="3.5" fill="currentColor"/><circle cx="60" cy="158" r="3.5" fill="currentColor"/><polyline points="60,168 60,178" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="60,178 60,186" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="48,186 72,186" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="52,191 68,191" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="56,196 64,196" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="60" y="226" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">プルアップ</text><text x="60" y="246" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">離す→1　押す→0</text><text x="390" y="16" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">3.3V</text><polyline points="360,22 420,22" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="390,22 390,40" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="390,40 390,50" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="390,50 378,72" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="390,70 390,80" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="390" cy="50" r="3.5" fill="currentColor"/><circle cx="390" cy="70" r="3.5" fill="currentColor"/><polyline points="390,80 390,100" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="390" cy="100" r="3.5" fill="currentColor"/><polyline points="390,100 460,100" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="466" y="105" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">マイコンの入力ピン</text><polyline points="390,100 390,112" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="383" y="112" width="14" height="36" rx="2" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="390,148 390,160" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="406" y="130" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">10kΩ</text><polyline points="390,160 390,172" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="390,172 390,180" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="378,180 402,180" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="382,185 398,185" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="386,190 394,190" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="390" y="226" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">プルダウン</text><text x="390" y="246" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">離す→0　押す→1</text>
</svg>
</figure>

- **多くのマイコンには、内蔵のプルアップ機能がある**（ソフトウェアで有効にする）。
- **スイッチは押した瞬間に、細かくオン・オフを繰り返す（チャタリング）**ことがある。**ソフトウェアで短時間待つ（デバウンス）**などで対策する。

## センサーの例

| 種類 | 例 | 出力 |
| --- | --- | --- |
| 温度・湿度・気圧 | DHT系、BME280 | **デジタル通信**（I2Cなど） |
| 明るさ | **CdSセル**（光で抵抗が変わる） | **アナログ**（分圧して読む） |
| 距離 | **超音波センサー（HC-SR04など）** | デジタルパルス（**5V動作のものが多い**ため、3.3Vのマイコンには注意） |
| 傾き・加速度 | **IMU**（MPU6050など） | デジタル通信（I2C／SPI） |

- **3.3Vのマイコンに5Vの信号を入れると、マイコンが壊れる**ことがある。**分圧やレベル変換**を使う（[計算機](./calc.html)の分圧）。

## ブレッドボード

- **はんだ付けなしで部品をつないで回路を試せる板**。
- **5つの穴が縦につながっている**（中央の溝をはさんで左右は別）。**両端の長い列（電源ライン）は、横方向につながっている**（**ボードによっては、中央で分かれている**）。
- **大きな電流（モーターなど）や、高周波の回路には向かない**。接触不良が起きやすい。

## 次に読む

[3. 道具・安全・ルール](./tools-safety.html)

[← 電子工作に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
