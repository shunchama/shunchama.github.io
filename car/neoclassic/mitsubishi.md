---
layout: default
title: 三菱のネオクラ車（仕様と中古価格）
parent: ネオクラ（国産旧車）
grand_parent: 車
nav_order: 5
date: 2026-12-05
---

# 三菱のネオクラ車（仕様と中古価格）

> **仕様の数値は発売当時の公称値（最高出力は自主規制の上限に近い値が多い）です**。**中古価格は、調査で確認できた数字だけを載せ、出典・時点を書きます**（**確認できなかった車種は「確認できず」と書き、数字を作りません**）。**写真は、閲覧時にWikimedia Commonsから、自由なライセンスの画像を自動で取得**します（**撮影者・ライセンスを写真の下に表示。自動検索のため、別のグレードの写真が出ることがあり、取得できないと表示されません**）。

### ランサーエボリューション（Evo I〜IX）

<figure class="nc-photo" data-q="Mitsubishi Lancer Evolution VI" data-must="lancer,evolution,evo" style="display:none;margin:6px 0;max-width:480px"></figure>

| 項目 | 内容 |
| --- | --- |
| **生産期間（目安）** | 1992〜2007年（Evo X：2007〜2015） |
| **エンジン** | 4G63 2.0L 直4 ターボ（Evo X：4B11） |
| **最高出力** | Evo I：250ps → Evo IV〜IX：280ps（自主規制値） |
| **駆動** | フルタイム4WD（AYC、ACDなど） |
| **特徴** | WRC（世界ラリー選手権）のホモロゲーション用 |

- **セダンの小型車を4WDターボのラリー仕様に仕立てたシリーズ**。**Evo VIには、トミ・マキネンのエディションがある**（**TME、限定**）。
- **Evo IX MRなど、後期はターボの応答や、車体の制御が進んでいる**。

**中古価格**：**今回の調査では、世代別の平均値を確認できず**。**走行距離が少なく状態の良い個体や、MTの限定車は高値の傾向とされる**。

### GTO（Z15A／Z16A）

<figure class="nc-photo" data-q="Mitsubishi GTO 3000GT VR-4" data-must="gto,3000gt,vr-4,z16a,z15a" style="display:none;margin:6px 0;max-width:480px"></figure>

| 項目 | 内容 |
| --- | --- |
| **生産期間（目安）** | 1990〜2000年 |
| **エンジン** | 6G72 3.0L V6 ツインターボ |
| **最高出力** | 280ps（自主規制値） |
| **駆動** | フルタイム4WD（4輪操舵・可変エアロなどを装備） |

- **ハイテク装備が多い、大型の4WDターボ**。**車重は約1.7t前後**。

**中古価格**：**今回の調査では、信頼できる相場の数字を確認できず**。

### FTO（DE3A）

<figure class="nc-photo" data-q="Mitsubishi FTO GPX" data-must="fto,de3a" style="display:none;margin:6px 0;max-width:480px"></figure>

| 項目 | 内容 |
| --- | --- |
| **生産期間（目安）** | 1994〜2000年 |
| **エンジン** | 6A12 2.0L V6 DOHC MIVEC（GPVR） |
| **最高出力** | 200ps（GPVR） |
| **駆動** | FF |

- **V6のFFクーペ**。**MIVEC（可変バルブ機構）搭載車は200ps**。

**中古価格**：**今回の調査では、相場の情報は見つからず**。

## 関連ページ

- [ネオクラ（国産旧車）の総覧・中古価格の見方](./)
- [車の用語集](../glossary.html)
- [車のトップ](../)

[← ネオクラ（国産旧車）に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.

<script>
(function(){
  var figs=document.querySelectorAll('.nc-photo');
  function strip(h){var d=new DOMParser().parseFromString(h||'','text/html');return (d.body.textContent||'').replace(/\s+/g,' ').trim();}
  function load(fig){
    var q=fig.getAttribute('data-q'), must=(fig.getAttribute('data-must')||'').toLowerCase().split(',').filter(Boolean);
    var url='https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrsearch='+encodeURIComponent(q+' filetype:bitmap')+'&gsrnamespace=6&gsrlimit=8&prop=imageinfo&iiprop=url|extmetadata|mime&iiurlwidth=640&format=json&origin=*';
    fetch(url).then(function(r){return r.json();}).then(function(j){
      var pages=j&&j.query&&j.query.pages?Object.keys(j.query.pages).map(function(k){return j.query.pages[k];}):[];
      pages.sort(function(a,b){return (a.index||0)-(b.index||0);});
      for(var i=0;i<pages.length;i++){
        var p=pages[i], ii=p.imageinfo&&p.imageinfo[0]; if(!ii||ii.mime!=='image/jpeg')continue;
        var t=(p.title||'').toLowerCase();
        if(must.length&&!must.some(function(m){return t.indexOf(m)>=0;}))continue;
        var md=ii.extmetadata||{}, artist=strip(md.Artist&&md.Artist.value)||'作者不明', lic=strip(md.LicenseShortName&&md.LicenseShortName.value)||'ライセンス不明';
        var img=document.createElement('img'); img.src=ii.thumburl||ii.url; img.alt=q; img.loading='lazy'; img.style.cssText='max-width:100%;height:auto;border-radius:6px';
        var cap=document.createElement('figcaption'); cap.style.cssText='font-size:0.8em;opacity:0.8';
        var a=document.createElement('a'); a.href=ii.descriptionurl; a.target='_blank'; a.rel='noopener'; a.textContent='Wikimedia Commons';
        cap.appendChild(document.createTextNode('写真：'+artist+'／'+lic+'（')); cap.appendChild(a); cap.appendChild(document.createTextNode('）'));
        fig.appendChild(img); fig.appendChild(cap); fig.style.display='block'; return;
      }
    }).catch(function(){});
  }
  for(var i=0;i<figs.length;i++)load(figs[i]);
})();
</script>
