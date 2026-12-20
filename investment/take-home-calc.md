---
layout: default
title: 手取りから額面年収を逆算するシミュレーター（2026年）
parent: 投資情報
nav_order: 25
date: 2026-12-20
---

# 手取りから額面年収を逆算するシミュレーター（2026年）

> **会社員（給与所得者）のおおよその手取りと額面（総支給額）の関係**を計算します。**手取り → 額面年収**の逆算と、**額面年収 → 手取り**の両方ができます。**計算はこのページの中で行い、入力した数字は送信・保存されません**。**あくまで概算**です（下の「計算の前提」と「ツールの限界」を必ず読んでください）。

## 1. シミュレーター

<div id="tk" style="border:1px solid #bbb;border-radius:8px;padding:14px;max-width:760px;background:#fff;color:#222">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px 14px">
<label>計算の向き<br><select id="tk-mode" style="width:100%;padding:4px;background:#fff;color:#222"><option value="n2g">手取り → 額面年収（逆算）</option><option value="g2n">額面年収 → 手取り</option></select></label>
<label id="tk-in-wrap"><span id="tk-in-label">手取り（万円）</span><br><input id="tk-in" type="number" step="any" value="400" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label id="tk-unit-wrap">入力の単位<br><select id="tk-unit" style="width:100%;padding:4px;background:#fff;color:#222"><option value="year">年額（1年間の手取り合計）</option><option value="month">月額（年額 ÷ 12の平均）</option></select></label>
<label>賞与（ボーナス）の指定方法<br><select id="tk-bmode" style="width:100%;padding:4px;background:#fff;color:#222"><option value="m">月給の何か月分</option><option value="a">年間の金額（万円）</option></select></label>
<label><span id="tk-bonus-lab">賞与：年間の月数</span><br><input id="tk-bonus" type="number" step="0.5" value="2" min="0" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>年齢<br><select id="tk-age" style="width:100%;padding:4px;background:#fff;color:#222"><option value="u40">40歳未満</option><option value="o40">40〜64歳（介護保険料あり）</option></select></label>
<label>扶養する家族（16歳以上）の人数<br><input id="tk-dep" type="number" step="1" value="0" min="0" max="6" style="width:100%;padding:4px;background:#fff;color:#222"></label>
</div>
<details style="margin-top:10px"><summary style="cursor:pointer">保険料率の設定（初期値：協会けんぽ 東京支部・令和8年度）</summary>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px 14px;margin-top:8px">
<label>健康保険料率（%・労使合計）<br><input id="tk-r-health" type="number" step="0.01" value="9.85" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>介護保険料率（%・労使合計）<br><input id="tk-r-kaigo" type="number" step="0.01" value="1.62" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>子ども・子育て支援金率（%・労使合計）<br><input id="tk-r-kodomo" type="number" step="0.01" value="0.23" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>厚生年金保険料率（%・労使合計）<br><input id="tk-r-pension" type="number" step="0.01" value="18.3" style="width:100%;padding:4px;background:#fff;color:#222"></label>
<label>雇用保険料率（%・労働者負担）<br><input id="tk-r-employ" type="number" step="0.01" value="0.5" style="width:100%;padding:4px;background:#fff;color:#222"></label>
</div></details>
<p style="margin:10px 0 0"><button id="tk-ex1" type="button" style="padding:4px 10px">例：手取り400万円</button> <button id="tk-ex2" type="button" style="padding:4px 10px">例：月の手取り25万円</button> <button id="tk-ex3" type="button" style="padding:4px 10px">例：額面500万円</button> <button id="tk-ex4" type="button" style="padding:4px 10px">例：額面178万円</button></p>
<div id="tk-out" style="margin-top:12px;border-top:1px solid #ddd;padding-top:10px;line-height:1.8"></div>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i);};
  var yen=function(v){return Math.round(v).toLocaleString('ja-JP');};
  var man=function(v){return (v/10000).toLocaleString('ja-JP',{minimumFractionDigits:1,maximumFractionDigits:1});};
  var pct=function(v){return v.toFixed(1)+'%';};
  function kyuyoKojo(g){
    if(g<=2200000) return 740000;
    if(g<=3600000) return g*0.3+80000;
    if(g<=6600000) return g*0.2+440000;
    if(g<=8500000) return g*0.1+1100000;
    return 1950000;
  }
  function kisoShotoku(s){
    if(s<=4890000) return 1040000;
    if(s<=6550000) return 670000;
    return 620000;
  }
  function shotokuTax(t){
    var tb=[[1950000,0.05,0],[3300000,0.10,97500],[6950000,0.20,427500],[9000000,0.23,636000],[18000000,0.33,1536000],[40000000,0.40,2796000],[1e18,0.45,4796000]];
    for(var i=0;i<tb.length;i++){ if(t<=tb[i][0]) return tb[i][1]*t-tb[i][2]; }
    return 0;
  }
  function calc(gross,o){
    var bonus,m; if(o.bAmt!==undefined){ bonus=Math.min(o.bAmt,gross); m=(gross-bonus)/12; } else { m=gross/(12+o.bonus); bonus=m*o.bonus; } var each=bonus/2;
    var hb=Math.min(m,1390000)*12+Math.min(bonus,5730000);
    var pb=Math.min(m,650000)*12+2*Math.min(each,1500000);
    var health=hb*o.rh/200, kaigo=o.o40?hb*o.rk/200:0, kodomo=hb*o.rc/200;
    var pension=pb*o.rp/200, employ=gross*o.re/100;
    var S=health+kaigo+kodomo+pension+employ;
    var s=gross-kyuyoKojo(gross);
    var T=Math.max(0,s-S-kisoShotoku(s)-380000*o.dep); T=Math.floor(T/1000)*1000;
    var base=Math.floor(shotokuTax(T)); var inc=Math.floor((base+Math.floor(base*0.021))/100)*100;
    var TJ=Math.max(0,s-S-430000-330000*o.dep); TJ=Math.floor(TJ/1000)*1000;
    var res=Math.floor(TJ*0.10/100)*100+6000;
    var lim=350000*(1+o.dep)+100000+(o.dep>0?210000:0);
    if(s<=lim) res=0;
    var er=health+kaigo+kodomo+pension+gross*0.85/100;
    return {gross:gross,net:gross-S-inc-res,S:S,health:health,kaigo:kaigo,kodomo:kodomo,pension:pension,employ:employ,inc:inc,res:res,employer:er};
  }
  function solve(net,o){
    var lo=0,hi=60000000;
    for(var i=0;i<100;i++){ var mid=(lo+hi)/2; if(calc(mid,o).net<net) lo=mid; else hi=mid; }
    return hi;
  }
  function run(){
    var mode=$('tk-mode').value, n2g=mode==='n2g';
    $('tk-in-label').textContent=n2g?'手取り（万円）':'額面年収（万円）';
    $('tk-unit-wrap').style.display=n2g?'':'none';
    var v=parseFloat($('tk-in').value)*10000, unit=$('tk-unit').value;
    var bm=$('tk-bmode').value==='a', bv=parseFloat($('tk-bonus').value);
    $('tk-bonus-lab').textContent=bm?'賞与：年間の金額（万円）':'賞与：年間の月数';
    var o={bonus:bm?0:bv,bAmt:bm?bv*10000:undefined,o40:$('tk-age').value==='o40',dep:parseInt($('tk-dep').value,10)||0,
      rh:parseFloat($('tk-r-health').value),rk:parseFloat($('tk-r-kaigo').value),rc:parseFloat($('tk-r-kodomo').value),rp:parseFloat($('tk-r-pension').value),re:parseFloat($('tk-r-employ').value)};
    var out=$('tk-out');
    if(!(v>0&&bv>=0&&(bm?bv<=5000:bv<=8)&&o.dep>=0&&o.dep<=6&&!isNaN(o.rh)&&!isNaN(o.rk)&&!isNaN(o.rc)&&!isNaN(o.rp)&&!isNaN(o.re))){out.textContent='数値を入力してください。';return;}
    var gross;
    if(n2g){
      var net=unit==='month'?v*12:v;
      if(net>calc(20000000,o).net){out.innerHTML='<span style="color:#c0201a">⚠ 額面年収2,000万円を超える範囲は、このツールの対象外です。</span>';return;}
      gross=solve(net,o);
    } else {
      gross=v;
      if(gross>20000000){out.innerHTML='<span style="color:#c0201a">⚠ 額面年収2,000万円を超える範囲は、このツールの対象外です。</span>';return;}
    }
    var r=calc(gross,o), ratio=r.net/r.gross*100, tax=r.inc+r.res;
    var h='';
    h+='<div style="font-size:1.15em">額面年収：<b id="tk-r-gross">'+yen(r.gross)+'</b> 円（約 '+man(r.gross)+' 万円）</div>';
    h+='<div>手取り（年）：<b id="tk-r-net">'+yen(r.net)+'</b> 円　（月の平均：約 '+yen(r.net/12)+' 円）　手取り率：<b>'+pct(ratio)+'</b></div>';
    var bYen=o.bAmt!==undefined?Math.min(o.bAmt,r.gross):r.gross/(12+o.bonus)*o.bonus, mYen=(r.gross-bYen)/12;
    h+='<div>額面の月給：約 '+yen(mYen)+' 円　賞与：年 '+yen(bYen)+' 円（約'+(mYen>0?(bYen/mYen).toFixed(1):'-')+'か月分）</div>';
    var rows=[['健康保険料',r.health,'tk-r-health-v'],['介護保険料',r.kaigo,'tk-r-kaigo-v'],['子ども・子育て支援金',r.kodomo,'tk-r-kodomo-v'],['厚生年金保険料',r.pension,'tk-r-pension-v'],['雇用保険料',r.employ,'tk-r-employ-v'],['所得税・復興特別所得税',r.inc,'tk-r-inc'],['住民税（所得割＋均等割等）',r.res,'tk-r-res']];
    h+='<table style="border-collapse:collapse;margin-top:8px"><thead><tr><th style="padding:2px 10px;border:1px solid #ccc">項目</th><th style="padding:2px 10px;border:1px solid #ccc">年額（円）</th><th style="padding:2px 10px;border:1px solid #ccc">額面に対する割合</th></tr></thead><tbody>';
    rows.forEach(function(x){ if(x[1]===0&&x[2]==='tk-r-kaigo-v') return; h+='<tr><td style="padding:2px 10px;border:1px solid #ccc">'+x[0]+'</td><td id="'+x[2]+'" style="padding:2px 10px;border:1px solid #ccc;text-align:right">'+yen(x[1])+'</td><td style="padding:2px 10px;border:1px solid #ccc;text-align:right">'+pct(x[1]/r.gross*100)+'</td></tr>'; });
    h+='<tr><td style="padding:2px 10px;border:1px solid #ccc"><b>差し引き合計</b></td><td style="padding:2px 10px;border:1px solid #ccc;text-align:right"><b>'+yen(r.S+tax)+'</b></td><td style="padding:2px 10px;border:1px solid #ccc;text-align:right"><b>'+pct((r.S+tax)/r.gross*100)+'</b></td></tr></tbody></table>';
    var wS=r.S/r.gross*100, wT=tax/r.gross*100, wN=r.net/r.gross*100;
    h+='<div style="margin-top:8px;display:flex;height:22px;border:1px solid #999;border-radius:4px;overflow:hidden;font-size:12px;line-height:22px;color:#222"><div style="width:'+wN+'%;background:#9bd7a6;text-align:center">手取り</div><div style="width:'+wS+'%;background:#f2c879;text-align:center">社会保険</div><div style="width:'+wT+'%;background:#f2a0a0;text-align:center">税</div></div>';
    h+='<div style="margin-top:8px;font-size:.92em">会社の負担（目安）：社会保険の事業主負担 約 <b>'+yen(r.employer)+'</b> 円（健康保険・介護・子育て支援金・厚生年金・雇用保険）。<b>会社が実際に払う総額は、額面＋この額 ＝ 約 '+yen(r.gross+r.employer)+' 円</b>（労災保険・子ども・子育て拠出金などは、含みません）。</div>';
    out.innerHTML=h;
  }
  ['tk-mode','tk-in','tk-unit','tk-bonus','tk-bmode','tk-age','tk-dep','tk-r-health','tk-r-kaigo','tk-r-kodomo','tk-r-pension','tk-r-employ'].forEach(function(id){$(id).addEventListener('input',run);$(id).addEventListener('change',run);});
  function set(mode,val,unit){ $('tk-mode').value=mode; $('tk-in').value=val; $('tk-unit').value=unit; run(); }
  $('tk-ex1').addEventListener('click',function(){set('n2g',400,'year');});
  $('tk-ex2').addEventListener('click',function(){set('n2g',25,'month');});
  $('tk-ex3').addEventListener('click',function(){set('g2n',500,'year');});
  $('tk-ex4').addEventListener('click',function(){set('g2n',178,'year');});
  run();
})();
</script>

