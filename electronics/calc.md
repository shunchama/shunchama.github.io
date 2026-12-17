---
layout: default
title: 電子工作の計算機
parent: 電子工作
nav_order: 6
date: 2026-12-17
---

# 電子工作の計算機

> **オームの法則・LEDの抵抗値・分圧・RC回路**を計算します。**計算はこのページの中で行い、入力した数字は送信・保存されません**。実際の部品は**誤差（抵抗は±5%など）や、温度による変化**があるため、結果は**目安**として使い、**回路は、テスターで確認**してください。

## 1. オームの法則と電力

**電圧V（V）・電流I（A）・抵抗R（Ω）のうち、2つを入れてください**（空欄が計算される値）。

<div id="oh" style="border:1px solid #bbb;border-radius:8px;padding:14px;max-width:760px;background:#fff;color:#222">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px 14px">
<label>電圧 V（V）<br><input id="oh-v" type="number" step="any" value="5" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>電流 I（A）<br><input id="oh-i" type="number" step="any" value="" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>抵抗 R（Ω）<br><input id="oh-r" type="number" step="any" value="330" style="width:100%;padding:4px;background:#fff;color:#222"></label>
</div>
<div id="oh-out" style="margin-top:12px;border-top:1px solid #ddd;padding-top:10px;line-height:1.8"></div>
</div>

## 2. LEDの電流制限抵抗

**LEDは抵抗なしで電源につなぐと、電流が流れすぎて壊れます**。直列に入れる抵抗を計算します。

<div id="led" style="border:1px solid #bbb;border-radius:8px;padding:14px;max-width:760px;background:#fff;color:#222">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px 14px">
<label>電源電圧（V）<br><input id="led-vs" type="number" step="any" value="5" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>LEDの順方向電圧 Vf（V）<br><input id="led-vf" type="number" step="any" value="2.0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>LEDに流す電流（mA）<br><input id="led-if" type="number" step="any" value="10" style="width:100%;padding:4px;background:#fff;color:#222"></label>
</div>
<div id="led-out" style="margin-top:12px;border-top:1px solid #ddd;padding-top:10px;line-height:1.8"></div>
</div>

## 3. 分圧回路

**2つの抵抗で、電圧を分ける回路**です。入力電圧とR1・R2から、出力電圧を計算します。

<div id="dv" style="border:1px solid #bbb;border-radius:8px;padding:14px;max-width:760px;background:#fff;color:#222">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px 14px">
<label>入力電圧 Vin（V）<br><input id="dv-vin" type="number" step="any" value="5" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>R1（上側・Ω）<br><input id="dv-r1" type="number" step="any" value="1000" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>R2（下側・Ω）<br><input id="dv-r2" type="number" step="any" value="2000" style="width:100%;padding:4px;background:#fff;color:#222"></label>
</div>
<div id="dv-out" style="margin-top:12px;border-top:1px solid #ddd;padding-top:10px;line-height:1.8"></div>
</div>

## 4. RC回路（時定数・カットオフ周波数）

