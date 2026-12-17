---
layout: default
title: リスクリワード計算機（数量・必要勝率・期待値）
parent: 投資情報
nav_order: 20
date: 2026-12-15
---

# リスクリワード計算機（数量・必要勝率・期待値）

> 資金、許容するリスク（%）、エントリー・損切り・利確の価格を入れると**リスクリワード（RR）、適切な数量、トントンになる勝率、期待値**が出ます。**計算はこのページの中で行い、入力した数字は送信・保存されません**。**簡易計算で、実際の約定結果とは差が出ます**（下の「注意」を参照）。

## 計算機

<div id="rr" style="border:1px solid #bbb;border-radius:8px;padding:14px;max-width:760px;background:#fff;color:#222">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px 14px">
<label>売買の方向<br><select id="rr-side" style="width:100%;padding:4px;background:#fff;color:#222"><option value="buy">買い（ロング）</option><option value="sell">売り（ショート）</option></select></label>
<label>口座の資金（円）<br><input id="rr-cash" type="number" step="any" value="1000000" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>1回で許容するリスク（資金の%）<br><input id="rr-risk" type="number" step="any" value="1" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>エントリー価格（円）<br><input id="rr-entry" type="number" step="any" value="150.00" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>損切り価格（円）<br><input id="rr-sl" type="number" step="any" value="149.50" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>利確価格（円）<br><input id="rr-tp" type="number" step="any" value="151.00" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>想定する勝率（%）<br><input id="rr-win" type="number" step="any" value="40" min="0" max="100" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>コスト（1単位あたり・往復、価格の単位）<br><input id="rr-cost" type="number" step="any" value="0" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>最小の取引単位（株・通貨）<br><input id="rr-lot" type="number" step="any" value="1" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
</div>
<p style="margin:10px 0 0"><button id="rr-ex1" type="button" style="padding:4px 10px">例：米ドル/円の買い（RR 1:2）</button> <button id="rr-ex2" type="button" style="padding:4px 10px">例：RRが小さい取引</button> <button id="rr-ex3" type="button" style="padding:4px 10px">例：売り（ショート）</button></p>
<div id="rr-out" style="margin-top:12px;border-top:1px solid #ddd;padding-top:10px;line-height:1.8"></div>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i);};
  var f2=function(v,d){return Number(v).toLocaleString('ja-JP',{minimumFractionDigits:d||0,maximumFractionDigits:d||0});};
  var sgn=function(v,d){return (v>0?'+':v<0?'−':'')+f2(Math.abs(v),d||0);};
  function calc(){
    var buy=$('rr-side').value==='buy';
    var cash=parseFloat($('rr-cash').value), rp=parseFloat($('rr-risk').value);
    var en=parseFloat($('rr-entry').value), sl=parseFloat($('rr-sl').value), tp=parseFloat($('rr-tp').value);
    var win=parseFloat($('rr-win').value), cost=parseFloat($('rr-cost').value)||0, lot=parseFloat($('rr-lot').value)||0;
    var out=$('rr-out');
    if(!(cash>0&&rp>0&&en>0&&sl>0&&tp>0&&win>=0&&win<=100)){out.textContent='数値を入力してください。';return;}
    var risk=buy?en-sl:sl-en;
    var reward=buy?tp-en:en-tp;
    var h='';
    if(!(risk>0)){out.innerHTML='<div style="color:#c0201a">⚠ 損切り価格が、エントリー価格に対して、'+(buy?'下':'上')+'になっていません。方向と価格を確認してください。</div>';return;}
    if(!(reward>0)){out.innerHTML='<div style="color:#c0201a">⚠ 利確価格が、エントリー価格に対して、'+(buy?'上':'下')+'になっていません。方向と価格を確認してください。</div>';return;}
    var effRisk=risk+cost, effReward=reward-cost;
    var rrNominal=reward/risk;
    var amount=cash*rp/100;
    var raw=amount/effRisk;
    var qty=lot>0?Math.floor(raw/lot)*lot:raw;
    var loss=qty*effRisk;
    var profit=qty*effReward;
    var value=qty*en;
    var cls=function(v){return v>0?'#0a7d2c':v<0?'#c0201a':'#222';};
    h+='<div>損切り幅：<b>'+f2(risk,2)+' 円</b>　利確幅：<b>'+f2(reward,2)+' 円</b></div>';
    h+='<div style="font-size:1.15em">リスクリワード（コスト前）：<b>1 : '+f2(rrNominal,2)+'</b></div>';
    if(cost>0){
      if(effReward>0){h+='<div>コスト込みのリスクリワード：<b>1 : '+f2(effReward/effRisk,2)+'</b>（損切り幅＋コスト＝'+f2(effRisk,2)+'、利確幅−コスト＝'+f2(effReward,2)+'）</div>';}
      else{h+='<div style="color:#c0201a">⚠ コストが利確幅以上です。利益が出ても、コスト負けになります。</div>';}
    }
    h+='<hr style="margin:8px 0">';
    h+='<div>許容する損失額：<b>'+f2(amount)+' 円</b>（資金の '+f2(rp,2)+'%）</div>';
    h+='<div>数量（許容損失 ÷ 損切り幅）：<b>'+f2(qty,lot>0&&lot<1?2:0)+'</b>（端数を切り捨て、計算上は '+f2(raw,2)+'）</div>';
    h+='<div>損切りになった場合：<b style="color:#c0201a">−'+f2(loss)+' 円</b>　利確になった場合：<b style="color:'+cls(profit)+'">'+sgn(profit)+' 円</b></div>';
    h+='<div>取引額：<b>'+f2(value)+' 円</b>　実効レバレッジ：<b>'+f2(value/cash,1)+' 倍</b>（取引額 ÷ 資金）</div>';
    if(qty<=0){h+='<div style="color:#c0201a">⚠ 許容損失の範囲では、最小単位に届きません。リスク（%）を上げるか、損切り幅を狭めてください。</div>';}
    if(value>cash*25){h+='<div style="color:#c0201a">⚠ 実効レバレッジが25倍を超えています。損切り幅に対して、数量が大きすぎる可能性があります。</div>';}
    h+='<hr style="margin:8px 0">';
    if(effReward>0){
      var rr=effReward/effRisk;
      var be=effRisk/(effRisk+effReward)*100;
      var p=win/100;
      var evR=p*rr-(1-p);
      var evYen=qty*(p*effReward-(1-p)*effRisk);
      h+='<div>トントンになる勝率（必要勝率）：<b>'+f2(be,1)+' %</b></div>';
      h+='<div>想定する勝率 '+f2(win,1)+'% での期待値：<b style="color:'+cls(evR)+'">'+sgn(evR,2)+' R</b>（1Rはリスク1回分）、金額では <b style="color:'+cls(evYen)+'">'+sgn(evYen)+' 円/回</b></div>';
      if(win<be){h+='<div style="color:#c0201a">⚠ 想定する勝率が、必要勝率より低く、期待値がマイナスです。</div>';}
      else{h+='<div>想定する勝率が、必要勝率以上で、期待値はプラスです（ただし、勝率の想定が正しい場合に限ります）。</div>';}
    }
    h+='<hr style="margin:8px 0">';
    h+='<div>連敗したときの資金の目安（毎回、資金の '+f2(rp,2)+'% を失う場合）：</div>';
    var rows=[3,5,10,20].map(function(n){var rem=cash*Math.pow(1-rp/100,n);return '<tr><td style="padding:2px 10px">'+n+'連敗</td><td style="padding:2px 10px;text-align:right">'+f2(rem)+' 円</td><td style="padding:2px 10px;text-align:right">'+f2((rem/cash-1)*100,1)+' %</td></tr>';}).join('');
    h+='<table style="border-collapse:collapse;margin-top:4px"><tbody>'+rows+'</tbody></table>';
    out.innerHTML=h;
  }
  var ids=['rr-side','rr-cash','rr-risk','rr-entry','rr-sl','rr-tp','rr-win','rr-cost','rr-lot'];
  ids.forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc);});
  function setEx(side,en,sl,tp,win,cost,lot){$('rr-side').value=side;$('rr-cash').value=1000000;$('rr-risk').value=1;$('rr-entry').value=en;$('rr-sl').value=sl;$('rr-tp').value=tp;$('rr-win').value=win;$('rr-cost').value=cost;$('rr-lot').value=lot;calc();}
  $('rr-ex1').addEventListener('click',function(){setEx('buy',150,149.5,151,40,0,1);});
  $('rr-ex2').addEventListener('click',function(){setEx('buy',150,149.5,150.3,60,0.02,1);});
  $('rr-ex3').addEventListener('click',function(){setEx('sell',150,150.5,148.5,35,0,1);});
  calc();
})();
</script>