## 2. 額面と手取りの目安表

**独身・扶養なし・40歳未満・賞与2か月分**の場合のこのモデルでの計算結果です。

| 額面年収 | 手取り（年） | 月の平均 | 手取り率 | 社会保険料 | 所得税 | 住民税 |
| --- | --- | --- | --- | --- | --- | --- |
| 300万円 | 241万円 | 20万円 | 80.4% | 44万円 | 3万円 | 12万円 |
| 400万円 | 317万円 | 26万円 | 79.4% | 59万円 | 6万円 | 18万円 |
| 500万円 | 393万円 | 33万円 | 78.6% | 73万円 | 9万円 | 25万円 |
| 600万円 | 466万円 | 39万円 | 77.6% | 88万円 | 15万円 | 31万円 |
| 700万円 | 531万円 | 44万円 | 75.9% | 103万円 | 28万円 | 38万円 |
| 800万円 | 594万円 | 49万円 | 74.2% | 118万円 | 43万円 | 46万円 |
| 1,000万円 | 718万円 | 60万円 | 71.8% | 140万円 | 80万円 | 63万円 |
| 1,200万円 | 845万円 | 70万円 | 70.4% | 154万円 | 120万円 | 81万円 |

**手取りから、額面を逆算した目安**（同じ条件）：

