---
layout: default
title: テクニカル指標の計算式
parent: 投資用語集
grand_parent: 投資情報
nav_order: 10
date: 2026-12-02
---

# テクニカル指標の計算式

> 一般的な計算式の解説の整理です。**指標の細かい定義（初期値の置き方、平滑化の方式、期間）は、チャートソフトや証券会社で少しずつ異なります**。数値の例は、**手で確かめられる小さな例**と、**乱数で作った仮データ**の計算結果で、**実際の相場ではありません**。**投資助言ではありません**。

## 指標の「本質」：何を測っているか

テクニカル指標は**価格（終値・高値・安値）と出来高を加工したもの**です。**計算式の中身を見ると、ほとんどが次の5つのどれか**に分類できます。

| 本質 | 何を測るか | 代表的な指標 |
| --- | --- | --- |
| **① 平滑化**（ノイズを消す） | 細かい上下を均して、**流れ**を見る | SMA、EMA、WMA |
| **② 位置**（相対的に高い・安い） | **直近の値幅の中**で今がどこにあるか | RSI、ストキャスティクス、ウィリアムズ%R、乖離率、ボリンジャーバンド（%b） |
| **③ 勢い**（変化の速さ） | **どれだけ速く動いているか** | MACD、ROC、モメンタム、CCI |
| **④ バラツキ**（値動きの大きさ） | **どれだけ荒れているか** | 標準偏差、ボリンジャーバンド、ATR |
| **⑤ 出来高の裏づけ** | **値動きに、売買の厚みが伴っているか** | OBV、VWAP |

この区別を意識すると、**似た指標が同じことを測っている**ことがわかります（RSI・ストキャスティクス・ウィリアムズ%Rは**どれも「位置」**）。**同じ種類の指標を重ねても、新しい情報は増えません**。

### 平滑化の基本トレードオフ

- **期間を長くする**と**ノイズは減るが、反応が遅れる**。
- **期間を短くする**と**反応は早いが、だましが増える**。
- **「遅れ」と「ノイズ」は同時には減らせない**。これが、**移動平均系の指標すべての本質的な限界**。

## 略語の正式名称

| 略語 | 正式名称（英語） | 日本語 |
| --- | --- | --- |
| SMA | Simple Moving Average | 単純移動平均 |
| EMA | Exponential Moving Average | 指数平滑移動平均 |
| WMA | Weighted Moving Average | 加重移動平均 |
| MACD | Moving Average Convergence Divergence | 移動平均収束拡散法 |
| RSI | Relative Strength Index | 相対力指数 |
| DMI | Directional Movement Index | 方向性指数 |
| ADX | Average Directional Movement Index | 平均方向性指数 |
| +DI／−DI | Positive／Negative Directional Indicator | 上昇方向／下降方向の指標 |
| ATR | Average True Range | 平均真の値幅 |
| TR | True Range | 真の値幅 |
| ROC | Rate Of Change | 変化率 |
| CCI | Commodity Channel Index | 商品チャネル指数 |
| OBV | On Balance Volume | オン・バランス・ボリューム |
| VWAP | Volume Weighted Average Price | 出来高加重平均価格 |
| SAR | Stop And Reverse（Parabolic SAR） | ストップ・アンド・リバース |
| AF | Acceleration Factor | 加速係数 |
| EP | Extreme Point | 極値 |
| TP | Typical Price | 典型価格＝（高値＋安値＋終値）÷3 |
| %K／%D | Stochastic %K／%D | ストキャスティクスの2本の線 |
| %R | Williams %R | ウィリアムズ%R |
| HH／LL | Highest High／Lowest Low | 期間内の最高値／最安値 |
| σ | Standard Deviation（sigma） | 標準偏差 |
| %b | Percent b | バンド内の位置 |
| U／D | Up／Down | 上昇幅／下落幅 |

## 1. 移動平均系（平滑化）

### 単純移動平均（SMA：Simple Moving Average）

```
SMA(n) = (直近n日の終値の合計) ÷ n
```

