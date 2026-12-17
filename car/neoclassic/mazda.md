---
layout: default
title: マツダのネオクラ車（仕様と中古価格）
parent: ネオクラ（国産旧車）
grand_parent: 車
nav_order: 4
date: 2026-12-05
---

# マツダのネオクラ車（仕様と中古価格）

> **仕様の数値は発売当時の公称値（最高出力は自主規制の上限に近い値が多い）です**。**中古価格は、調査で確認できた数字だけを載せ、出典・時点を書きます**（**確認できなかった車種は「確認できず」と書き、数字を作りません**）。**写真は、閲覧時にWikimedia Commonsから、自由なライセンスの画像を自動で取得**します（**撮影者・ライセンスを写真の下に表示。自動検索のため、別のグレードの写真が出ることがあり、取得できないと表示されません**）。

### RX-7（FD3S、アンフィニ RX-7）

<figure class="nc-photo" data-q="Mazda RX-7 FD3S" data-must="rx-7,rx7,fd3s,efini,anfini" style="display:none;margin:6px 0;max-width:480px"></figure>

| 項目 | 内容 |
| --- | --- |
| **生産期間（目安）** | 1991〜2002年 |
| **エンジン** | 13B-REW 654cc×2 ロータリー シーケンシャルツインターボ |
| **最高出力** | 255ps（初期）→280ps（後期、自主規制値） |
| **駆動** | FR |
| **特徴** | 小型・軽量のロータリー |

- **ロータリー専用の低く軽いボディ**。**フロントミッドシップに近い、搭載位置**。
- **ロータリーのメンテナンス（アペックスシールなど）が必要とされる**。

**中古価格**：**2026年の比較記事で、FD3Sの中央値は約556万円**。**ほかの調査では、確認できず**。

### RX-7（FC3S、サバンナ RX-7）

<figure class="nc-photo" data-q="Mazda RX-7 FC3S" data-must="rx-7,rx7,fc3s,savanna" style="display:none;margin:6px 0;max-width:480px"></figure>

| 項目 | 内容 |
| --- | --- |
| **生産期間（目安）** | 1985〜1991年 |
| **エンジン** | 13B-T 654cc×2 ロータリーターボ |
| **最高出力** | 185ps→後期205ps |
| **駆動** | FR |

- **FDの前の世代**。**オープンのカブリオレもあった**。

**中古価格**：**今回の調査では、信頼できる相場の数字を確認できず**。

### ユーノス ロードスター（NA6CE／NA8C）

<figure class="nc-photo" data-q="Mazda MX-5 Miata NA" data-must="miata,mx-5,mx5,roadster,eunos,na" style="display:none;margin:6px 0;max-width:480px"></figure>

| 項目 | 内容 |
| --- | --- |
| **生産期間（目安）** | 1989〜1997年 |
| **エンジン** | B6-ZE 1.6L 直4（後期：BP-ZE 1.8L） |
| **最高出力** | 120ps（1.6L） |
| **駆動** | FR |
| **車重** | 約940kg |

- **「人馬一体」を掲げた、小型・軽量のオープン2シーター**。**ギネス世界記録で、「世界で最も多く生産された2人乗りスポーツカー」として認定**。
- **世界中でロードスターのブームを起こした**。

**中古価格**：**今回の調査では、信頼できる相場の数字を確認できず**。

### AZ-1（PG6SA）

<figure class="nc-photo" data-q="Autozam AZ-1 PG6SA" data-must="az-1,az1,autozam" style="display:none;margin:6px 0;max-width:480px"></figure>

| 項目 | 内容 |
| --- | --- |
| **生産期間（目安）** | 1992〜1994年 |
| **エンジン** | F6A 660cc 3気筒 ターボ（スズキ製） |
| **最高出力** | 64ps（自主規制値） |
| **駆動** | MR（ミッドシップ） |
| **特徴** | ガルウイングドア |

- **軽自動車で、ガルウイングドアのミッドシップ**。**生産台数は約4,400台と少ない**。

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
