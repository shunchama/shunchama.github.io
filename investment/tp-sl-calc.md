---
layout: default
title: 利確・損切り価格の計算機（ATR対応）
parent: 投資情報
nav_order: 23
date: 2026-12-16
---

# 利確・損切り価格の計算機（ATR対応）

> エントリー価格と**損切りの決め方（値幅・%・ATR倍率）**、**目標RR（リスクリワード）**を入れると、**損切り・利確の価格そのもの**と、**数量・必要勝率・期待値**が出ます。[リスクリワード計算機](./risk-reward.html)が「決めた損切り・利確の価格から、数量やRRを逆算する」のに対し、こちらは**「どこに損切り・利確を置くか」を先に計算する**ものです。計算はこのページの中で行い、入力した数字は送信・保存されません。

## 計算機

<div id="tpsl" style="border:1px solid #bbb;border-radius:8px;padding:14px;max-width:760px;background:#fff;color:#222">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px 14px">
<label>売買の方向<br><select id="tpsl-side" style="width:100%;padding:4px;background:#fff;color:#222"><option value="buy">買い（ロング）</option><option value="sell">売り（ショート）</option></select></label>
<label>エントリー価格（円）<br><input id="tpsl-entry" type="number" step="any" value="150.00" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>損切りの決め方<br><select id="tpsl-method" style="width:100%;padding:4px;background:#fff;color:#222"><option value="atr">ATR倍率で指定</option><option value="pct">％で指定</option><option value="yen">値幅（円）で指定</option></select></label>
<label id="tpsl-atr-wrap">ATR（値幅・円）<br><input id="tpsl-atr" type="number" step="any" value="0.60" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label id="tpsl-atrmult-wrap">ATR倍率<br><input id="tpsl-atrmult" type="number" step="any" value="1.5" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label id="tpsl-pct-wrap" style="display:none">損切り％（エントリー比）<br><input id="tpsl-pct" type="number" step="any" value="0.5" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label id="tpsl-yen-wrap" style="display:none">損切り値幅（円）<br><input id="tpsl-yen" type="number" step="any" value="0.50" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>目標RR（リスクリワード）<br><input id="tpsl-rr" type="number" step="any" value="2" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>口座の資金（円）<br><input id="tpsl-cash" type="number" step="any" value="1000000" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>1回で許容するリスク（資金の%）<br><input id="tpsl-risk" type="number" step="any" value="1" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>想定する勝率（%・任意）<br><input id="tpsl-win" type="number" step="any" value="40" min="0" max="100" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>最小の取引単位（株・通貨）<br><input id="tpsl-lot" type="number" step="any" value="1" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
</div>
<p style="margin:10px 0 0"><button id="tpsl-ex1" type="button" style="padding:4px 10px">例：ATR 1.5倍、買い</button> <button id="tpsl-ex2" type="button" style="padding:4px 10px">例：%指定、売り</button> <button id="tpsl-ex3" type="button" style="padding:4px 10px">例：値幅（円）指定</button></p>
<div id="tpsl-out" style="margin-top:12px;border-top:1px solid #ddd;padding-top:10px;line-height:1.8"></div>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i);};
  var f2=function(v,d){return Number(v).toLocaleString('ja-JP',{minimumFractionDigits:d||0,maximumFractionDigits:d||0});};
  var sgn=function(v,d){return (v>0?'+':v<0?'−':'')+f2(Math.abs(v),d||0);};
  function syncMethod(){
    var m=$('tpsl-method').value;
    $('tpsl-atr-wrap').style.display = m==='atr' ? '' : 'none';
    $('tpsl-atrmult-wrap').style.display = m==='atr' ? '' : 'none';
    $('tpsl-pct-wrap').style.display = m==='pct' ? '' : 'none';
    $('tpsl-yen-wrap').style.display = m==='yen' ? '' : 'none';
  }
  function calc(){
    syncMethod();
    var buy=$('tpsl-side').value==='buy';
    var en=parseFloat($('tpsl-entry').value);
    var method=$('tpsl-method').value;
    var rr=parseFloat($('tpsl-rr').value);
    var cash=parseFloat($('tpsl-cash').value), rp=parseFloat($('tpsl-risk').value);
    var win=parseFloat($('tpsl-win').value), lot=parseFloat($('tpsl-lot').value)||0;
    var out=$('tpsl-out');
    var risk;
    if(method==='atr'){
      var atr=parseFloat($('tpsl-atr').value), mult=parseFloat($('tpsl-atrmult').value);
      risk = atr*mult;
    } else if(method==='pct'){
      var pct=parseFloat($('tpsl-pct').value);
      risk = en*pct/100;
    } else {
      risk = parseFloat($('tpsl-yen').value);
    }
    if(!(en>0&&risk>0&&rr>0&&cash>0&&rp>0)){out.textContent='数値を入力してください。';return;}
    var reward = risk*rr;
    var sl = buy ? en-risk : en+risk;
    var tp = buy ? en+reward : en-reward;
    var amount = cash*rp/100;
    var raw = amount/risk;
    var qty = lot>0 ? Math.floor(raw/lot)*lot : raw;
    var loss = qty*risk;
    var profit = qty*reward;
    var value = qty*en;
    var cls=function(v){return v>0?'#0a7d2c':v<0?'#c0201a':'#222';};
    var h='';
    h+='<div>損切り値幅：<b>'+f2(risk,2)+' 円</b>　利確値幅：<b>'+f2(reward,2)+' 円</b>（RR 1:'+f2(rr,2)+'）</div>';
    h+='<div style="font-size:1.15em">損切り価格：<b>'+f2(sl,2)+'</b>　利確価格：<b>'+f2(tp,2)+'</b></div>';
    h+='<hr style="margin:8px 0">';
    h+='<div>許容する損失額：<b>'+f2(amount)+' 円</b>（資金の '+f2(rp,2)+'%）</div>';
    h+='<div>数量（許容損失 ÷ 損切り値幅）：<b>'+f2(qty,lot>0&&lot<1?2:0)+'</b></div>';
    h+='<div>損切りになった場合：<b style="color:#c0201a">−'+f2(loss)+' 円</b>　利確になった場合：<b style="color:'+cls(profit)+'">'+sgn(profit)+' 円</b></div>';
    h+='<div>取引額：<b>'+f2(value)+' 円</b>　実効レバレッジ：<b>'+f2(value/cash,1)+' 倍</b></div>';
    if(qty<=0){h+='<div style="color:#c0201a">⚠ 許容損失の範囲では、最小単位に届きません。リスク（%）を上げるか、損切り値幅を狭めてください。</div>';}
    if(method==='atr'){h+='<div style="font-size:.9em;color:#555">ATR '+f2(parseFloat($('tpsl-atr').value),2)+'円 × '+f2(parseFloat($('tpsl-atrmult').value),2)+'倍 ＝ 損切り値幅 '+f2(risk,2)+'円</div>';}
    h+='<hr style="margin:8px 0">';
    if(win>=0&&win<=100){
      var be = risk/(risk+reward)*100;
      var p=win/100;
      var evR = p*rr-(1-p);
      h+='<div>トントンになる勝率（必要勝率）：<b>'+f2(be,1)+' %</b></div>';
      h+='<div>想定する勝率 '+f2(win,1)+'% での期待値：<b style="color:'+cls(evR)+'">'+sgn(evR,2)+' R</b></div>';
      if(win<be){h+='<div style="color:#c0201a">⚠ 想定する勝率が、必要勝率より低く、期待値がマイナスです。</div>';}
    }
    out.innerHTML=h;
  }
  var ids=['tpsl-side','tpsl-entry','tpsl-method','tpsl-atr','tpsl-atrmult','tpsl-pct','tpsl-yen','tpsl-rr','tpsl-cash','tpsl-risk','tpsl-win','tpsl-lot'];
  ids.forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc);});
  function setEx(opts){
    $('tpsl-side').value=opts.side; $('tpsl-entry').value=opts.entry; $('tpsl-method').value=opts.method;
    if(opts.atr!=null)$('tpsl-atr').value=opts.atr;
    if(opts.atrmult!=null)$('tpsl-atrmult').value=opts.atrmult;
    if(opts.pct!=null)$('tpsl-pct').value=opts.pct;
    if(opts.yen!=null)$('tpsl-yen').value=opts.yen;
    $('tpsl-rr').value=opts.rr; $('tpsl-cash').value=1000000; $('tpsl-risk').value=1; $('tpsl-win').value=opts.win; $('tpsl-lot').value=1;
    calc();
  }
  $('tpsl-ex1').addEventListener('click',function(){setEx({side:'buy',entry:150,method:'atr',atr:0.6,atrmult:1.5,rr:2,win:40});});
  $('tpsl-ex2').addEventListener('click',function(){setEx({side:'sell',entry:2500,method:'pct',pct:1.0,rr:1.5,win:45});});
  $('tpsl-ex3').addEventListener('click',function(){setEx({side:'buy',entry:3000,method:'yen',yen:30,rr:2.5,win:35});});
  calc();
})();
</script>