- **本質**：**直近n日の平均コスト**。**n日間の買い手の平均的な取得価格**とも読める。
- **手計算の例**：終値が 10、11、12、13、14 なら、SMA(5) ＝ 60 ÷ 5 ＝ **12**。
- **弱点**：**古い値を落とす日に急にガクッと動く**。**すべての日を同じ重さ**で扱う。

### 指数移動平均（EMA：Exponential Moving Average）

```
α = 2 ÷ (n + 1)
EMA(今日) = α × 今日の終値 + (1 − α) × EMA(前日)
```

- **本質**：**直近の価格をより重く**扱う平均。**過去の値は、指数関数的に忘れられていく**。
- **初期値**：**最初のn日の単純平均**（または最初の価格）を使うことが多い。**初期値の違いは、時間とともに消える**（仮データで確かめると差は 1e-9 程度）。
- **手計算の例**：n＝3 → α＝0.5。終値 10、12、11、13 で、**初期値＝SMA(10、12、11)＝11**。次の日：0.5 × 13 ＋ 0.5 × 11 ＝ **12**。
- **SMAとの違い**：**EMAのほうが反応が早い**。

### 加重移動平均（WMA：Weighted Moving Average）

```
WMA(n) = (1×古い値 + 2×… + n×最新の値) ÷ (1 + 2 + … + n)
```

- **本質**：**新しい値ほど、直線的に重みを増やす**。
- **手計算の例**：終値 10、11、12 → (10×1 ＋ 11×2 ＋ 12×3) ÷ 6 ＝ **11.333**。

### 移動平均乖離率（Deviation Rate）

```
乖離率(%) = (終値 − SMA(n)) ÷ SMA(n) × 100
```

- **本質**：**平均コストから、どれだけ離れているか**（**位置**）。**離れすぎは、平均に戻りやすい**という経験則に使う。

## 2. 勢い・トレンド

### MACD（Moving Average Convergence Divergence：移動平均収束拡散法）

```
MACD       = EMA(12) − EMA(26)
シグナル   = MACDのEMA(9)
ヒストグラム = MACD − シグナル
```

- **本質**：**短期の平均と長期の平均の差**＝**トレンドの勢い**。**短期線が長期線より上にあれば、直近の価格がより上がっている**。
- **ヒストグラム**は、**勢いの変化**（**勢いの勢い**）。**ゼロを上抜けると、勢いが上向きに転換**。
- **読み方**：**MACDがシグナルを上抜ける**＝買いの目安、**下抜け**＝売りの目安。**ゼロラインの上か下か**も見る。
- **弱点**：**平均の差**なので、**遅れる**。**横ばい相場では、頻繁にだましが出る**。

### ROC・モメンタム（ROC：Rate Of Change）

```
モメンタム(n) = 今日の終値 − n日前の終値
ROC(n, %)     = (今日の終値 ÷ n日前の終値 − 1) × 100
```

- **本質**：**n日間でどれだけ動いたか**（**変化率**）。**最も単純な「勢い」**。

### DMI・ADX（DMI：Directional Movement Index、ADX：Average Directional Movement Index）

```
+DM = 今日の高値 − 前日の高値   （これが、前日の安値 − 今日の安値より大きく、かつ正のとき。なければ0）
−DM = 前日の安値 − 今日の安値   （これが、今日の高値 − 前日の高値より大きく、かつ正のとき。なければ0）
+DI = 100 × (+DMの平滑値) ÷ ATR
−DI = 100 × (−DMの平滑値) ÷ ATR
DX  = 100 × |+DI − −DI| ÷ (+DI + −DI)
ADX = DXの平滑値（14日）
```

- **本質**：**上方向の動き**と**下方向の動き**のどちらが**支配的か**（DI）と、**どちらでもいいから、方向性がどれだけ強いか**（ADX）。
- **読み方**：**ADXが25を超える**と**トレンドが強い**、**20以下**は**レンジ**とされる。**ADXは方向を示さない**（**+DIと−DI**で方向を見る）。

### パラボリックSAR（Parabolic Stop And Reverse）

