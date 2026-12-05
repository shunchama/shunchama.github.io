---
layout: default
title: CFD損益計算機（損益・必要証拠金・ロスカット水準）
parent: 投資情報
nav_order: 18
date: 2026-12-05
---

# CFD損益計算機（損益・必要証拠金・ロスカット水準）

> 株価指数・個別株・商品などのCFDについて、**損益（円）、必要証拠金、証拠金維持率、ロスカットになる価格の目安**を計算します。**計算はこのページの中で行い、入力した数字は送信・保存されません**。**簡易計算で、業者の実際の計算とは差が出ます**（下の「注意」を参照）。

## 計算機

<div id="cfd" style="border:1px solid #bbb;border-radius:8px;padding:14px;max-width:760px;background:#fff;color:#222">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px 14px">
<label>売買の方向<br><select id="cfd-side" style="width:100%;padding:4px;background:#fff;color:#222"><option value="buy">買い（ロング）</option><option value="sell">売り（ショート）</option></select></label>
<label>価格の通貨<br><select id="cfd-cur" style="width:100%;padding:4px;background:#fff;color:#222"><option value="JPY">円</option><option value="USD">米ドル（円に換算）</option></select></label>
<label>約定価格（エントリー）<br><input id="cfd-entry" type="number" step="any" value="1000" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>決済価格（または現在の価格）<br><input id="cfd-exit" type="number" step="any" value="1100" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>数量（株・枚・単位）<br><input id="cfd-qty" type="number" step="any" value="1000" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>1単位あたりの倍率（契約サイズ）<br><input id="cfd-mult" type="number" step="any" value="1" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>レバレッジ（倍）<br><input id="cfd-lev" type="number" step="any" value="5" min="1" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>口座の資金（円）<br><input id="cfd-cash" type="number" step="any" value="200000" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>ロスカット維持率（%）<br><input id="cfd-lc" type="number" step="any" value="100" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>スプレッド（価格の単位）<br><input id="cfd-spr" type="number" step="any" value="0" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>金利調整額（円/日・受取は＋、支払は−）<br><input id="cfd-int" type="number" step="any" value="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>保有日数（日）<br><input id="cfd-days" type="number" step="any" value="0" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>配当調整額（円・受取は＋、支払は−）<br><input id="cfd-div" type="number" step="any" value="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label id="cfd-conv-wrap" style="display:none">円換算に使う米ドル/円レート<br><input id="cfd-conv" type="number" step="any" value="150.00" style="width:100%;padding:4px;background:#fff;color:#222"></label>
</div>
<p style="margin:10px 0 0"><button id="cfd-ex1" type="button" style="padding:4px 10px">例：個別株の買い（上昇）</button> <button id="cfd-ex2" type="button" style="padding:4px 10px">例：個別株の買い（下落）</button> <button id="cfd-ex3" type="button" style="padding:4px 10px">例：日経平均の売り</button></p>
<div id="cfd-out" style="margin-top:12px;border-top:1px solid #ddd;padding-top:10px;line-height:1.8"></div>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i);};
  var f2=function(v,d){return Number(v).toLocaleString('ja-JP',{minimumFractionDigits:d||0,maximumFractionDigits:d||0});};
  var sgn=function(v,d){return (v>0?'+':v<0?'−':'')+f2(Math.abs(v),d||0);};
  function calc(){
    var usd=$('cfd-cur').value==='USD';
    $('cfd-conv-wrap').style.display=usd?'':'none';
    var buy=$('cfd-side').value==='buy';
    var en=parseFloat($('cfd-entry').value), ex=parseFloat($('cfd-exit').value), q=parseFloat($('cfd-qty').value);
    var mult=parseFloat($('cfd-mult').value), lev=parseFloat($('cfd-lev').value), cash=parseFloat($('cfd-cash').value), lc=parseFloat($('cfd-lc').value);
    var spr=parseFloat($('cfd-spr').value)||0, intr=parseFloat($('cfd-int').value)||0, days=parseFloat($('cfd-days').value)||0, dv=parseFloat($('cfd-div').value)||0;
    var conv=usd?parseFloat($('cfd-conv').value):1;
    var out=$('cfd-out');
    if(!(en>0&&ex>=0&&q>0&&mult>0&&lev>0&&cash>=0&&conv>0)){out.textContent='数値を入力してください。';return;}
    var unit=usd?'ドル':'円';
    var diff=(buy?ex-en:en-ex);
    var pctMove=diff/en*100;
    var pnlQuote=diff*q*mult;
    var pnlJpy=pnlQuote*conv;
    var cost=spr*q*mult*conv;
    var adj=intr*days+dv;
    var total=pnlJpy-cost+adj;
    var notional=en*q*mult*conv;
    var margin=notional/lev;
    var equity=cash+total;
    var ratio=margin>0?equity/margin*100:0;
    var effLev=cash>0?notional/cash:0;
    var rateOnMargin=margin>0?total/margin*100:0;
    var targetEquity=margin*lc/100;
    var pnlAtLc=targetEquity-cash-adj+cost;
    var diffLc=pnlAtLc/(q*mult*conv);
    var lcPrice=buy?en+diffLc:en-diffLc;
    var cls=function(v){return v>0?'#0a7d2c':v<0?'#c0201a':'#222';};
    var h='';
    h+='<div>値動き：<b>'+sgn(diff,2)+' '+unit+'</b>（約定価格に対して <b>'+sgn(pctMove,2)+' %</b>。利益の向きなら＋、損失の向きなら−）</div>';
    h+='<div>値動きによる損益：<b style="color:'+cls(pnlJpy)+'">'+sgn(pnlJpy)+' 円</b>'+(usd?'（'+sgn(pnlQuote,2)+' ドルを円換算）':'')+'</div>';
    h+='<div>スプレッド費用：<b>−'+f2(cost,0)+' 円</b>　金利調整額・配当調整額の合計：<b>'+sgn(adj)+' 円</b></div>';
    h+='<div style="font-size:1.15em">合計の損益：<b style="color:'+cls(total)+'">'+sgn(total)+' 円</b>（必要証拠金に対して <b>'+sgn(rateOnMargin,1)+' %</b>）';
    if(total>0)h+='（税引後の目安：<b>'+sgn(total*(1-0.20315))+' 円</b>・申告分離課税20.315%で試算）';
    h+='</div>';
    h+='<hr style="margin:8px 0">';
    h+='<div>取引額（円換算）：<b>'+f2(notional)+' 円</b>　必要証拠金：<b>'+f2(margin)+' 円</b></div>';
    h+='<div>実効レバレッジ：<b>'+f2(effLev,1)+' 倍</b>（取引額 ÷ 口座の資金）</div>';
    h+='<div>決済価格時点の有効証拠金：<b>'+f2(equity)+' 円</b>　証拠金維持率：<b>'+f2(ratio,0)+' %</b></div>';
    if(cash<margin)h+='<div style="color:#c0201a">⚠ 口座の資金が、必要証拠金に足りません。</div>';
    if(ratio<lc)h+='<div style="color:#c0201a">⚠ 維持率がロスカット水準（'+lc+'%）を下回っています。強制決済される水準です。</div>';
    if(lcPrice<=0&&buy)h+='<div>ロスカット水準（維持率 '+lc+'%）：<b>価格が0以下になっても届きません</b>（口座の資金が大きい状態）。</div>';
    else h+='<div>ロスカット水準（維持率 '+lc+'%）になる価格の目安：<b>'+f2(lcPrice,2)+' '+unit+'</b>（約定価格から '+sgn((lcPrice-en)/en*100,1)+' %）</div>';
    out.innerHTML=h;
  }
  var ids=['cfd-side','cfd-cur','cfd-entry','cfd-exit','cfd-qty','cfd-mult','cfd-lev','cfd-cash','cfd-lc','cfd-spr','cfd-int','cfd-days','cfd-div','cfd-conv'];
  ids.forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc);});
  function setEx(side,en,ex,q,lev,cash){$('cfd-cur').value='JPY';$('cfd-side').value=side;$('cfd-entry').value=en;$('cfd-exit').value=ex;$('cfd-qty').value=q;$('cfd-mult').value=1;$('cfd-lev').value=lev;$('cfd-cash').value=cash;calc();}
  $('cfd-ex1').addEventListener('click',function(){setEx('buy',1000,1100,1000,5,200000);});
  $('cfd-ex2').addEventListener('click',function(){setEx('buy',1000,800,1000,5,200000);});
  $('cfd-ex3').addEventListener('click',function(){setEx('sell',40000,39000,10,10,100000);});
  calc();
})();
</script>

