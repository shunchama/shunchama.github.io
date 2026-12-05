---
layout: default
title: FX損益計算機（損益・必要証拠金・ロスカット水準）
parent: 投資情報
nav_order: 17
date: 2026-12-05
---

# FX損益計算機（損益・必要証拠金・ロスカット水準）

> 通貨ペア、売買の方向、約定レート、決済レート、通貨数量を入れると**損益（円）、必要証拠金、証拠金維持率、ロスカットになるレートの目安**が出ます。**計算はこのページの中で行い、入力した数字は送信・保存されません**。**簡易計算で、実際の約定結果・業者の計算とは差が出ます**（下の「注意」を参照）。

## 計算機

<div id="fx" style="border:1px solid #bbb;border-radius:8px;padding:14px;max-width:760px;background:#fff;color:#222">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px 14px">
<label>通貨ペア<br><select id="fx-pair" style="width:100%;padding:4px;background:#fff;color:#222"><option value="USDJPY">米ドル/円（USD/JPY）</option><option value="EURJPY">ユーロ/円（EUR/JPY）</option><option value="GBPJPY">英ポンド/円（GBP/JPY）</option><option value="AUDJPY">豪ドル/円（AUD/JPY）</option><option value="EURUSD">ユーロ/米ドル（EUR/USD）</option><option value="GBPUSD">英ポンド/米ドル（GBP/USD）</option><option value="AUDUSD">豪ドル/米ドル（AUD/USD）</option></select></label>
<label>売買の方向<br><select id="fx-side" style="width:100%;padding:4px;background:#fff;color:#222"><option value="buy">買い（ロング）</option><option value="sell">売り（ショート）</option></select></label>
<label>約定レート（エントリー）<br><input id="fx-entry" type="number" step="any" value="150.00" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>決済レート（または現在のレート）<br><input id="fx-exit" type="number" step="any" value="151.50" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>通貨数量（通貨）<br><input id="fx-qty" type="number" step="any" value="10000" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>レバレッジ（倍）<br><input id="fx-lev" type="number" step="any" value="25" min="1" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>口座の資金（円）<br><input id="fx-cash" type="number" step="any" value="100000" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>ロスカット維持率（%）<br><input id="fx-lc" type="number" step="any" value="100" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>スプレッド（pips）<br><input id="fx-spr" type="number" step="any" value="0.2" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>スワップ（円/日・受取は＋、支払は−）<br><input id="fx-swap" type="number" step="any" value="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>保有日数（日）<br><input id="fx-days" type="number" step="any" value="0" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label id="fx-conv-wrap">円換算に使う米ドル/円レート<br><input id="fx-conv" type="number" step="any" value="150.00" style="width:100%;padding:4px;background:#fff;color:#222"></label>
</div>
<p style="margin:10px 0 0"><button id="fx-ex1" type="button" style="padding:4px 10px">例：買いで利益</button> <button id="fx-ex2" type="button" style="padding:4px 10px">例：買いで損失</button> <button id="fx-ex3" type="button" style="padding:4px 10px">例：売りで利益</button></p>
<div id="fx-out" style="margin-top:12px;border-top:1px solid #ddd;padding-top:10px;line-height:1.8"></div>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i);};
  var f2=function(v,d){return Number(v).toLocaleString('ja-JP',{minimumFractionDigits:d||0,maximumFractionDigits:d||0});};
  var sgn=function(v,d){return (v>0?'+':v<0?'−':'')+f2(Math.abs(v),d||0);};
  function calc(){
    var pair=$('fx-pair').value, quoteJPY=pair.slice(3)==='JPY';
    $('fx-conv-wrap').style.display=quoteJPY?'none':'';
    var buy=$('fx-side').value==='buy';
    var en=parseFloat($('fx-entry').value), ex=parseFloat($('fx-exit').value), q=parseFloat($('fx-qty').value);
    var lev=parseFloat($('fx-lev').value), cash=parseFloat($('fx-cash').value), lc=parseFloat($('fx-lc').value);
    var spr=parseFloat($('fx-spr').value)||0, swap=parseFloat($('fx-swap').value)||0, days=parseFloat($('fx-days').value)||0;
    var conv=quoteJPY?1:parseFloat($('fx-conv').value);
    var out=$('fx-out');
    if(!(en>0&&ex>0&&q>0&&lev>0&&cash>=0&&conv>0)){out.textContent='数値を入力してください。';return;}
    var pip=quoteJPY?0.01:0.0001, dec=quoteJPY?2:4;
    var diff=(buy?ex-en:en-ex);
    var pips=diff/pip;
    var pnlQuote=diff*q;
    var pnlJpy=pnlQuote*conv;
    var cost=spr*pip*q*conv;
    var swapJpy=swap*days;
    var total=pnlJpy-cost+swapJpy;
    var notional=en*q*conv;
    var margin=notional/lev;
    var equity=cash+total;
    var ratio=margin>0?equity/margin*100:0;
    var effLev=cash>0?notional/cash:0;
    // ロスカット到達レート（約定時の必要証拠金で近似）
    var targetEquity=margin*lc/100;
    var pnlAtLc=targetEquity-cash-swapJpy+cost;
    var diffLc=pnlAtLc/(q*conv);
    var lcRate=buy?en+diffLc:en-diffLc;
    var cls=function(v){return v>0?'#0a7d2c':v<0?'#c0201a':'#222';};
    var h='';
    h+='<div>値幅：<b>'+sgn(pips,1)+' pips</b>（'+sgn(diff,dec)+(quoteJPY?' 円':' '+pair.slice(3))+'）</div>';
    h+='<div>値幅による損益：<b style="color:'+cls(pnlJpy)+'">'+sgn(pnlJpy)+' 円</b>'+(quoteJPY?'':'（'+sgn(pnlQuote,2)+' '+pair.slice(3)+' を円換算）')+'</div>';
    h+='<div>スプレッド費用：<b>−'+f2(cost,0)+' 円</b>　スワップ合計：<b>'+sgn(swapJpy)+' 円</b></div>';
    h+='<div style="font-size:1.15em">合計の損益：<b style="color:'+cls(total)+'">'+sgn(total)+' 円</b>';
    if(total>0)h+='（税引後の目安：<b>'+sgn(total*(1-0.20315))+' 円</b>・申告分離課税20.315%で試算）';
    h+='</div>';
    h+='<hr style="margin:8px 0">';
    h+='<div>取引額（円換算）：<b>'+f2(notional)+' 円</b>　必要証拠金：<b>'+f2(margin)+' 円</b></div>';
    h+='<div>実効レバレッジ：<b>'+f2(effLev,1)+' 倍</b>（取引額 ÷ 口座の資金）</div>';
    h+='<div>決済レート時点の有効証拠金：<b>'+f2(equity)+' 円</b>　証拠金維持率：<b>'+f2(ratio,0)+' %</b></div>';
    if(cash<margin)h+='<div style="color:#c0201a">⚠ 口座の資金が、必要証拠金に足りません。</div>';
    if(ratio<lc)h+='<div style="color:#c0201a">⚠ 維持率がロスカット水準（'+lc+'%）を下回っています。強制決済される水準です。</div>';
    h+='<div>ロスカット水準（維持率 '+lc+'%）になるレートの目安：<b>'+f2(lcRate,dec)+'</b>（約定レートから '+sgn((lcRate-en)/pip,0)+' pips）</div>';
    out.innerHTML=h;
  }
  var ids=['fx-pair','fx-side','fx-entry','fx-exit','fx-qty','fx-lev','fx-cash','fx-lc','fx-spr','fx-swap','fx-days','fx-conv'];
  ids.forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc);});
  function setEx(side,en,ex){$('fx-pair').value='USDJPY';$('fx-side').value=side;$('fx-entry').value=en;$('fx-exit').value=ex;$('fx-qty').value=10000;$('fx-cash').value=100000;calc();}
  $('fx-ex1').addEventListener('click',function(){setEx('buy',150,151.5);});
  $('fx-ex2').addEventListener('click',function(){setEx('buy',150,149);});
  $('fx-ex3').addEventListener('click',function(){setEx('sell',150,148.5);});
  calc();
})();
</script>