```
SAR(翌日) = SAR(今日) + AF × (EP − SAR(今日))
EP ＝ 今のトレンドでの極値（上昇なら最高値、下降なら最安値）
AF ＝ 加速係数（初期0.02。極値を更新するたびに+0.02、上限0.2）
```

- **本質**：**トレンドに沿って、ストップ（逆指値）をだんだん価格に近づけていく**線。**価格がSARに触れたら、トレンド転換**とみなす。
- **弱点**：**横ばいでは、頻繁に転換**して、**損失を重ねる**。

### 一目均衡表（Ichimoku Kinko Hyo）

```
転換線   = (過去9日の最高値 + 過去9日の最安値) ÷ 2
基準線   = (過去26日の最高値 + 過去26日の最安値) ÷ 2
先行スパン1 = (転換線 + 基準線) ÷ 2 を、26日先に表示
先行スパン2 = (過去52日の最高値 + 最安値) ÷ 2 を、26日先に表示
遅行スパン  = 今日の終値を、26日前に表示
雲 = 先行スパン1と2の間
```

- **本質**：**値幅の中心（高値と安値の中間）**を**3つの期間（9・26・52）**で見る。**平均ではなく、レンジの中点**。
- **読み方**：**価格が雲の上**＝強い、**雲の中**＝迷い、**雲の下**＝弱い。**転換線が基準線を上抜ける**＝好転。

### ドンチャン・チャネル（Donchian Channel）

```
上限 = 過去n日の最高値
下限 = 過去n日の最安値
```

- **本質**：**直近のレンジ**。**上限を超える**＝**ブレイクアウト**（「タートルズ」と呼ばれる伝説的なトレーダー集団の売買ルールで知られる）。

## 3. オシレーター（位置・過熱）

### RSI（Relative Strength Index：相対力指数）

```
上昇幅 U = max(今日の終値 − 前日の終値, 0)
下落幅 D = max(前日の終値 − 今日の終値, 0)
平均上昇 = U の平滑平均（n日）　　平均下落 = D の平滑平均（n日）
RS  = 平均上昇 ÷ 平均下落
RSI = 100 − 100 ÷ (1 + RS)  ＝ 100 × 平均上昇 ÷ (平均上昇 + 平均下落)
```

- **本質**：**直近n日の値動きのうち、「上昇分」が占める割合**。**0〜100**。**RSI＝50**は、**上昇と下落が拮抗**。
- **ワイルダー方式の平滑化**：**最初のn日は単純平均**、**以降は、（前の平均 × (n−1) ＋ 今回）÷ n**。**単純平均だけで計算する簡易版**もある。**同じ14日でも、方式で値が少し違う**。
- **手計算の例**：平均上昇が0.8、平均下落が0.4 → RS＝2 → RSI＝100 − 100÷3 ＝ **66.7**。
- **読み方**：**70以上＝買われすぎ、30以下＝売られすぎ**（**目安**）。**強いトレンドでは、70以上に張りつく**ので、**逆張りの根拠にはならない**ことがある。

### ストキャスティクス（Stochastic Oscillator）

```
%K = 100 × (今日の終値 − 過去n日の最安値) ÷ (過去n日の最高値 − 過去n日の最安値)
%D = %K の3日移動平均
```

- **本質**：**直近n日のレンジ（最安値〜最高値）の中で、終値がどこにいるか**（**位置**）。**0＝最安値、100＝最高値**。
- **手計算の例**：14日安値100、高値120、終値115 → %K ＝ 100×15÷20 ＝ **75**。
- **スロー**：**%Kを%Dに置き換えて**さらに平滑化したもの。
- **RSIとの違い**：**RSIは「上昇と下落の割合」**、**ストキャスは「レンジの中の位置」**。

### ウィリアムズ%R（Williams %R）

```
%R = −100 × (過去n日の最高値 − 終値) ÷ (過去n日の最高値 − 過去n日の最安値)
```

- **本質**：**ストキャスの%Kと同じ**（**符号を反転して、0〜−100にしたもの**）。**−20より上＝買われすぎ、−80より下＝売られすぎ**が目安。