## 出力の見方

| 項目 | 意味 |
| --- | --- |
| **損切り幅・利確幅** | **エントリー価格から、損切り価格・利確価格までの値幅**。**買いなら「エントリー−損切り」と「利確−エントリー」、売りなら逆** |
| **リスクリワード（RR）** | **利確幅 ÷ 損切り幅**。**「1 : 2」は1の損失に対して、2の利益を狙う** |
| **許容する損失額** | **資金 × リスク（%）**。**1回の取引で失ってよい上限** |
| **数量** | **許容損失額 ÷（損切り幅＋コスト）**。**端数は最小単位に切り捨て** |
| **必要勝率（トントンの勝率）** | **（損切り幅＋コスト）÷（損切り幅＋利確幅）× 100**。**これを超えれば、長期的にプラスになる（勝率の想定が正しければ）** |
| **期待値（R）** | **勝率 × RR −（1 − 勝率）**。**1回の取引で平均して、リスク何回分を得られるか** |
| **連敗の目安** | **毎回、資金の一定%を失い続けた場合の残りの資金** |

## 計算の例（初期値）
- **資金100万円、リスク1%（1万円）、150.00円で買い、損切り149.50円、利確151.00円**。
- **損切り幅 0.50円、利確幅 1.00円、RRは 1 : 2**。
- **数量 ＝ 10,000円 ÷ 0.50円 ＝ 20,000**。**損切りで−10,000円、利確で＋20,000円**。
- **必要勝率は 約33.3%**。**想定する勝率が40%なら、期待値は＋0.20R（1回あたり＋2,000円）**。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 640 290" style="width:100%;max-width:640px;height:auto" role="img" aria-label="損切りと利確とリスクリワードの関係">
<line x1="90" y1="60" x2="400" y2="60" stroke="#2fa84f" stroke-width="2" stroke-dasharray="6 4"/><text x="82" y="57" text-anchor="end" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">利確（TP）</text><text x="82" y="73" text-anchor="end" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">151.00</text><line x1="90" y1="150" x2="400" y2="150" stroke="currentColor" stroke-width="2"/><text x="82" y="147" text-anchor="end" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">エントリー</text><text x="82" y="163" text-anchor="end" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">150.00</text><line x1="90" y1="195" x2="400" y2="195" stroke="#e5484d" stroke-width="2" stroke-dasharray="6 4"/><text x="82" y="192" text-anchor="end" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">損切り（SL）</text><text x="82" y="208" text-anchor="end" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">149.50</text><polyline points="100,150 140,132 175,160 215,110 250,138 290,84 330,60" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="330" cy="60" r="5" fill="#2fa84f"/><text x="345" y="56" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">到達 → 利確</text><polyline points="440,146 440,64" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="440,64 443.0,70.3 437.0,70.3" fill="currentColor" stroke="none"/><polyline points="440,64 440,146" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="440,146 437.0,139.7 443.0,139.7" fill="currentColor" stroke="none"/><text x="450" y="109" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">リワード　1.00円</text><polyline points="440,154 440,191" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="440,191 437.0,184.7 443.0,184.7" fill="currentColor" stroke="none"/><polyline points="440,191 440,154" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="440,154 443.0,160.3 437.0,160.3" fill="currentColor" stroke="none"/><text x="450" y="176.5" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">リスク　0.50円</text><text x="450" y="227.5" text-anchor="start" font-size="16" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">RR ＝ 1 : 2</text><text x="450" y="247.5" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">必要勝率 約33%</text>
</svg>
</figure>


