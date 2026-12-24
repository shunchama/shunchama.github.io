---
layout: default
title: 第8章 ゲーム理論
parent: 経済学入門
nav_order: 9
date: 2026-12-24
---

{% raw %}
# 第8章　ゲーム理論

> **相手の行動によって、自分の結果が変わる**状況での**意思決定**を分析する理論です。**少数の企業の競争（寡占）**、**国どうしの交渉**、**入札**などに使われます。

## 1. ゲームの構成要素

| 要素 | 内容 |
| --- | --- |
| プレイヤー | 意思決定する主体（企業・国・個人） |
| 戦略 | 各プレイヤーが選べる行動 |
| 利得 | 結果から得られる満足・利益 |

## 2. 囚人のジレンマ

2人の容疑者が別々に取り調べを受けます。**利得（刑期の短さ。マイナスは懲役年数）**は次のとおりです。

| | Bが黙秘 | Bが自白 |
| --- | --- | --- |
| **Aが黙秘** | **A −1、B −1** | A −3、B 0 |
| **Aが自白** | A 0、B −3 | **A −2、B −2** |

- Aにとって、**Bがどちらを選んでも、自白の方が得**（−1 → 0、−3 → −2）。これを**支配戦略**と呼びます。
- Bにとっても同じで、**2人とも自白**を選び、**(−2、−2)**になる。
- 2人とも黙秘すれば**(−1、−1)**で**両者にとって、より良い**のに、**個人の合理的な選択が全体の悪い結果を招く**。

**例**：**企業どうしの値下げ競争・軍拡競争・共有資源の乱獲**は、この構造で説明されます。

## 3. ナッシュ均衡

> **ナッシュ均衡：各プレイヤーが相手の戦略を所与として、自分の戦略を変える動機を持たない状態。**

囚人のジレンマの**ナッシュ均衡は、（自白、自白）**です。

### 見つけ方

各プレイヤーの**最適な反応（相手の選択ごとの自分の最善）に印を付け**、**両方に印のあるマス**が、ナッシュ均衡です。

### 次の2つのゲームでは

**調整ゲーム（男女の争い）**：2人が一緒に出かけたい。Aは映画、Bは野球が好きだが、**一緒にいることが一番大事**。

| | B映画 | B野球 |
| --- | --- | --- |
| **A映画** | **2、1** | 0、0 |
| **A野球** | 0、0 | **1、2** |

**ナッシュ均衡が2つ**（映画・映画／野球・野球）あります。**どちらになるかは、ルールだけでは決まりません**。

**チキンゲーム**：向かい合って走り、先によけた方が負け。

| | B直進 | Bよける |
| --- | --- | --- |
| **A直進** | −10、−10（衝突） | 5、0 |
| **Aよける** | 0、5 | 1、1 |

**ナッシュ均衡は「一方が直進、他方がよける」**の2つです。

## 4. 試してみる

2×2のゲームの利得を入力して、**純粋戦略のナッシュ均衡**を調べます。

<div id="ng" style="border:1px solid #999;padding:10px;margin:10px 0">
<table style="border-collapse:collapse"><tr><td></td><td style="padding:4px">B：左</td><td style="padding:4px">B：右</td></tr>
<tr><td style="padding:4px">A：上</td><td><input id="ng-00a" type="number" value="-1" style="width:50px"> , <input id="ng-00b" type="number" value="-1" style="width:50px"></td><td><input id="ng-01a" type="number" value="-3" style="width:50px"> , <input id="ng-01b" type="number" value="0" style="width:50px"></td></tr>
<tr><td style="padding:4px">A：下</td><td><input id="ng-10a" type="number" value="0" style="width:50px"> , <input id="ng-10b" type="number" value="-3" style="width:50px"></td><td><input id="ng-11a" type="number" value="-2" style="width:50px"> , <input id="ng-11b" type="number" value="-2" style="width:50px"></td></tr></table>
<p style="font-size:90%">（各マスは「Aの利得 , Bの利得」）</p>
<button id="ng-go" type="button" style="padding:4px 14px">ナッシュ均衡を調べる</button>
<div id="ng-out" style="margin-top:6px"></div>
</div>

