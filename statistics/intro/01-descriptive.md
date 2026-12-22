---
layout: default
title: 1. データの要約
parent: 統計学入門講座
grand_parent: 統計
nav_order: 1
date: 2026-12-22
---

# 1. データの要約

集めたデータを**少数の数字**で言い表すのが記述統計です。

## 例題データ

10人のテストの点数を使います。

`52, 58, 61, 65, 67, 70, 72, 75, 78, 82`

## 代表値（真ん中を表す）

| 名前 | 意味 | 例題の値 |
| --- | --- | --- |
| 平均 | 合計 ÷ 個数 | 68.0 |
| 中央値 | 並べて真ん中の値 | 68.5（67と70の間） |
| 最頻値 | 最も多い値 | この例では、なし |

平均は**外れ値に引っ張られます**。年収のように、一部が極端に大きいデータでは、**中央値の方が実感に近い**ことが多いです。

## ばらつき（散らばりを表す）

- **分散**：平均からの差を2乗して、平均したもの。
- **標準偏差**：分散の平方根。元のデータと同じ単位で読めます。

例題の値は次のとおりです。

| 種類 | 割る数 | 分散 | 標準偏差 |
| --- | --- | --- | --- |
| 母分散（データが全体のすべて） | n（=10） | 78.0 | 約8.83 |
| 不偏分散（データは標本） | n−1（=9） | 約86.67 | 約9.31 |

「**標本から全体を推測する**」ときは、n−1で割る不偏分散を使うのが標準です。理由は[第4章](./04-estimation.html)で触れます。

## 四分位と箱ひげ図

データを小さい順に並べて4等分した境目が四分位数です。真ん中が中央値で**四分位範囲（Q3−Q1）**は、外れ値に強いばらつきの指標です。箱ひげ図は、この数字を図にしたものです。

## 計算してみる

数字をカンマかスペースで区切って入力してください。

<div id="ds" style="border:1px solid #999;padding:10px;margin:10px 0">
<textarea id="ds-in" rows="2" style="width:100%;padding:4px;background:#fff;color:#222">52, 58, 61, 65, 67, 70, 72, 75, 78, 82</textarea>
<button id="ds-go" type="button" style="margin:6px 0;padding:4px 14px">計算</button>
<div id="ds-out"></div>
</div>

<script>
(function(){
  var $=function(i){return document.getElementById(i);};
  function f(x){return (Math.round(x*1000)/1000).toString();}
  function go(){
    var a=$('ds-in').value.split(/[\s,、]+/).filter(function(s){return s!=='';}).map(Number);
    if(a.length<2||a.some(isNaN)){$('ds-out').textContent='2個以上の数字を入力してください。';return;}
    a.sort(function(x,y){return x-y;});
    var n=a.length,m=a.reduce(function(s,x){return s+x;},0)/n;
    var ss=a.reduce(function(s,x){return s+(x-m)*(x-m);},0);
    var med=n%2?a[(n-1)/2]:(a[n/2-1]+a[n/2])/2;
    $('ds-out').innerHTML='個数 '+n+'<br>平均 '+f(m)+'<br>中央値 '+f(med)+'<br>最小 '+f(a[0])+' / 最大 '+f(a[n-1])+'<br>母分散 '+f(ss/n)+'（標準偏差 '+f(Math.sqrt(ss/n))+'）<br>不偏分散 '+f(ss/(n-1))+'（標準偏差 '+f(Math.sqrt(ss/(n-1)))+'）';
  }
  $('ds-go').onclick=go;
  go();
})();
</script>

## 練習問題

1. `2, 4, 4, 4, 5, 5, 7, 9`の平均と母標準偏差は。
2. 平均と中央値が大きく違うとき、何が考えられるか。

**答え**：1. 平均5、母標準偏差2。2. 一部の極端に大きい（または小さい）値の影響。分布が左右対称でない可能性。

[← 講座トップ](./)　[次：確率の基本 →](./02-probability.html)

---

© 2026 shunchama. Built with GitHub Pages.