## 勝率とRRの関係（目安）

| リスク : リワード | トントンになる勝率 |
| --- | --- |
| 1 : 0.5 | 約67% |
| 1 : 1 | 50% |
| 1 : 1.5 | 40% |
| 1 : 2 | 約33% |
| 1 : 3 | 25% |

- **実際には、スプレッド・手数料の分だけ、トントンになる勝率が上がります**（**上の計算機の「コスト」に入れると反映されます**）。
- **RRが大きいほど、低い勝率でも成り立つ**一方、**利確幅が遠いほど、実際に到達する確率は下がる**傾向があります。**両者はセットで見ます**。

## 「理想のRR」に統計的根拠はあるのか

**「RR1:2が最適」のような、普遍的に正しい数値の根拠はありません**。あるのは、確率論的に成り立つ関係式と、実証研究が示す傾向です。

### 数学的に証明できる部分

- **必要勝率の式**（リスク÷(リスク＋リワード)）や**期待値の式**（勝率×RR−(1−勝率)）は、**確率論の定義から導かれる恒等式**です。ここは検証を要しない、数学的な事実です。

### ケリー基準：数学的に最適な賭け金比率

- **ケリー基準**（Kelly Criterion、1956年、情報理論のJohn L. Kellyが提唱）は、**長期的な資産の対数成長率を最大化する、最適な賭け金比率**を導く式です。
- 式：**f\* = (bp − q) / b**（f\*＝資金に対する賭け金比率、b＝RR、p＝勝率、q＝1−勝率）
- **期待値がプラスでも、賭け金比率を大きくしすぎると、破産確率が上がる・成長率はむしろ下がる**ことを数学的に示した点が重要です。
- ただし、**ケリー基準は、勝率とRRを正確に把握していることが前提**です。実際のトレードでは、この2つは**推定値であり、真の値ではありません**。推定誤差があるため、実務では「**フラクショナルケリー**」（ケリー基準の1/4〜1/2程度に抑える）が推奨されることが多いです。