<div id="rc" style="border:1px solid #bbb;border-radius:8px;padding:14px;max-width:760px;background:#fff;color:#222">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px 14px">
<label>抵抗 R（Ω）<br><input id="rc-r" type="number" step="any" value="10000" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>コンデンサ C（µF）<br><input id="rc-c" type="number" step="any" value="100" style="width:100%;padding:4px;background:#fff;color:#222"></label>
</div>
<div id="rc-out" style="margin-top:12px;border-top:1px solid #ddd;padding-top:10px;line-height:1.8"></div>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i);};
  var num=function(i){var v=$(i).value;return v===''?NaN:parseFloat(v);};
  var f=function(v,d){return Number(v).toLocaleString('ja-JP',{minimumFractionDigits:d||0,maximumFractionDigits:d===undefined?4:d});};
  var E12=[1.0,1.2,1.5,1.8,2.2,2.7,3.3,3.9,4.7,5.6,6.8,8.2,10];
  function nextE12(r){
    var dec=Math.pow(10,Math.floor(Math.log10(r)));
    var m=r/dec;
    for(var k=0;k<E12.length;k++){ if(E12[k]>=m*(1-1e-9)) return E12[k]*dec; }
    return 10*dec;
  }
  function ohm(){
    var v=num('oh-v'),i=num('oh-i'),r=num('oh-r'),out=$('oh-out');
    var known=[v,i,r].filter(function(x){return !isNaN(x);}).length;
    if(known!==2){out.textContent='3つのうち、2つだけ入力してください（残りの1つを空欄にします）。';return;}
    if(!isNaN(v)&&!isNaN(r)){ if(r<=0){out.textContent='抵抗は、0より大きい値にしてください。';return;} i=v/r; }
    else if(!isNaN(v)&&!isNaN(i)){ if(i<=0){out.textContent='電流は、0より大きい値にしてください。';return;} r=v/i; }
    else { v=i*r; }
    var p=v*i;
    out.innerHTML='電圧 <b>'+f(v)+' V</b>　電流 <b>'+f(i)+' A</b>（'+f(i*1000)+' mA）　抵抗 <b>'+f(r)+' Ω</b><br>消費電力 <b>'+f(p)+' W</b>（'+f(p*1000)+' mW）';
  }
  function led(){
    var vs=num('led-vs'),vf=num('led-vf'),ma=num('led-if'),out=$('led-out');
    if(!(vs>0&&vf>0&&ma>0)){out.textContent='数値を入力してください。';return;}
    if(vs<=vf){out.innerHTML='<span style="color:#c0201a">⚠ 電源電圧が、LEDの順方向電圧以下です。LEDは点灯しません（または、電源を上げる必要があります）。</span>';return;}
    var i=ma/1000, r=(vs-vf)/i, std=nextE12(r);
    var ia=(vs-vf)/std, pr=ia*ia*std;
    out.innerHTML='計算上の抵抗値 <b>'+f(r,1)+' Ω</b><br>E12系列で、それ以上の値（安全側）：<b>'+f(std,0)+' Ω</b><br>その抵抗を使ったときの電流：<b>'+f(ia*1000,2)+' mA</b>　抵抗の消費電力：<b>'+f(pr*1000,1)+' mW</b>'+(pr>0.125?'<br><span style="color:#c0201a">⚠ 消費電力が1/8Wを超えます。大きな定格の抵抗を使ってください。</span>':'');
  }
  function dv(){
    var vin=num('dv-vin'),r1=num('dv-r1'),r2=num('dv-r2'),out=$('dv-out');
    if(!(vin>0&&r1>0&&r2>0)){out.textContent='数値を入力してください。';return;}
    var vout=vin*r2/(r1+r2), i=vin/(r1+r2);
    out.innerHTML='出力電圧 <b>'+f(vout,3)+' V</b>（Vinの '+f(r2/(r1+r2)*100,1)+'%）<br>分圧回路に流れる電流 <b>'+f(i*1000,3)+' mA</b><br><span style="font-size:.9em;color:#555">出力に、負荷（つないだ先の入力抵抗）が重い場合、出力電圧は下がります。</span>';
  }
  function rc(){
    var r=num('rc-r'),c=num('rc-c'),out=$('rc-out');
    if(!(r>0&&c>0)){out.textContent='数値を入力してください。';return;}
    var cf=c*1e-6, tau=r*cf, fc=1/(2*Math.PI*r*cf);
    var t=function(x){return x>=1-1e-9?f(x,3)+' 秒':x>=1e-3*(1-1e-9)?f(x*1e3,3)+' ミリ秒':f(x*1e6,3)+' マイクロ秒';};
    out.innerHTML='時定数 τ = R×C = <b>'+t(tau)+'</b><br>充電：τで約63.2%、5τ（'+t(5*tau)+'）で約99.3%<br>ローパスフィルタのカットオフ周波数 fc = 1/(2πRC) = <b>'+f(fc,2)+' Hz</b>';
  }
  [['oh',ohm,['oh-v','oh-i','oh-r']],['led',led,['led-vs','led-vf','led-if']],['dv',dv,['dv-vin','dv-r1','dv-r2']],['rc',rc,['rc-r','rc-c']]].forEach(function(g){
    g[2].forEach(function(id){$(id).addEventListener('input',g[1]);});
    g[1]();
  });
})();
</script>

## 計算の考え方

| 計算 | 式 |
| --- | --- |
| オームの法則 | **V = I × R** |
| 電力 | **P = V × I = I² × R = V² ÷ R** |
| LEDの抵抗 | **R = (電源電圧 − Vf) ÷ 電流** |
| 分圧 | **Vout = Vin × R2 ÷ (R1 + R2)** |
| RCの時定数 | **τ = R × C**（Rは「Ω」、Cは「F」で計算） |
| カットオフ周波数 | **fc = 1 ÷ (2π × R × C)** |

- **E12系列**は、抵抗器の標準的な値の並び（1.0、1.2、1.5、1.8、2.2、2.7、3.3、3.9、4.7、5.6、6.8、8.2、およびそれぞれの10倍・100倍…）。**計算値ぴったりの抵抗は、普通は売っていない**ので、**近い値を選ぶ**。
- **LEDは、計算値より小さい抵抗を選ぶと電流が増えて、寿命や安全性に影響する**ため、**E12で計算値以上の値（安全側）**を表示しています。
- **ESP32などの3.3V系のマイコンに、5Vの信号をつなぐときの分圧**は、**信号の入力側**にだけ使います（**電源の供給には使えません**）。

## 関連ページ
- [電気の基本（電圧・電流・抵抗）](./basics.html)
- [主な部品](./parts.html)

[← 電子工作に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