### CCI（Commodity Channel Index：商品チャネル指数）

```
典型価格 TP = (高値 + 安値 + 終値) ÷ 3
CCI = (TP − TPのSMA(n)) ÷ (0.015 × 平均偏差)
平均偏差 = |TP − TPのSMA| の平均
```

- **本質**：**典型価格が平均から、平均的なバラツキの何倍離れているか**。**0.015は値の約70〜80%が、−100〜+100に入るように**する定数。**±100を超えると、通常より大きな乖離**。

## 4. ボラティリティ（バラツキ）

### ボリンジャーバンド（Bollinger Bands）

```
中心線 = SMA(n)　（既定n＝20）
上限   = 中心線 + k × 標準偏差   （既定k＝2）
下限   = 中心線 − k × 標準偏差
%b       = (終値 − 下限) ÷ (上限 − 下限)
バンド幅 = (上限 − 下限) ÷ 中心線
```

- **標準偏差**は、**直近n日の終値の母標準偏差**（**nで割る**）。
- **本質**：**平均のまわりの「通常のバラツキの幅」**。**正規分布なら、±2σに約95%が収まる**（**実際の相場は裾が厚い**ので**はみ出すことはよくある**）。
- **手計算の例**：終値 10、12、11、13、14 → 平均12、**母分散＝(4＋0＋1＋1＋4)÷5＝2**、σ＝1.414。上限＝12＋2×1.414＝**14.83**、下限＝**9.17**。
- **読み方**：**バンドが狭まる（スクイーズ）**＝**値動きが小さい**→**その後、大きく動くことが多い**とされる。**バンドの上限に張りつく（バンドウォーク）**＝**強いトレンド**。

### ATR（Average True Range：アベレージ・トゥルー・レンジ）

```
TR  = max(高値 − 安値, |高値 − 前日の終値|, |安値 − 前日の終値|)
ATR = TR のワイルダー平滑平均（n＝14）
```

- **本質**：**1日の値動きの幅の平均**（**ギャップも含める**）。**ストップの幅や、ポジションサイズ**の目安に使う。
- **手計算の例**：高値105、安値100、前日終値98 → TR ＝ max(5、7、2) ＝ **7**。

### ヒストリカル・ボラティリティ（Historical Volatility）

```
日次の変化率 r = ln(今日の終値 ÷ 前日の終値)
年率ボラティリティ = r の標準偏差 × √252
```

- **本質**：**年率換算した、価格のバラツキ**。**オプション価格の基準**にもなる。

## 5. 出来高系

### OBV（On Balance Volume）

```
終値が前日より高い日： OBV = 前日のOBV + 出来高
終値が前日より低い日： OBV = 前日のOBV − 出来高
同じ日：              OBV = 前日のOBV
```

- **本質**：**上げた日の出来高を足し、下げた日の出来高を引いた累計**。**資金がどちらに流れているか**。
- **手計算の例**：終値 10、11、10.5、10.5、12、出来高 100、200、150、120、300 → OBV ＝ 0、**+200**、**50**、**50**、**350**。
- **読み方**：**価格が上がっているのにOBVが下がる**（ダイバージェンス）＝**上昇の裏づけが弱い**。

### VWAP（Volume Weighted Average Price：出来高加重平均価格）

```
VWAP = Σ(典型価格 × 出来高) ÷ Σ(出来高)
```

- **本質**：**その日（または期間）に、実際に売買された平均の価格**。**機関投資家の約定の基準**に使われる。**終値がVWAPより上なら、買い手が優勢**。

## 6. 価格水準（サポート・レジスタンス）

### ピボット（Pivot Points）

```
P  = (高値 + 安値 + 終値) ÷ 3　（前日の値）
R1 = 2P − 安値      S1 = 2P − 高値
R2 = P + (高値 − 安値)   S2 = P − (高値 − 安値)
```

- **本質**：**前日の値から、今日の「基準価格」と、上と下のめど**を決める。
- **手計算の例**：高値105、安値100、終値103 → P＝**102.667**、R1＝**105.333**、S1＝**100.333**、R2＝**107.667**、S2＝**97.667**。