| 手取り（年） | 月の平均 | 額面年収の目安 |
| --- | --- | --- |
| 250万円 | 約21万円 | 約312万円 |
| 300万円 | 25万円 | 約377万円 |
| 350万円 | 約29万円 | 約443万円 |
| 400万円 | 約33万円 | 約509万円 |
| 450万円 | 37.5万円 | 約578万円 |
| 500万円 | 約42万円 | 約647万円 |
| 600万円 | 50万円 | 約810万円 |

- **おおまかに「額面の約8割（年収が低いと）〜7割（年収が高いと）が手取り」**です。
- **手取りに、1.25〜1.3倍をかけたものが、額面の目安**、と覚えておくと便利です。

## 3. 計算の前提

**令和8年（2026年）分の所得税、令和9年度の住民税、令和8年度の社会保険料率**を使い、**毎年、同じ収入が続く状態**で計算しています。**確認状況**の欄は**今回の調査で、公的な資料や複数の情報で、数字を確認できたか**を示します。

| 項目 | 内容 | 確認状況 |
| --- | --- | --- |
| 健康保険料率 | **9.85%**（協会けんぽ・東京。労使折半） | ◎ [協会けんぽ](https://www.kyoukaikenpo.or.jp/about/business/insurance_rate/rate_prefectures/r08/index.html) |
| 介護保険料率 | **1.62%**（40〜64歳。労使折半） | ◎ 同上 |
| 子ども・子育て支援金 | **0.23%**（令和8年4月分〜。労使折半） | ◎ 同上 |
| 雇用保険料率 | **0.5%**（労働者負担、一般の事業） | ◎ [厚生労働省（労働局）](https://jsite.mhlw.go.jp/yamanashi-roudoukyoku/koyouhoken_R8.html) |
| 厚生年金保険料率 | **18.3%**（労使折半） | △ 一般に知られている料率（今回は再確認していません） |
| 保険料の上限 | **厚生年金：月65万円・賞与1回150万円**、**健康保険：月139万円・賞与年573万円** | △ 同上 |
| 給与所得控除 | **220万円以下：74万円**、220〜360万円：収入×30%＋8万円、360〜660万円：×20%＋44万円、660〜850万円：×10%＋110万円、850万円超：195万円（令和8・9年分） | ○ [財務省の資料](https://www.mof.go.jp/tax_policy/tax_reform/outline/fy2026/08taikou_gaiyou.htm)と複数の解説で確認。**国税庁の最終確認を推奨** |
| 基礎控除（所得税） | **合計所得489万円以下：104万円**、489〜655万円：67万円、655万円超：62万円（令和8・9年分） | ○ 同上 |
| 扶養控除 | 所得税 **38万円**／人、住民税 **33万円**／人 | △ 一般に知られている額 |
| 所得税の税率 | **5〜45%の7段階**＋**復興特別所得税2.1%** | △ 同上 |
| 住民税 | **所得割10%**、**均等割等6,000円**（均等割5,000円＋森林環境税1,000円）、基礎控除43万円（据置） | ○ 基礎控除は[自治体の資料](https://www.city.ota.tokyo.jp/seikatsu/zeikin/kaisei/R09_kaisei.html)などで確認。ほかは一般的な額 |
| 住民税の非課税 | **1級地**（東京23区など）の基準：35万円×（1＋扶養人数）＋10万円（扶養がいる場合はさらに21万円） | △ 一般的な基準。**自治体（級地）で異なる** |

- **△の項目は、制度に大きな変更がなければ、この値ですが、今回の調査では、最新の資料で、再確認していません**。**重要な判断に使うときは、公式の資料で確認**してください。
- **料率（健康保険など）は、ページの「保険料率の設定」で変更できます**（勤務先が、協会けんぽ以外の健康保険組合の場合など）。

## 4. 知っておくべきこと

### 4-1. 額面と手取りの差は「約2〜3割」。いちばん大きいのは社会保険料

- 上の目安表のとおり、**額面年収400万円で約83万円（約21%）が差し引かれます**（社会保険料59万円、住民税18万円、所得税6万円）。
- **「税金」より、「社会保険料」の方が大きい**ことが、多くあります。**年収が800万円くらいまでは、所得税より、住民税の方が重い**です（このモデルの独身・扶養なしの場合）。

### 4-2. 住民税は「前の年の収入」にかかる

- **住民税は、前年の所得をもとに計算され、毎年6月ごろから、支払います**。
- **新社会人は1年目は住民税がなく**、**2年目から、急に手取りが減った**ように感じます。
- **転職・退職・収入が減った年は、前年の収入にかかる住民税の支払いが残るため**、**手元のお金が足りなくなりがち**です。

### 4-3. 会社は、額面のほかに「約15%」を負担している

- **社会保険料は会社と本人が半分ずつ**（雇用保険は会社の負担がやや多い）負担します。
- **額面500万円の場合、会社の負担は約75万円（約15%）**です（このモデルでの健康保険・子育て支援金・厚生年金・雇用保険の合計。労災保険などは、別）。
- つまり、**会社が、その人を雇うために払う総額は、額面の約1.15倍**です。**年金などの「将来の給付」の半分は、会社が払っている**とも言えます。

### 4-4. 賞与（ボーナス）にも、保険料がかかる

- **賞与にも、社会保険料（厚生年金・健康保険）と、所得税がかかります**。
- **保険料には、上限があります**（厚生年金は賞与1回150万円まで）。**年収が高い人では、賞与の割合で、手取りが変わる**ことがあります（このモデルで、額面1,000万円の場合：賞与なし → 約727万円、賞与2か月 → 約718万円、賞与4か月 → 約713万円）。

### 4-5. 40歳になると介護保険料が加わる

- **40〜64歳は、介護保険料がかかります**（このモデルで額面600万円の場合、**年に約4.9万円**）。

### 4-6. 年収が同じでも、手取りは人によって違う

- **扶養家族**（配偶者・子など）がいると、**所得税・住民税が減ります**。
- **勤務先の健康保険**（協会けんぽか、健康保険組合か）で、**保険料率が違います**。
- **お住まいの自治体**で**住民税の一部（均等割など）や、国民健康保険の扱い**が、異なります。
- **各種の控除**（医療費控除、住宅ローン控除、ふるさと納税、iDeCoなど）を使うと、**税金が減ります**。

### 4-7. 「年収の壁」

**年収が一定の額を超えると、税金や社会保険料の負担が、増える境目**を「年収の壁」と呼びます（令和8・9年分の内容。**複数の解説に基づく整理で、制度は見直しが続いています。最新の内容は、国税庁・厚生労働省・日本年金機構で確認**してください）。

| 目安（給与収入） | 内容 | 補足 |
| --- | --- | --- |
| **約106万円**（月8.8万円） | **社会保険（健康保険・厚生年金）に、自分で加入する対象になる**目安 | **月8.8万円という賃金要件は、2026年10月に撤廃された**とされます（複数の解説）。**週20時間以上などの要件と、勤務先の規模で判断**されます。**段階的な見直しが進んでおり、最新を確認** |
| **約119万円** | **住民税がかからなくなる**目安（単身・1級地） | **自治体（級地）で異なる** |
| **130万円** | **親や配偶者の健康保険の扶養（被扶養者）から外れる**目安 | **年間収入130万円未満**が目安。2026年4月以降、**契約上の賃金で判断する**とする解説がある。**19〜22歳は150万円**とする解説もある（要確認） |
| **136万円** | **配偶者控除**の対象になる、**配偶者の給与収入の上限**（合計所得62万円＋給与所得控除74万円） | |
| **178万円** | **本人の所得税がかからない**目安（給与所得控除74万円＋基礎控除104万円） | **社会保険料も差し引かれるため、実際に所得税がかかり始める年収はもう少し高い**（**このモデルでは、約209万円**。独身・賞与2か月） |
| **約207万円** | **配偶者特別控除**が、なくなる、**配偶者の給与収入**の目安 | 複数の解説による。要確認 |

- **「壁」を超えても、「手取りが、急に減る」とは限りません**。**社会保険に加入すると保険料を払う代わりに将来の年金や、傷病手当金などの給付が増えます**。**税金は、超えた部分にだけかかる**（累進課税）ので、**少し超えたからといって、全体が一気に課税される、わけではありません**。
- **「壁」の手前で働くのを調整するのが、有利かどうかは、家族の状況で変わります**。**目先の手取りだけでなく、将来の年金・保障も含めて**考えます。

### 4-8. 手取りを増やす・減らさない制度

| 制度 | 内容 |
| --- | --- |
| **iDeCo（個人型確定拠出年金）** | **掛金が全額、所得控除**になり、所得税・住民税が減る。**受け取るときに課税される**。**60歳まで原則、引き出せない** |
| **ふるさと納税** | **自己負担2,000円で寄附額の一部が返礼品として戻る**（**所得に応じた、上限額がある**）。**税金の前払いに近い** |
| **医療費控除** | **年間の医療費が一定額（原則10万円）を超えたとき**、超えた分が所得控除になる（確定申告が必要） |
| **住宅ローン控除** | **ローン残高に応じて、所得税（と一部は住民税）が戻る** |
| **年末調整・確定申告** | **扶養・保険料・寄附などの申告**で**払いすぎた税金が戻る**。**申告しないと戻らない** |
| **NISA** | **運用益が非課税**（手取りを増やす制度ではなく、**運用で増やした分に、税金がかからない**制度。[NISAの出口戦略](./nisa-exit.html)） |

### 4-9. 「手取り」に含まれないもの

- **通勤手当（一定額まで非課税）、会社が払う社会保険料、福利厚生**は、**「額面」とも「手取り」とも、別枠**です。**求人票の「年収」は通勤手当を含むのか、賞与を含むのか、確認**してください。
- **「手取り◯万円」の表記は会社によって、基準が違います**（賞与込みか、毎月の手取りか、など）。**比較するときは、条件をそろえる**必要があります。

## 5. このツールの限界

- **標準報酬月額の「等級」（保険料の計算に使う、決まった刻み）は考慮せず、実際の月給で計算**しています（**実際の保険料とは、年に数千円〜数万円の差が出る**ことがあります）。
- **住民税の調整控除、特定扶養（19〜22歳）、障害者・ひとり親などの控除、年末調整で使う、各種の控除は含みません**。
- **給与収入660万円未満の所得の計算には、法律で定められた表が使われるため、速算式との間で数千円のずれが、出る**ことがあります。
- **賞与は、年2回の同額**と仮定しています。**入社1年目、年の途中での転職、副業収入、個人事業主・フリーランス（国民健康保険・国民年金）は対象外**です。
- **年収2,000万円を超える範囲は対象外**です。
- **この結果は、給与明細・源泉徴収票の金額とは、一致しません**。**目安として、使い、正確な金額は、勤務先の給与担当や源泉徴収票で確認**してください。

> **注意**：本ページは、**一般的な制度の概算のための道具**で、**税務・社会保険・投資の助言ではありません**。**制度は毎年、変更されます**。

## 出典・参考

- [協会けんぽ：令和8年度の保険料率](https://www.kyoukaikenpo.or.jp/about/business/insurance_rate/rate_prefectures/r08/index.html)
- [厚生労働省（山梨労働局）：令和8年度 雇用保険料率のご案内](https://jsite.mhlw.go.jp/yamanashi-roudoukyoku/koyouhoken_R8.html)
- [財務省：令和8年度税制改正の大綱の概要](https://www.mof.go.jp/tax_policy/tax_reform/outline/fy2026/08taikou_gaiyou.htm)
- [国税庁：令和7年度税制改正による所得税の基礎控除の見直し等について](https://www.nta.go.jp/users/gensen/2025kiso/index.htm)
- [太田区：令和9年度 住民税の税制改正](https://www.city.ota.tokyo.jp/seikatsu/zeikin/kaisei/R09_kaisei.html)

## 関連ページ
- [NISAの出口戦略（いつ売るか・取り崩し方）](./nisa-exit.html)
- [資金管理（ポジションサイジング・破産確率・ケリー基準）](./money-management.html)
- [投資用語集](./glossary/)

[← 投資情報に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
