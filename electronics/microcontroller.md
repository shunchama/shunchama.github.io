---
layout: default
title: 4. マイコンの選び方
parent: 電子工作
nav_order: 4
date: 2026-12-17
---

# 4. マイコンの選び方（Arduino・ESP32・Raspberry Pi Pico）

> スペックは、**代表的な製品・世代の目安**です。**製品や世代で異なる**ため、**購入前に、データシート・公式サイトで確認**してください。

## 主なマイコンボードの比較

| ボード | 主なチップ | 動作電圧（信号） | 無線 | 特徴 |
| --- | --- | --- | --- | --- |
| **Arduino Uno（R3）** | ATmega328P（8ビット、16MHz） | **5V** | なし | **入門の定番**。情報・書籍が豊富。メモリは小さい（SRAM 2KB） |
| **ESP32**（無印） | Xtensa（**デュアルコア、最大240MHz**） | **3.3V** | **Wi-Fi・Bluetooth** | **安価で高性能**。IoTの定番 |
| ESP32-S3 | Xtensa（デュアルコア、240MHz） | 3.3V | Wi-Fi・Bluetooth LE | AI関連の命令に対応 |
| ESP32-C3 | RISC-V（シングルコア、160MHz） | 3.3V | Wi-Fi・Bluetooth LE | 小型・低価格 |
| **Raspberry Pi Pico**（RP2040） | Arm Cortex-M0+（**デュアルコア、最大133MHz**） | **3.3V** | なし（**Pico Wは、Wi-Fi・Bluetooth付き**） | **PIO（独自の入出力機能）**。MicroPythonに対応 |
| **Raspberry Pi**（4・5など） | Arm（Linuxが動く） | 3.3V（GPIO） | Wi-Fi・Bluetooth | **小型パソコン**。リアルタイム制御は不得意 |

- **5Vのボード（Arduino Uno）と3.3Vのボード（ESP32・Pico）は信号の電圧が違う**。**5Vの信号を3.3Vの入力につなぐと壊れる**ことがある（分圧・レベル変換が必要。[計算機](./calc.html)）。
- **Raspberry Pi Picoの後継として、Pico 2（RP2350）もある**。

## マイコンと、Raspberry Piの違い

| | マイコン（Arduino・ESP32・Pico） | Raspberry Pi |
| --- | --- | --- |
| **OS** | なし（プログラムが直接動く） | **Linux** |
| **起動** | **電源を入れて、すぐ**動く | 数十秒かかる |
| **リアルタイム性** | **高い**（タイミングが正確） | Linuxの都合でずれることがある |
| **消費電力** | **小さい** | 大きい |
| **向いている用途** | **センサー・モーター制御、電池で長時間動かす** | **画像処理、サーバー、画面付きの作品** |

## プログラミング環境

| 環境 | 言語 | 特徴 |
| --- | --- | --- |
| **Arduino IDE** | C／C++（Arduino言語） | **最も手軽**。ESP32やPicoにも対応 |
| **PlatformIO** | C／C++ | **VS Codeで使える**、本格的な開発環境 |
| **MicroPython／CircuitPython** | Python | **手軽に試せる**。速度はC／C++より遅い |
| **ESP-IDF** | C／C++ | **ESP32の公式開発環境**。機能を最大限使える |

- 言語の基礎は[C言語](../prog/c/)のページも参考になる。

## ESP32の注意点

- **ADC（アナログ入力）は、精度・直線性に癖がある**。**Wi-Fiを使っている間は、ADC2のピンが使えない**（無印ESP32の場合）。
- **ピンによっては、起動時の状態を決める役割（ストラッピングピン）**があり、**つなぎ方によっては、起動しないことがある**。
- **Wi-Fi・Bluetoothの通信中は消費電力が大きくなる**（電池駆動の場合は、**ディープスリープ**を使う）。
- 技適については、[道具・安全・ルール](./tools-safety.html)を参照。

## 選び方の目安

| 目的 | おすすめ |
| --- | --- |
| **まず、電子工作の基本を学ぶ** | Arduino Uno（情報が多い）、またはESP32 |
| **Wi-Fi・IoT・スマホ連携** | **ESP32** |
| **MicroPythonで手軽に試す** | Raspberry Pi Pico（W） |
| **画像処理・サーバー・画面付き** | Raspberry Pi |
| **ドローン・ロボットなどのリアルタイム制御** | ESP32、またはPico（[ESP32でドローン](./esp32-drone.html)） |

## 次に読む

[5. ESP32でドローンは作れるか](./esp32-drone.html)

[← 電子工作に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