### フィボナッチ・リトレースメント（Fibonacci Retracement）

```
水準 = 高値 − (高値 − 安値) × 比率
比率 = 23.6%、38.2%、50%、61.8%、78.6%
```

- **本質**：**上昇（または下落）のあとに、どこまで戻るか**の目安。**61.8%や38.2%は、フィボナッチ数列の比率**に由来する（**統計的な根拠は弱い**が、**多くの人が意識する**ため、**自己実現的**に効くことがある）。
- **手計算の例**：高値120、安値100 → 23.6%＝**115.28**、38.2%＝**112.36**、50%＝**110**、61.8%＝**107.64**、78.6%＝**104.28**。

## 7. 平均足（Heikin-Ashi）

```
平均足の終値 = (始値 + 高値 + 安値 + 終値) ÷ 4
平均足の始値 = (前の平均足の始値 + 前の平均足の終値) ÷ 2
平均足の高値 = max(高値, 平均足の始値, 平均足の終値)
平均足の安値 = min(安値, 平均足の始値, 平均足の終値)
```

- **本質**：**ローソク足を平滑化**して、**トレンドを見やすく**する。**同じ色が続く**ほど、**トレンドが強い**。**遅れ**がある。

## 指標を使うときの注意

- **すべての指標は過去の価格の加工**で、**未来を予測するものではない**。
- **同じ種類の指標を重ねても、確認にならない**（上の「本質」の表を参照）。
- **パラメーター（期間）は慣習**（**14日、20日、25日、200日など**）で**どれが最適かは、期間と銘柄で変わる**（[ボット取引入門の過剰最適化の実験](../bot/results.html)を参照）。
- **だまし**は避けられない。**損切りのルール**と**複数の時間軸の確認**が必要。

## 仮データでの計算例（120営業日、乱数）

次は、**下のコードを実行した結果**です（**乱数で作った仮データ**で、**実際の相場ではありません**）。

```
SMA5           12.0
EMA3 (a=0.5)   12.0
Bollinger      [12.0, 14.828, 9.172]
WMA3           11.333333333333334
RSI(交互)      53.57
終値                104.752
SMA(25)           104.881
EMA(12)           104.213
WMA(10)           103.816
MACD               -0.960
MACDシグナル           -1.116
ヒストグラム              0.156
RSI(14)            47.084
%K(14)             57.328
%D(3)              45.970
BB 上              106.860
BB 下              102.381
%b                  0.529
ATR(14)             1.599
+DI                16.593
-DI                15.832
ADX                25.904
ROC(12)%            0.100
乖離率(25)%           -0.123
CCI(20)            16.551
ウィリアムズ%R          -42.672
OBV              6725.000
VWAP              105.750
転換線               103.914
基準線               106.554
先行スパン1            109.616
先行スパン2            108.871
パラボリックSAR         102.247
checks ok
EMA(12) ewmとの差 1.421199158357922e-09
ピボット {'P': 102.667, 'R1': 105.333, 'S1': 100.333, 'R2': 107.667, 'S2': 97.667}
フィボナッチ {0.236: 115.28, 0.382: 112.36, 0.5: 110.0, 0.618: 107.64, 0.786: 104.28}
```

## コード（pandas）

**手で確かめた例（SMA、EMA、WMA、ボリンジャー）と、仮データの計算**を1つのスクリプトで実行できます。

### indicators.py（計算式）