### 「1〜2%ルール」の根拠

- **1回のリスクを資金の1〜2%に抑える**という目安は、**モンテカルロ・シミュレーション（仮想の連続試行をコンピュータで大量に再現する手法）で、破産確率と資金の回復力を比較した結果**から来ています。
- 具体的には、**勝率40〜50%程度の手法で、1回のリスクを5%以上にすると、10〜20連敗で資金の半分以上を失う確率が、無視できない水準になる**ことが、複数のシミュレーション研究（ポジションサイジング研究）で示されています。
- ただし、**これらは「仮定した勝率・RRのもとでのシミュレーション」であり、実際の相場で、その勝率・RRが維持される保証はありません**。

### RRと実証研究

- **行動ファイナンスの実証研究**（Barber & Odean, 2000など、個人投資家の取引記録を分析した研究）では、**取引回数が多い投資家ほど、手数料とタイミングの悪さで、リターンが下がる**ことが示されています。
- これは**RRと直接の関係ではありません**が、「**勝率を追い求める短期売買より、RRを大きく取り、取引回数を抑える手法の方が、手数料・スリッページの影響を受けにくい**」という、間接的な根拠にはなります。
- 一方で**「順張り（高RR・低勝率）」と「逆張り（低RR・高勝率）」のどちらが優れているかを統計的に一般化した研究は存在しません**。市場・時間軸・手法によって、最適なRRは変わるというのが、学術的にも実務的にも一般的な見解です。

### 統計的に意味を持つ、唯一のアプローチ

- RRと勝率は**独立ではなく、トレードオフの関係**にあります。利確を遠くする（RRを上げる）と到達確率（勝率）は下がる傾向があります。この関係は、相場・銘柄・時間軸ごとに異なるため、**「RR1:2が万能」という普遍的な統計はありません**。
- **唯一、統計的に意味を持つのは、「自分の手法を一定回数（最低30〜100回程度）実際に行い、実測した勝率とRRから、期待値を計算すること」**です。これは**大数の法則**（試行回数が増えるほど、実測値が真の確率に近づく）に基づく、まっとうな統計的アプローチです。

| 項目 | 統計的根拠の有無 |
| --- | --- |
| 必要勝率の計算式 | **数学的に厳密**（定義から導かれる） |
| ケリー基準 | **数学的に最適性が証明**されている（ただし前提条件つき） |
| 1〜2%ルール | **シミュレーション研究に基づく目安**（保証ではない） |
| 「RR1:2〜1:3が理想」 | **経験則**であり、**普遍的な統計的根拠はない** |
| 自分の手法の期待値 | **大数の法則に基づく、唯一の実証的な検証方法** |

## 注意（この計算機の限界）
- **価格は「円」で入力する前提**です。**円以外の通貨で値が付く商品は、円に換算してから入力してください**。
- **FXの数量は「通貨」、株は「株」、CFDは「単位」で、入力した価格と同じ基準で計算します**。**FXで、円以外が決済通貨のペアには、そのままでは使えません**。
- **損切りの滑り（スリッページ）や窓開けで、損切り価格より不利な価格で約定する**ことがあります。**その場合、実際の損失は、ここで出した額より大きくなります**。
- **勝率は「想定」で、実際の値ではありません**。**自分の過去の取引の記録（最低でも数十回以上）から、実際の勝率とRRを出して、使ってください**。
- **期待値がプラスでも、連敗は起きます**（**連敗の目安の表で確認できます**）。**資金の何%まで下がったら取引を止める、という基準も、事前に決めておきます**。
- **税金・金利・スワップ・配当は反映していません**。
- **リスク（%）の目安として、1〜2%程度がよく挙げられますが、これは一般的な目安で、利益を保証するものではありません**。

## 関連ページ
- [利確・損切り価格の計算機（ATR対応）](./tp-sl-calc.html)：エントリー価格から、損切り・利確の価格そのものを計算
- [投資心理学（認知バイアス一覧と対策）](./psychology.html)：損切りができない・早く利確してしまう理由と対策
- [資金管理（ポジションサイジング・破産確率・ケリー基準）](./money-management.html)：連敗シミュレーション、ケリー基準
- [FX損益計算機](./fx-calc.html)
- [CFD損益計算機](./cfd-calc.html)
- [FX・CFD・DEXの違いと仕組み](./fx-cfd-dex.html)

> **注意**：**本ページは、計算の学習・確認用の道具で、投資の勧誘や助言ではありません**。**投資は、元本を超える損失につながる可能性があります**。

[← 投資情報に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
