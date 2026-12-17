---
layout: default
title: スバルのネオクラ車（仕様と中古価格）
parent: ネオクラ（国産旧車）
grand_parent: 車
nav_order: 6
date: 2026-12-05
---

# スバルのネオクラ車（仕様と中古価格）

> **仕様の数値は発売当時の公称値（最高出力は自主規制の上限に近い値が多い）です**。**中古価格は、調査で確認できた数字だけを載せ、出典・時点を書きます**（**確認できなかった車種は「確認できず」と書き、数字を作りません**）。**写真は、閲覧時にWikimedia Commonsから、自由なライセンスの画像を自動で取得**します（**撮影者・ライセンスを写真の下に表示。自動検索のため、別のグレードの写真が出ることがあり、取得できないと表示されません**）。

### インプレッサ WRX STI（GC8）

<figure class="nc-photo" data-q="Subaru Impreza WRX STI GC8" data-must="impreza,wrx,sti,gc8,22b" style="display:none;margin:6px 0;max-width:480px"></figure>

| 項目 | 内容 |
| --- | --- |
| **生産期間（目安）** | 1992〜2000年（STI：1994〜） |
| **エンジン** | EJ20 2.0L 水平対向4気筒 ターボ |
| **最高出力** | 最高280ps（自主規制値） |
| **駆動** | フルタイム4WD |
| **特記** | 22B STI（1998年、400台限定、EJ22改2.2L） |

- **WRCで3連覇（1995〜1997年のマニュファクチャラーズ）**し、ブランドを築いた。
- **22B STI**は、**2ドアのワイドボディ**で、**400台の限定**。

**中古価格**：**グーネットの掲載で、GC8の平均が202.1万円（全グレードの平均。STIに限った値ではない）**。**専門サイトが5年で約2.5倍と述べる（算出根拠は不明で信頼度は低い）**。

### レガシィ ツーリングワゴン GT-B（BG5／BH5）

<figure class="nc-photo" data-q="Subaru Legacy Touring Wagon GT-B" data-must="legacy,bg5,bh5,gt-b" style="display:none;margin:6px 0;max-width:480px"></figure>

| 項目 | 内容 |
| --- | --- |
| **生産期間（目安）** | 1996〜2003年 |
| **エンジン** | EJ20 2.0L 水平対向4気筒 ツインターボ |
| **最高出力** | 280ps（自主規制値） |
| **駆動** | フルタイム4WD |

- **ワゴンブームのきっかけになった、ターボのステーションワゴン**。**荷室と速さを両立**した。

**中古価格**：**今回の調査では、信頼できる相場の数字を確認できず**。

### アルシオーネ SVX

<figure class="nc-photo" data-q="Subaru Alcyone SVX" data-must="svx,alcyone" style="display:none;margin:6px 0;max-width:480px"></figure>

| 項目 | 内容 |
| --- | --- |
| **生産期間（目安）** | 1991〜1996年 |
| **エンジン** | EG33 3.3L 水平対向6気筒 NA |
| **最高出力** | 240ps |
| **駆動** | フルタイム4WD |
| **デザイン** | ジウジアーロ（イタルデザイン） |

- **ジウジアーロのデザインで、窓が2重になったウインドウが特徴**。**スバルの最上級グランドツーリング**。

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