{% raw %}
```python
"""テクニカル指標の計算式（pandas）。入力は、日付順の価格データ（終値 c、高値 h、安値 l、出来高 v）。"""
import numpy as np
import pandas as pd


def sma(c, n):
    return c.rolling(n).mean()


def ema(c, n):
    """指数移動平均。最初の値は、最初のn個の単純平均で作る。"""
    a = 2 / (n + 1)
    out = pd.Series(np.nan, index=c.index)
    out.iloc[n - 1] = c.iloc[:n].mean()
    for i in range(n, len(c)):
        out.iloc[i] = a * c.iloc[i] + (1 - a) * out.iloc[i - 1]
    return out


def wma(c, n):
    w = np.arange(1, n + 1)
    return c.rolling(n).apply(lambda x: (x * w).sum() / w.sum(), raw=True)


def macd(c, fast=12, slow=26, signal=9):
    m = ema(c, fast) - ema(c, slow)
    s = m.copy()
    first = m.first_valid_index()
    i0 = m.index.get_loc(first)
    s[:] = np.nan
    s.iloc[i0 + signal - 1] = m.iloc[i0:i0 + signal].mean()
    a = 2 / (signal + 1)
    for i in range(i0 + signal, len(m)):
        s.iloc[i] = a * m.iloc[i] + (1 - a) * s.iloc[i - 1]
    return m, s, m - s


def rsi(c, n=14):
    """ワイルダー方式のRSI（最初のn日は単純平均、以降は (前の平均×(n-1)＋今回)÷n）。"""
    d = c.diff()
    up, dn = d.clip(lower=0), (-d.clip(upper=0))
    au, ad = pd.Series(np.nan, index=c.index), pd.Series(np.nan, index=c.index)
    au.iloc[n], ad.iloc[n] = up.iloc[1:n + 1].mean(), dn.iloc[1:n + 1].mean()
    for i in range(n + 1, len(c)):
        au.iloc[i] = (au.iloc[i - 1] * (n - 1) + up.iloc[i]) / n
        ad.iloc[i] = (ad.iloc[i - 1] * (n - 1) + dn.iloc[i]) / n
    return 100 - 100 / (1 + au / ad)


def stochastic(h, l, c, n=14, d=3):
    hh, ll = h.rolling(n).max(), l.rolling(n).min()
    k = 100 * (c - ll) / (hh - ll)
    return k, k.rolling(d).mean()


def bollinger(c, n=20, k=2.0):
    mid = c.rolling(n).mean()
    sd = c.rolling(n).std(ddof=0)            # 母標準偏差
    up, lo = mid + k * sd, mid - k * sd
    return mid, up, lo, (c - lo) / (up - lo), (up - lo) / mid


def true_range(h, l, c):
    pc = c.shift(1)
    return pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)


def wilder(x, n):
    """ワイルダー平滑化：最初はn個の合計（または平均）、以降は 前の値 － 前の値/n ＋ 今回。"""
    out = pd.Series(np.nan, index=x.index)
    first = x.first_valid_index()
    i0 = x.index.get_loc(first)
    out.iloc[i0 + n - 1] = x.iloc[i0:i0 + n].mean()
    for i in range(i0 + n, len(x)):
        out.iloc[i] = (out.iloc[i - 1] * (n - 1) + x.iloc[i]) / n
    return out


def atr(h, l, c, n=14):
    return wilder(true_range(h, l, c), n)


def dmi_adx(h, l, c, n=14):
    up, dn = h.diff(), -l.diff()
    pdm = pd.Series(np.where((up > dn) & (up > 0), up, 0.0), index=c.index)
    mdm = pd.Series(np.where((dn > up) & (dn > 0), dn, 0.0), index=c.index)
    tr = true_range(h, l, c)
    trn = wilder(tr.iloc[1:], n)
    pdi = 100 * wilder(pdm.iloc[1:], n) / trn
    mdi = 100 * wilder(mdm.iloc[1:], n) / trn
    dx = 100 * (pdi - mdi).abs() / (pdi + mdi)
    return pdi, mdi, wilder(dx.dropna(), n)


def roc(c, n=12):
    return (c / c.shift(n) - 1) * 100


def deviation(c, n=25):
    m = c.rolling(n).mean()
    return (c - m) / m * 100


def cci(h, l, c, n=20):
    tp = (h + l + c) / 3
    ma = tp.rolling(n).mean()
    md = tp.rolling(n).apply(lambda x: np.abs(x - x.mean()).mean(), raw=True)
    return (tp - ma) / (0.015 * md)


def williams_r(h, l, c, n=14):
    hh, ll = h.rolling(n).max(), l.rolling(n).min()
    return -100 * (hh - c) / (hh - ll)


def obv(c, v):
    sign = np.sign(c.diff()).fillna(0.0)
    return (sign * v).cumsum()


def vwap(h, l, c, v):
    tp = (h + l + c) / 3
    return (tp * v).cumsum() / v.cumsum()


def ichimoku(h, l, c):
    tenkan = (h.rolling(9).max() + l.rolling(9).min()) / 2
    kijun = (h.rolling(26).max() + l.rolling(26).min()) / 2
    span1 = ((tenkan + kijun) / 2).shift(26)
    span2 = ((h.rolling(52).max() + l.rolling(52).min()) / 2).shift(26)
    chikou = c.shift(-26)
    return tenkan, kijun, span1, span2, chikou


def pivot(h, l, c):
    p = (h + l + c) / 3
    return {"P": p, "R1": 2 * p - l, "S1": 2 * p - h, "R2": p + (h - l), "S2": p - (h - l)}


def fib_retracement(high, low, ratios=(0.236, 0.382, 0.5, 0.618, 0.786)):
    return {r: high - (high - low) * r for r in ratios}


def heikin_ashi(o, h, l, c):
    hc = (o + h + l + c) / 4
    ho = pd.Series(np.nan, index=c.index)
    ho.iloc[0] = (o.iloc[0] + c.iloc[0]) / 2
    for i in range(1, len(c)):
        ho.iloc[i] = (ho.iloc[i - 1] + hc.iloc[i - 1]) / 2
    return ho, pd.concat([h, ho, hc], axis=1).max(axis=1), pd.concat([l, ho, hc], axis=1).min(axis=1), hc


def donchian(h, l, n=20):
    return h.rolling(n).max(), l.rolling(n).min()


def parabolic_sar(h, l, af0=0.02, af_step=0.02, af_max=0.2):
    sar = np.zeros(len(h)); up = True; ep = h.iloc[0]; af = af0; sar[0] = l.iloc[0]
    for i in range(1, len(h)):
        sar[i] = sar[i - 1] + af * (ep - sar[i - 1])
        if up:
            sar[i] = min(sar[i], l.iloc[i - 1], l.iloc[max(i - 2, 0)])
            if l.iloc[i] < sar[i]:
                up, sar[i], ep, af = False, ep, l.iloc[i], af0
            elif h.iloc[i] > ep:
                ep, af = h.iloc[i], min(af + af_step, af_max)
        else:
            sar[i] = max(sar[i], h.iloc[i - 1], h.iloc[max(i - 2, 0)])
            if h.iloc[i] > sar[i]:
                up, sar[i], ep, af = True, ep, h.iloc[i], af0
            elif l.iloc[i] < ep:
                ep, af = l.iloc[i], min(af + af_step, af_max)
    return pd.Series(sar, index=h.index)
```
{% endraw %}


