---
layout: default
title: 5. ESP32でドローンは作れるか
parent: 電子工作
nav_order: 5
date: 2026-12-17
---

# 5. ESP32でドローンは作れるか

> 一般的な技術情報の整理で、**実機での飛行確認はしていません**。製品・ソフトウェアの仕様は、**公式の資料で確認**してください。

## 結論

**作れます**。ESP32は、**小型ドローンのフライトコントローラ**として、実際に使われています。

- **Espressif（ESP32の開発元）がESP32系で動く、オープンソースのドローン「ESP-Drone」を公開**しています。小型ドローンのCrazyflieの制御ソフトをESP32系に移植したもので、**スマホアプリやゲームパッドから、Wi-Fi経由で操縦**できます。
- 個人の自作例も多く、**手のひらサイズの小型機**が中心です。

## 必要な部品（小型機の場合）

| 部品 | 役割 |
| --- | --- |
| **ESP32**（S2・S3など） | 制御（フライトコントローラ）とWi-Fi通信 |
| **IMU**（MPU6050、ICM系など） | 加速度・角速度を測り、**機体の傾き**を知る |
| **気圧センサー**（任意） | 高度の維持 |
| **モーター＋プロペラ** | 小型機は、**ブラシ付きコアレスモーター**が手軽。**MOSFETでPWM駆動**（[部品](./parts.html)） |
| **リポバッテリー** | 小型機は**1セル（3.7V）**（[安全](./tools-safety.html)） |
| **フレーム** | 市販のキット、または3Dプリント |

- **大きな機体（ブラシレスモーター）には、ESC（電子速度制御器）**が必要。ESP32から、PWMやDShotなどで指令を出す。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 640 276" style="width:100%;max-width:640px;height:auto" role="img" aria-label="ESP32ドローンのブロック図">
<rect x="250" y="60" width="130" height="80" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.1"/><text x="315" y="95" text-anchor="middle" font-size="15" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ESP32</text><text x="315" y="116" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">制御（PID）</text><text x="315" y="132" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">Wi-Fi通信</text><rect x="30" y="40" width="120" height="44" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="90" y="66" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">IMU（傾き）</text><polyline points="150,62 250,82" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="250,82 242.3,84.0 243.6,77.2" fill="currentColor" stroke="none"/><text x="200" y="60" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">I2C／SPI</text><rect x="30" y="116" width="120" height="44" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="90" y="142" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">気圧センサー</text><polyline points="150,138 250,118" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="250,118 243.6,122.8 242.3,116.0" fill="currentColor" stroke="none"/><text x="200" y="142" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">（任意）</text><rect x="30" y="190" width="120" height="44" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="90" y="210" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">スマホ／</text><text x="90" y="226" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ゲームパッド</text><polyline points="150,212 300,140" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="300,140 295.0,146.3 292.0,140.0" fill="currentColor" stroke="none"/><text x="235" y="200" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">Wi-Fi</text><polyline points="380,100 410,100 410,46 440,46" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="425,46 440,46" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="440,46 433.7,49.0 433.7,43.0" fill="currentColor" stroke="none"/><rect x="440" y="26" width="80" height="40" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="480" y="51" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">MOSFET</text><polyline points="520,46 560,46" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="560,46 553.7,49.0 553.7,43.0" fill="currentColor" stroke="none"/><circle cx="582" cy="46" r="18" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="582" y="51" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">M1</text><polyline points="380,100 410,100 410,106 440,106" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="425,106 440,106" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="440,106 433.7,109.0 433.7,103.0" fill="currentColor" stroke="none"/><rect x="440" y="86" width="80" height="40" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="480" y="111" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">MOSFET</text><polyline points="520,106 560,106" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="560,106 553.7,109.0 553.7,103.0" fill="currentColor" stroke="none"/><circle cx="582" cy="106" r="18" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="582" y="111" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">M2</text><polyline points="380,100 410,100 410,166 440,166" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="425,166 440,166" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="440,166 433.7,169.0 433.7,163.0" fill="currentColor" stroke="none"/><rect x="440" y="146" width="80" height="40" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="480" y="171" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">MOSFET</text><polyline points="520,166 560,166" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="560,166 553.7,169.0 553.7,163.0" fill="currentColor" stroke="none"/><circle cx="582" cy="166" r="18" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="582" y="171" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">M3</text><polyline points="380,100 410,100 410,226 440,226" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="425,226 440,226" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="440,226 433.7,229.0 433.7,223.0" fill="currentColor" stroke="none"/><rect x="440" y="206" width="80" height="40" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="480" y="231" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">MOSFET</text><polyline points="520,226 560,226" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="560,226 553.7,229.0 553.7,223.0" fill="currentColor" stroke="none"/><circle cx="582" cy="226" r="18" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="582" y="231" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">M4</text><text x="500" y="264" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">PWM信号 → MOSFET経由でモーターを駆動</text><rect x="250" y="190" width="130" height="44" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="315" y="210" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">リポバッテリー</text><text x="315" y="226" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">（1セル 3.7V）</text><polyline points="315,190 315,140" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="315,140 318.5,147.2 311.5,147.2" fill="currentColor" stroke="none"/><text x="325" y="172" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">電源</text>
</svg>
</figure>


## 難しさの本質：「飛ばすための制御」

- ドローンは、**自然には安定しない**。**IMUの値を毎秒数百回読み、PID制御などで、4つのモーターの回転数を常に調整**し続ける。
- ESP32は、**デュアルコア・最大240MHz程度**で**小型機の制御には、十分な性能**とされる。
- ただし、**制御ループの周期を守る（遅延を作らない）**設計が必要で、**Wi-Fiの処理と、制御処理のコア分担**などの工夫がいる。
- **PIDゲインの調整は地道な試行錯誤**。**最初は、機体を固定した状態で調整する**のが基本。

## 向き・不向き

| | ESP32 | 専用のフライトコントローラ（Betaflight・ArduPilot対応基板など） |
| --- | --- | --- |
| 向いている用途 | **小型機・学習・実験**、Wi-Fi操縦 | **レース機・空撮機・長距離飛行** |
| 通信 | Wi-Fi（**距離・遅延に弱い**）、ESP-NOWなど | 専用の無線機（2.4GHz、ELRSなど） |
| ソフトウェア | 自作、またはESP-Drone | **成熟した既存のファームウェア** |

- **Wi-Fiは、飛行中の電波障害や距離に弱い**ため、**屋内の小型機向き**。
- **「飛ばす部分から作る」のは学習向き**。**実用的に飛ばすなら、専用基板が現実的**。ESP32を**映像伝送やテレメトリの補助**に使う方法もある。

## 日本で飛ばすときの注意

- **機体の重さが100g以上のものは、航空法の「無人航空機」**にあたり、**機体登録などの義務**がある。**100g未満は登録の対象外**だが、**小型無人機等飛行禁止法（重要施設の周辺）や、自治体の条例・施設のルール**は、100g未満でも適用される。
- **技適**：**技適のない開発ボードで電波を出すと、電波法に違反する**可能性がある（[道具・安全・ルール](./tools-safety.html)）。
- **屋内でも、周囲の人・物に危険がないように**する。**プロペラガード**の使用を強くおすすめする。
- **最新のルールは、国土交通省の案内で確認**する。

## 始め方の目安

1. まず、**ESP-Droneのドキュメントと、対応ハードウェアの構成**を確認する。
2. **IMUの値を読み、傾きを表示する**ところから作る。
3. **機体を固定して、モーターを回し、PID制御を調整**する。
4. **十分に安定してから、低い高さでホバリング**を試す。

[← 電子工作に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