## 出力の見方

| 項目 | 意味 |
| --- | --- |
| **ATR**（Average True Range） | **値動きの平均的な幅**を示す、テクニカル指標。日足なら「直近N日間の1日あたりの値幅の平均」。チャートツール（TradingViewなど）で表示できる |
| **ATR倍率で指定** | **ATR × 倍率**を損切り値幅にする方法。**値動きの大きさに応じて、自動的に損切り幅が調整される**のが利点（ボラティリティが大きい銘柄ほど、損切り幅も広がる） |
| **％で指定** | エントリー価格に対する、**固定の％**を損切り値幅にする方法。銘柄間で比較しやすい |
| **値幅（円）で指定** | **直近の高値・安値や、サポート・レジスタンスなど、根拠のある価格**から、そのまま値幅を入れる方法 |
| **損切り・利確価格** | 上記の値幅と目標RRから計算した、**具体的な価格** |

## ATR倍率の目安（一般的によく使われる値）

| 倍率 | 傾向 |
| --- | --- |
| 1.0〜1.5倍 | **タイトな損切り**。短期の値動きに敏感（ノイズで刈られやすい） |
| 1.5〜2.5倍 | **標準的**とされることが多い範囲 |
| 2.5〜3.5倍 | **広めの損切り**。長期保有・トレンドフォロー向け |

- 上記は、**一般的に紹介される目安**であり、最適な倍率は、銘柄・時間軸・手法によって異なります。[リスクリワード計算機](./risk-reward.html)の記録と組み合わせ、**自分の手法に合う倍率を実測で見つける**のが基本です。

## 注意
- **ATRの値は、自分でチャートツールから読み取って入力**してください（このページでは、ATRを自動計算しません）。
- 価格は「円」で入力する前提です。円以外の通貨で値が付く商品は、円に換算してから入力してください。
- 本ページは、計算の学習・確認用の道具で、投資の勧誘や助言ではありません。

## 関連ページ
- [リスクリワード計算機（数量・必要勝率・期待値）](./risk-reward.html)
- [資金管理（ポジションサイジング・破産確率・ケリー基準）](./money-management.html)
- [FX損益計算機](./fx-calc.html)
- [CFD損益計算機](./cfd-calc.html)

[← 投資情報に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