### example.py（実行例）

{% raw %}
```python
import numpy as np, pandas as pd
import indicators as ti
# --- 手計算で確かめられる小さな例 ---
c5 = pd.Series([10, 11, 12, 13, 14.0])
print("SMA5          ", ti.sma(c5, 5).iloc[-1])            # 12
print("EMA3 (a=0.5)  ", ti.ema(pd.Series([10, 12, 11, 13.0]), 3).iloc[-1])  # 12
b = ti.bollinger(pd.Series([10, 12, 11, 13, 14.0]), 5, 2)
print("Bollinger     ", [round(float(x.iloc[-1]), 3) for x in b[:3]])        # 12, 14.828, 9.172
print("WMA3          ", ti.wma(pd.Series([10, 11, 12.0]), 3).iloc[-1])        # (10*1+11*2+12*3)/6=11.3333
# RSI: 上昇が +1 を7日、下落が -1 を7日（n=14）の平均 → 0.5 / 0.5 → RSI=50
cc = pd.Series([100 + (i % 2) for i in range(16)], dtype=float)  # 交互に上下
print("RSI(交互)     ", round(float(ti.rsi(cc, 14).iloc[-1]), 2))
# --- 乱数で作った仮データ ---
rng = np.random.default_rng(42)
n = 120
c = pd.Series(100 + np.cumsum(rng.normal(0.1, 1.0, n)), index=pd.date_range("2026-01-01", periods=n, freq="B"))
o = c.shift(1).fillna(c.iloc[0]) + rng.normal(0, 0.2, n)
h = pd.concat([o, c], axis=1).max(axis=1) + rng.uniform(0.1, 0.8, n)
l = pd.concat([o, c], axis=1).min(axis=1) - rng.uniform(0.1, 0.8, n)
v = pd.Series(rng.integers(900, 1500, n).astype(float), index=c.index)
last = {
 "終値": c.iloc[-1],
 "SMA(25)": ti.sma(c, 25).iloc[-1],
 "EMA(12)": ti.ema(c, 12).iloc[-1],
 "WMA(10)": ti.wma(c, 10).iloc[-1],
 "MACD": ti.macd(c)[0].iloc[-1], "MACDシグナル": ti.macd(c)[1].iloc[-1], "ヒストグラム": ti.macd(c)[2].iloc[-1],
 "RSI(14)": ti.rsi(c).iloc[-1],
 "%K(14)": ti.stochastic(h, l, c)[0].iloc[-1], "%D(3)": ti.stochastic(h, l, c)[1].iloc[-1],
 "BB 上": ti.bollinger(c)[1].iloc[-1], "BB 下": ti.bollinger(c)[2].iloc[-1], "%b": ti.bollinger(c)[3].iloc[-1],
 "ATR(14)": ti.atr(h, l, c).iloc[-1],
 "+DI": ti.dmi_adx(h, l, c)[0].iloc[-1], "-DI": ti.dmi_adx(h, l, c)[1].iloc[-1], "ADX": ti.dmi_adx(h, l, c)[2].iloc[-1],
 "ROC(12)%": ti.roc(c).iloc[-1], "乖離率(25)%": ti.deviation(c).iloc[-1],
 "CCI(20)": ti.cci(h, l, c).iloc[-1], "ウィリアムズ%R": ti.williams_r(h, l, c).iloc[-1],
 "OBV": ti.obv(c, v).iloc[-1], "VWAP": ti.vwap(h, l, c, v).iloc[-1],
}
tk, kj, s1, s2, ch = ti.ichimoku(h, l, c)
last.update({"転換線": tk.iloc[-1], "基準線": kj.iloc[-1], "先行スパン1": s1.iloc[-1], "先行スパン2": s2.iloc[-1]})
last["パラボリックSAR"] = ti.parabolic_sar(h, l).iloc[-1]
for k, vv in last.items(): print(f"{k:12s} {vv:12.3f}")
# 整合性チェック
assert abs(ti.sma(c5, 5).iloc[-1] - 12) < 1e-9
assert abs(ti.ema(pd.Series([10, 12, 11, 13.0]), 3).iloc[-1] - 12) < 1e-9
assert 0 <= ti.rsi(c).dropna().min() and ti.rsi(c).dropna().max() <= 100
assert abs(last["MACD"] - last["MACDシグナル"] - last["ヒストグラム"]) < 1e-9
print("checks ok")
# pandas の ewm（adjust=False）との比較：初期値の違いは、時間とともに消える
print("EMA(12) ewmとの差", float(abs(c.ewm(span=12, adjust=False).mean().iloc[-1] - ti.ema(c, 12).iloc[-1])))
print("ピボット", {k: round(float(x), 3) for k, x in ti.pivot(105.0, 100.0, 103.0).items()})
print("フィボナッチ", {r: round(x, 2) for r, x in ti.fib_retracement(120, 100).items()})
```
{% endraw %}


実行：

```bash
pip install pandas numpy
cd investment/glossary/code
python example.py
```

## 関連

- [テクニカル分析（用語）](./technical.html)・[計算式早見表（ファンダメンタル）](./formulas.html)
- [ボット取引入門](../bot/)

[← 投資用語集に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