<script>
(function(){
  var $=function(i){return document.getElementById(i);};
  var nm=[['上','下'],['左','右']];
  function v(id){return parseFloat($(id).value);}
  function go(){
    var a=[[v('ng-00a'),v('ng-01a')],[v('ng-10a'),v('ng-11a')]];
    var b=[[v('ng-00b'),v('ng-01b')],[v('ng-10b'),v('ng-11b')]];
    var res=[],i,j;
    for(i=0;i<2;i++){for(j=0;j<2;j++){
      var okA=a[i][j]>=a[1-i][j];
      var okB=b[i][j]>=b[i][1-j];
      if(okA&&okB){res.push('（A：'+nm[0][i]+'、B：'+nm[1][j]+'）利得 '+a[i][j]+' , '+b[i][j]);}
    }}
    $('ng-out').innerHTML=res.length?'純粋戦略のナッシュ均衡：<br>'+res.join('<br>'):'純粋戦略のナッシュ均衡はありません（混合戦略を考えます）。';
  }
  $('ng-go').onclick=go;go();
})();
</script>

## 5. 混合戦略

**ジャンケンやコイン合わせ**には、**純粋戦略のナッシュ均衡がありません**。**確率的に選ぶ**（混合戦略）と均衡が存在します（**ナッシュの定理：有限ゲームには、混合戦略まで含めると必ず均衡がある**）。ジャンケンの場合は、**3つの手をそれぞれ1/3の確率で出す**のが均衡です。

## 6. 逐次ゲームと信頼性

**順番に行動する**ゲームは**後ろから考える（後ろ向き帰納法）**のが基本です。

**例（参入ゲーム）**：新規企業が参入するかを決め、既存企業が「価格競争」か「共存」を選びます。

- **既存企業が「価格競争する」と脅しても、実際に参入されたあとは、共存の方が得**なら、**その脅しは信頼できません**（**空脅し**）。
- **参入前に、設備を増やしておく**など、**後戻りできない行動**（コミットメント）で、脅しを**信頼できるものにする**ことがあります。

## 7. 繰り返しゲーム

**囚人のジレンマを何度も繰り返す**と、**協力が成り立つ**場合があります。

| 戦略 | 内容 |
| --- | --- |
| **しっぺ返し（Tit for Tat）** | 最初は協力。**以降は、前回の相手と同じ行動**をする |
| トリガー戦略 | 相手が裏切ったら、**ずっと裏切る** |

**将来の利益が十分に大きい（先を見ている）**ほど、**裏切りの誘惑が、協力の利益より小さくなる**ため、**談合（カルテル）**が維持されやすくなります。

## 8. 寡占：クールノー競争

**2社が同じ財を作り、互いの生産量を所与として決める**モデルです。**需要が P ＝ 100 − Q（Q ＝ q1 ＋ q2）、限界費用がともに10**とします。

企業1の利潤は、(100 − q1 − q2 − 10) × q1。最大にする q1 は、**q1 ＝ (90 − q2) ÷ 2**（**反応曲線**）。企業2も、同じ形です。