## 出力の見方

| 項目 | 意味 |
| --- | --- |
| **値幅（pips）** | **決済レートと約定レートの差。買いなら「決済−約定」、売りなら「約定−決済」**。**円が決済通貨のペアでは、0.01円＝1pip**。**ドル建ての通貨ペア（ユーロ/ドルなど）では0.0001＝1pip** |
| **値幅による損益** | **値幅 × 通貨数量**。**円以外が決済通貨のペアでは、入力した米ドル/円レートで円に換算** |
| **スプレッド費用** | **スプレッド（pips）× 通貨数量**。**約定の時点で、すでに含み損として発生するコスト** |
| **スワップ合計** | **1日あたりのスワップ × 保有日数**（**業者の画面の数字を入力**） |
| **必要証拠金** | **約定レート × 通貨数量 ÷ レバレッジ**（**円換算**） |
| **証拠金維持率** | **（口座の資金 ＋ 合計の損益）÷ 必要証拠金 × 100**（**決済レートのときの値**） |
| **実効レバレッジ** | **取引額 ÷ 口座の資金**。**低いほど、ロスカットまでの余裕が大きい** |
| **ロスカットのレート** | **維持率が設定した水準になる、レートの目安** |

## 計算の例（初期値）
- **米ドル/円、買い、150.00円で1万ドル、151.50円で決済**。
- **値幅 ＋150pips、損益 ＋15,000円、スプレッド0.2pips（−20円）、合計 ＋14,980円**。
- **必要証拠金（25倍）は 60,000円**。**口座の資金が10万円なら、維持率は約192%**。

## 注意（この計算機の限界）
- **必要証拠金は、約定レートで計算した簡易値**です。**実際には、業者が日々の（現在の）レートで必要証拠金を再計算**します（**そのため、ロスカットのレートは実際とずれます**）。
- **ロスカットの判定の方法・維持率の基準は業者ごとに違います**（**ロスカット水準は50%や100%など**）。**業者の説明を確認してください**。
- **約定の滑り（スリッページ）、スプレッドの拡大、スワップの変動は反映していません**。
- **スワップ・手数料は、入力した数字のとおりに計算します**（**業者によって、無料の場合もあります**）。
- **税金は、日本の個人の店頭FXの申告分離課税（20.315%）で試算した、利益の場合の目安**です。**損失の繰越控除や、ほかの所得・損益との関係は反映していません**。**最新の制度は、国税庁で確認してください**。
- **日本の個人のレバレッジ上限は規制で25倍**です（**国内の店頭FX**）。**海外業者・DEXなどには、別の条件があります**。

## 関連ページ
- [FX・CFD・DEXの違いと仕組み](./fx-cfd-dex.html)
- [CFD損益計算機](./cfd-calc.html)
- [投資用語集：リスク・デリバティブ](./glossary/)

> **注意**：**本ページは、計算の学習・確認用の道具で、投資の勧誘や助言ではありません**。**FXは、元本を超える損失につながる可能性があります**。

[← 投資情報に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
