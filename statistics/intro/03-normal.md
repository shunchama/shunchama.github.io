---
layout: default
title: 3. 正規分布と中心極限定理
parent: 統計学入門講座
grand_parent: 統計
nav_order: 3
date: 2026-12-22
---

# 3. 正規分布と中心極限定理

## 正規分布

平均を中心に左右対称の釣り鐘型の分布です。形は、**平均μと標準偏差σ**だけで決まります。

| 範囲 | 含まれる割合（理論値） |
| --- | --- |
| 平均±1σ | 約68.3% |
| 平均±2σ | 約95.4% |
| 平均±3σ | 約99.7% |

## 標準化（z得点）

`z = (x − 平均) ÷ 標準偏差`

異なる単位のデータも同じものさしで比べられます。偏差値は、`50 + 10×z`です。

例：平均68、標準偏差9のテストで83点なら、z≒1.67、偏差値は約66.7です。

## 中心極限定理

> **元の分布がどんな形でも、標本の大きさnが十分に大きければ、標本平均の分布は正規分布に近づく。**

標本平均の標準偏差（**標準誤差**）は、`σ ÷ √n`です。nを4倍にすると誤差は半分になります。「データを増やせば精度が上がる」の数学的な根拠ですが、**精度は√nでしか上がらない**点も大切です。

## 試す

サイコロのn個の平均を2000回繰り返して、分布を見ます（nを増やすと山の形に近づきます）。

<div id="clt" style="border:1px solid #999;padding:10px;margin:10px 0">
<label>1回の平均に使うサイコロの数 n <input id="clt-n" type="number" value="1" min="1" max="200" style="width:70px"></label>
<button id="clt-go" type="button" style="margin-left:8px;padding:4px 14px">実行</button>
<canvas id="clt-c" width="560" height="200" style="display:block;width:100%;max-width:560px;margin-top:8px;background:#fff"></canvas>
<div id="clt-t"></div>
</div>

<script>
(function(){
  var $=function(i){return document.getElementById(i);};
  function go(){
    var n=Math.max(1,Math.min(200,parseInt($('clt-n').value,10)||1)),T=2000,bins=[],i,j,k;
    var L=1,H=6,B=40;
    for(i=0;i<B;i++){bins.push(0);}
    var s1=0,s2=0;
    for(i=0;i<T;i++){
      var s=0;
      for(j=0;j<n;j++){s+=1+Math.floor(Math.random()*6);}
      var m=s/n;s1+=m;s2+=m*m;
      k=Math.min(B-1,Math.floor((m-L)/(H-L)*B));bins[k]++;
    }
    var c=$('clt-c'),g=c.getContext('2d'),mx=Math.max.apply(null,bins);
    g.clearRect(0,0,c.width,c.height);g.fillStyle='#3a6ea5';
    var w=c.width/B;
    for(i=0;i<B;i++){var h=bins[i]/mx*(c.height-10);g.fillRect(i*w+1,c.height-h,w-2,h);}
    var mean=s1/T,sd=Math.sqrt(s2/T-mean*mean);
    $('clt-t').textContent='標本平均の平均 '+mean.toFixed(3)+'、標準偏差 '+sd.toFixed(3)+'（理論値 '+(1.708/Math.sqrt(n)).toFixed(3)+'）。横軸は1〜6。';
  }
  $('clt-go').onclick=go;
  go();
})();
</script>

サイコロ1個の標準偏差は約1.708です。nを増やすと山が細くなって、標準偏差が`1.708÷√n`に近づくのが確認できます。

## 練習問題

1. 平均50、標準偏差10の正規分布で、60点はz得点いくつか。偏差値は。
2. 標準誤差を半分にするには、標本数を何倍にするか。

**答え**：1. z=1、偏差値60。2. 4倍。

[← 前へ](./02-probability.html)　[次：推定 →](./04-estimation.html)

---

© 2026 shunchama. Built with GitHub Pages.