<figure style="margin:1em 0;text-align:center"><svg viewBox="0 0 480 360" style="width:100%;max-width:480px;height:auto" role="img" aria-label="クールノー均衡"><line x1="58" y1="18" x2="58" y2="316" stroke="currentColor" stroke-width="1.5"/><line x1="58" y1="316" x2="456" y2="316" stroke="currentColor" stroke-width="1.5"/><text x="456" y="348" text-anchor="end" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">企業1の生産量 q1</text><text x="18" y="14" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">企業2の生産量 q2</text><line x1="58.0" y1="181.9" x2="416.2" y2="316.0" stroke="#3a6ea5" stroke-width="2.5"/><line x1="58.0" y1="47.8" x2="237.1" y2="316.0" stroke="#c0392b" stroke-width="2.5"/><circle cx="177.4" cy="226.6" r="6" fill="#2e8b57"/><text x="185.4" y="218.6" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="#2e8b57" stroke="none">クールノー均衡 (30,30)</text><line x1="177.4" y1="316.0" x2="177.4" y2="226.6" stroke="currentColor" stroke-width="1" stroke-dasharray="5,4"/><line x1="58.0" y1="226.6" x2="177.4" y2="226.6" stroke="currentColor" stroke-width="1" stroke-dasharray="5,4"/><text x="177.4" y="332.0" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">30</text><text x="52.0" y="230.6" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">30</text><text x="376.4" y="292.1" text-anchor="end" font-size="11" font-family="sans-serif" fill="#3a6ea5" stroke="none">企業1の反応曲線</text><text x="66.0" y="53.8" text-anchor="start" font-size="11" font-family="sans-serif" fill="#c0392b" stroke="none">企業2の反応曲線</text></svg><figcaption style="font-size:90%">反応曲線の交点がクールノー（ナッシュ）均衡</figcaption></figure>

| | 完全競争 | **クールノー（2社）** | 独占（共謀） |
| --- | --- | --- | --- |
| 総生産量 | 90 | **60**（30＋30） | 45 |
| 価格 | 10 | **40** | 55 |
| 各社の利潤 | 0 | **900** | **1,012.5**（22.5×45） |

- **クールノー均衡は、完全競争と独占の中間**です。
- **共謀すれば、2社とも得**（900 → 1,012.5）ですが、**各社が相手の共謀を前提に、もっと作りたくなる**ので、**囚人のジレンマの構造**です。

## 9. 実社会への応用

| 場面 | 見方 |
| --- | --- |
| 入札・オークション | 戦略的に入札額を決める |
| 軍縮・環境協定 | 全員が協力すれば得だが、**抜け駆けの誘惑** |
| 労使交渉 | 交渉の**脅し**と**信頼性** |
| 企業の価格競争 | 値下げ競争・カルテルの維持と崩壊 |

## この章の用語

| 用語 | 英語 | 意味 |
| --- | --- | --- |
| **ゲーム理論** | game theory | 相手の行動で結果が変わる状況の意思決定の分析 |
| **プレイヤー** | player | 意思決定する主体 |
| **戦略** | strategy | プレイヤーが選べる行動の計画 |
| **利得** | payoff | 結果から得られる満足や利益 |
| **支配戦略** | dominant strategy | 相手が何を選んでも、最善となる戦略 |
| **ナッシュ均衡** | Nash equilibrium | 相手の戦略を所与として、誰も戦略を変えたくない状態 |
| **囚人のジレンマ** | prisoner's dilemma | 個人の合理的な選択が、全体の悪い結果を招くゲーム |
| **混合戦略** | mixed strategy | 確率的に行動を選ぶ戦略 |
| **後ろ向き帰納法** | backward induction | 最後の手番から、順に最善を考える方法 |
| **コミットメント** | commitment | 後戻りできない行動で、脅しや約束を信頼できるものにすること |
| **しっぺ返し** | tit for tat | 最初は協力し、以降は相手の前回の行動をまねる戦略 |
| **クールノー競争** | Cournot competition | 企業が、生産量を同時に決める寡占のモデル |
| **反応曲線** | reaction curve | 相手の生産量に対する、自分の最適な生産量 |
| **寡占** | oligopoly | 少数の企業が支配する市場 |

（全章の用語は[用語集](./glossary.html)にまとめています。）

## 練習問題

1. 囚人のジレンマで、（黙秘、黙秘）がナッシュ均衡にならない理由は。
2. クールノー競争で、需要が P ＝ 100 − Q、限界費用が10のとき、企業1の反応曲線は。
3. 男女の争いのゲームに、ナッシュ均衡はいくつあるか。

**答え**：1. **どちらも、自分だけ自白すれば得をする**（変更する動機がある）ため。2. **q1 ＝ (90 − q2) ÷ 2**。3. **2つ**（純粋戦略）。

[← 前へ](./07-general-equilibrium.html)　[次：GDPとは →](./09-gdp.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