## 出力の見方

| 項目 | 意味 |
| --- | --- |
| **値動き** | **買いなら「決済価格−約定価格」、売りなら「約定価格−決済価格」**。**利益の向きなら＋** |
| **値動きによる損益** | **値動き × 数量 × 倍率**（**米ドル建ての商品は、入力した米ドル/円レートで円に換算**） |
| **スプレッド費用** | **スプレッド（価格の単位）× 数量 × 倍率** |
| **金利調整額・配当調整額** | **業者の画面や明細にある数字を入力**（**買いは金利を支払い、売りは受け取る商品が多いが、業者・商品による**） |
| **必要証拠金** | **約定価格 × 数量 × 倍率 ÷ レバレッジ**（**円換算**） |
| **証拠金維持率** | **（口座の資金 ＋ 合計の損益）÷ 必要証拠金 × 100**（**決済価格のときの値**） |
| **実効レバレッジ** | **取引額 ÷ 口座の資金** |
| **ロスカットの価格** | **維持率が、設定した水準になる価格の目安** |

### 「1単位あたりの倍率」とは
- **CFDは商品によって「1枚（1単位）」の大きさが違います**。**例：1枚＝指数 × 1、1枚＝指数 × 10、1枚＝100株など**。
- **株の場合は「数量＝株数、倍率＝1」で入力すると簡単です**。**指数・商品は、業者の「取引単位」を確認して、倍率に入れます**。

## 計算の例（ボタンと同じ）
- **個別株の買い（上昇）**：**1,000円の株を1,000株、レバレッジ5倍で買い、1,100円で決済**。**必要証拠金は200,000円で、損益は＋100,000円**（**証拠金に対して＋50%**）。
- **個別株の買い（下落）**：**1,000円から800円に下落**すると、**損益は−200,000円で資金（200,000円）がなくなる**。**維持率は0%になり、その前にロスカットされる**。
- **日経平均の売り**：**40,000円で売り（10単位・10倍）、39,000円で決済すると＋10,000円**。

## 注意（この計算機の限界）
- **必要証拠金は、約定価格で計算した簡易値**です。**実際には、業者が、日々の価格で再計算**します（**ロスカットの価格は目安**）。
- **ロスカットの判定・維持率の基準は業者ごとに違います**。
- **スリッページ、スプレッドの拡大、取引時間外のギャップ（窓）は反映していません**。**窓があると、ロスカットの水準を超えて、大きく損失が出ることがあります**（**口座の資金を超える損失の扱いも、業者・商品による**）。
- **金利調整額・配当調整額は、入力した数字のとおりに計算**します。
- **税金は日本の個人の店頭CFD（先物取引に係る雑所得等）の利益の場合の目安（申告分離課税20.315%）**です。**損失の繰越控除や、ほかの所得との関係は反映していません**。**最新の制度は、国税庁で確認してください**。
- **日本の個人のレバレッジ上限は対象によって違います**（**例：株価指数は10倍など、規制で定められる**）。**最新の内容は、金融庁や業者の説明で確認してください**。

## 関連ページ
- [FX・CFD・DEXの違いと仕組み](./fx-cfd-dex.html)
- [FX損益計算機](./fx-calc.html)

> **注意**：**本ページは、計算の学習・確認用の道具で、投資の勧誘や助言ではありません**。**CFDは、元本を超える損失につながる可能性があります**。

[← 投資情報に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
