---
layout: default
title: Home
nav_order: 1
---

{%- comment -%}
  ホーム画面。見た目は _includes/home_style.html にまとめています。
  カテゴリを増やすときは「メニュー」の表に1行足し、
  cat_keys / cat_labels にも同じキーを追加してください。
{%- endcomment -%}
{%- include home_style.html -%}
{%- assign cat_keys = "investment,geo,prog,statistics,cn,taiwan,japan,russia,coldwar,ukraine,jerusalem,palestine,politics,japanese,english,se-glossary,car,japan-economy,empire,japan-tech,japan-lead,defense,territory,variety,terms,pc,security,virt,electronics,law,econ" | split: "," -%}
{%- assign cat_labels = "投資,地理,プログラミング,統計,中国,台湾,大日本帝国,ロシア,冷戦,ウクライナ,エルサレム,パレスチナ,政党メディア,日本語,英語,SE用語集,車,日本経済,帝国,日本の技術,日本のリード分野,軍事,領海領空,ツール,用語,PC・ハードウェア,セキュリティ,仮想化・コンテナ,電子工作,法律,経済学" | split: "," -%}
{%- assign dated_pages = site.pages | where_exp: "item", "item.date" -%}
{%- assign sorted_pages = dated_pages | sort: "date" | reverse -%}

<div class="hp">

<h1>{{ site.title }} <svg viewBox="0 0 300 200" width="42" height="28" style="vertical-align:middle;margin-left:6px;border:1px solid #ccc" role="img" aria-label="日章旗"><rect width="300" height="200" fill="#fff"/><circle cx="150" cy="100" r="60" fill="#bc002d"/></svg> <svg viewBox="0 0 300 200" width="42" height="28" style="vertical-align:middle;margin-left:4px;border:1px solid #ccc" role="img" aria-label="旭日旗"><rect width="300" height="200" fill="#fff"/><clipPath id="rsclip"><rect width="300" height="200"/></clipPath><g clip-path="url(#rsclip)"><polygon points="110,100 407.8,63.6 407.8,136.4" fill="#bc002d"/><polygon points="110,100 399.1,180.3 371.2,247.6" fill="#bc002d"/><polygon points="110,100 346.3,284.8 294.8,336.3" fill="#bc002d"/><polygon points="110,100 257.6,361.2 190.3,389.1" fill="#bc002d"/><polygon points="110,100 146.4,397.8 73.6,397.8" fill="#bc002d"/><polygon points="110,100 29.7,389.1 -37.6,361.2" fill="#bc002d"/><polygon points="110,100 -74.8,336.3 -126.3,284.8" fill="#bc002d"/><polygon points="110,100 -151.2,247.6 -179.1,180.3" fill="#bc002d"/><polygon points="110,100 -187.8,136.4 -187.8,63.6" fill="#bc002d"/><polygon points="110,100 -179.1,19.7 -151.2,-47.6" fill="#bc002d"/><polygon points="110,100 -126.3,-84.8 -74.8,-136.3" fill="#bc002d"/><polygon points="110,100 -37.6,-161.2 29.7,-189.1" fill="#bc002d"/><polygon points="110,100 73.6,-197.8 146.4,-197.8" fill="#bc002d"/><polygon points="110,100 190.3,-189.1 257.6,-161.2" fill="#bc002d"/><polygon points="110,100 294.8,-136.3 346.3,-84.8" fill="#bc002d"/><polygon points="110,100 371.2,-47.6 399.1,19.7" fill="#bc002d"/><circle cx="110" cy="100" r="36" fill="#bc002d"/></g></svg></h1>

<div class="hp-box">
  <p>{{ site.description }}。</p>
  <p class="hp-small">開設日：2026/02/08　／　記事数：{{ dated_pages.size }}</p>
</div>

<h2 class="hp-bar">更新履歴</h2>
<ul class="hp-log">
  {%- for p in sorted_pages limit:5 %}
  {%- assign key = p.path | split: "/" | first -%}
  {%- assign label = key -%}
  {%- for k in cat_keys -%}
    {%- if k == key -%}{%- assign label = cat_labels[forloop.index0] -%}{%- endif -%}
  {%- endfor %}
  <li><span class="hp-date">{{ p.date | date: "%Y/%m/%d" }}</span><span class="hp-cat">[{{ label }}]</span><a href="{{ p.url | relative_url }}">{{ p.title | default: p.name }}</a></li>
  {%- endfor %}
</ul>
<p class="hp-more"><a href="{{ '/updates.html' | relative_url }}">&gt;&gt; 更新履歴をすべて見る</a></p>

<h2 class="hp-bar">メニュー</h2>
<table class="hp-table">
  <tr><td colspan="2" class="hp-group">■ 経済・投資</td></tr>
  <tr><th><a href="{{ '/investment/' | relative_url }}">投資情報</a></th><td class="hp-sub"><a href="{{ '/investment/report/' | relative_url }}">市場の振り返り</a>、ダッシュボード、レンディング、<a href="{{ '/investment/g7/' | relative_url }}">G7の財政状況</a>、国債の保有者、S&amp;Pの格付け、<a href="{{ '/investment/glossary/' | relative_url }}">投資用語集</a>、<a href="{{ '/investment/financial-statements/' | relative_url }}">決算書の読み方</a>、<a href="{{ '/investment/psychology.html' | relative_url }}">投資心理学</a>、<a href="{{ '/investment/risk-reward.html' | relative_url }}">リスクリワード計算機</a>、<a href="{{ '/investment/fx-calc.html' | relative_url }}">FX</a>・<a href="{{ '/investment/cfd-calc.html' | relative_url }}">CFD</a>損益計算機、<a href="{{ '/investment/memory/' | relative_url }}">メモリ価格の推移</a>、<a href="https://shunchama.github.io/market_viewer/index.html" target="_blank" rel="noopener">マーケットビューア</a>、<a href="https://shunchama.github.io/trading_bot-report/index.html" target="_blank" rel="noopener">トレーディングボットのレポート</a></td></tr>
  <tr><th><a href="{{ '/statistics/' | relative_url }}">統計</a></th><td class="hp-sub">統計学入門講座</td></tr>
  <tr><th><a href="{{ '/japan-economy/' | relative_url }}">日本経済：GDPと失われた30年</a></th><td class="hp-sub">GDP推移（ドル建て・円建て・<a href="{{ '/japan-economy/at-100yen.html' | relative_url }}">1ドル100円換算</a>）、経済成長率、失われた30年の原因</td></tr>
  <tr><th><a href="{{ '/econ/' | relative_url }}">経済学入門</a></th><td class="hp-sub">ミクロ経済学（需要と供給・市場の失敗・ゲーム理論）、マクロ経済学（GDP・短期モデル・経済成長・日本経済）。図・計算例・練習問題つき</td></tr>
  <tr><td colspan="2" class="hp-group">■ 地理</td></tr>
  <tr><th><a href="{{ '/geo/' | relative_url }}">地理</a></th><td class="hp-sub">国旗・地図クイズ、GeoGuessr攻略、<a href="{{ '/geo/gdp/' | relative_url }}">主要国のGDP推移</a></td></tr>
  <tr><td colspan="2" class="hp-group">■ 国際情勢・歴史</td></tr>
  <tr><th><a href="{{ '/cn/' | relative_url }}">中国</a></th><td class="hp-sub"><a href="{{ '/cn/news.html' | relative_url }}">ニュース</a>、基礎知識、近現代史、天安門事件、記者交換協定、用語集</td></tr>
  <tr><th><a href="{{ '/taiwan/' | relative_url }}">台湾</a></th><td class="hp-sub">台湾の歴史（日本統治時代・民主化など）</td></tr>
  <tr><th><a href="{{ '/russia/' | relative_url }}">ロシア・ソ連</a></th><td class="hp-sub"><a href="{{ '/russia/soviet/' | relative_url }}">ソ連の歴史</a>、<a href="{{ '/russia/tech/' | relative_url }}">ロシアの技術</a>、<a href="{{ '/russia/eastern-front/' | relative_url }}">独ソ戦</a>、用語集</td></tr>
  <tr><th><a href="{{ '/ukraine/' | relative_url }}">ウクライナの腐敗問題</a></th><td class="hp-sub">腐敗の実態、改革、戦時下の問題、報道の論点</td></tr>
  <tr><th><a href="{{ '/jerusalem/' | relative_url }}">エルサレムの歴史</a></th><td class="hp-sub">古代から十字軍、委任統治、現代の地位問題まで</td></tr>
  <tr><th><a href="{{ '/palestine/' | relative_url }}">パレスチナ問題</a></th><td class="hp-sub">歴史、1948年の戦争、和平の試み、ガザ、2023年以降、論点</td></tr>
  <tr><th><a href="{{ '/empire/' | relative_url }}">帝国</a></th><td class="hp-sub">帝国とは、古代から近代の主な帝国、しくみと衰退、20世紀の崩壊</td></tr>
  <tr><th><a href="{{ '/japan/' | relative_url }}">大日本帝国</a></th><td class="hp-sub">明治維新から敗戦まで<a href="{{ '/japan/wwii/' | relative_url }}">太平洋戦争の用語・戦略・戦力</a>、<a href="{{ '/japan/flag.html' | relative_url }}">旭日旗</a>、評価をめぐる議論</td></tr>
  <tr><th><a href="{{ '/politics/' | relative_url }}">日本の政党・労組・メディア</a></th><td class="hp-sub">政党の立ち位置、労組・団体との関係、新聞・放送の論調と系列、関係の整理</td></tr>
  <tr><td colspan="2" class="hp-group">■ 安全保障</td></tr>
  <tr><th><a href="{{ '/defense/' | relative_url }}">軍事・安全保障</a></th><td class="hp-sub"><a href="{{ '/defense/japan/' | relative_url }}">日本の防衛装備</a>、<a href="{{ '/defense/china/' | relative_url }}">中国の防衛装備</a>、<a href="{{ '/defense/compare/' | relative_url }}">日中の比較</a>、<a href="{{ '/defense/tech/' | relative_url }}">日本の防衛技術</a>、<a href="{{ '/territory/' | relative_url }}">領海・領空</a>（<a href="{{ '/territory/senkaku.html' | relative_url }}">尖閣諸島</a>、<a href="{{ '/territory/takeshima.html' | relative_url }}">竹島</a>）、<a href="{{ '/coldwar/' | relative_url }}">冷戦</a>（<a href="{{ '/coldwar/japan-nuclear.html' | relative_url }}">日本はなぜ核を持たないのか</a>）</td></tr>
  <tr><td colspan="2" class="hp-group">■ 法律</td></tr>
  <tr><th><a href="{{ '/law/' | relative_url }}">知っておくと得をする法律・制度</a></th><td class="hp-sub"><a href="{{ '/law/police.html' | relative_url }}">警察との接し方（職務質問）</a>、<a href="{{ '/law/recording.html' | relative_url }}">録音・録画</a>、<a href="{{ '/law/work.html' | relative_url }}">働く人の法律</a>、<a href="{{ '/law/consumer.html' | relative_url }}">契約・消費者</a>、<a href="{{ '/law/life.html' | relative_url }}">暮らし・お金・住まい</a>、<a href="{{ '/law/consult.html' | relative_url }}">相談窓口</a></td></tr>
  <tr><td colspan="2" class="hp-group">■ 言語</td></tr>
  <tr><th><a href="{{ '/japanese/' | relative_url }}">間違えやすい日本語</a></th><td class="hp-sub">意味の誤用、慣用句の混同、読み間違い、敬語</td></tr>
  <tr><th><a href="{{ '/english/' | relative_url }}">英語の慣用句集</a></th><td class="hp-sub">気持ち・仕事・お金・ことわざ・会話表現など、場面別。<a href="{{ '/english/emotions-positive.html' | relative_url }}">感情表現</a>、<a href="{{ '/english/gaming-basic.html' | relative_url }}">ゲーム英語（TPS・シューター）</a>も</td></tr>
  <tr><td colspan="2" class="hp-group">■ 日本の技術</td></tr>
  <tr><th><a href="{{ '/japan-tech/' | relative_url }}">日本の技術革新の歴史</a></th><td class="hp-sub">古代〜現在の技術史、ノーベル賞、<a href="{{ '/japan-lead/' | relative_url }}">日本が世界をリードする分野・企業</a></td></tr>
  <tr><td colspan="2" class="hp-group">■ IT・ハードウェア</td></tr>
  <tr><th><a href="{{ '/pc/' | relative_url }}">PC・ハードウェア</a></th><td class="hp-sub"><a href="{{ '/pc/storage/' | relative_url }}">PCのストレージ（HDD・SSD）</a>：<a href="{{ '/pc/storage/hdd.html' | relative_url }}">HDDの仕組み</a>、<a href="{{ '/pc/storage/ssd.html' | relative_url }}">SSDの仕組み</a>、<a href="{{ '/pc/storage/lifespan.html' | relative_url }}">寿命と確認・バックアップ</a>、<a href="{{ '/pc/gpu/' | relative_url }}">GPU</a>（<a href="{{ '/pc/gpu/gpu.html' | relative_url }}">GPUとは</a>、<a href="{{ '/pc/gpu/vram.html' | relative_url }}">VRAMとは</a>、<a href="{{ '/pc/gpu/choose.html' | relative_url }}">選び方</a>）</td></tr>
  <tr><th><a href="{{ '/security/' | relative_url }}">KaliとParrotで学ぶサイバーセキュリティ入門</a></th><td class="hp-sub"><a href="{{ '/security/setup.html' | relative_url }}">KaliまたはParrotの用意</a>、<a href="{{ '/security/lab.html' | relative_url }}">練習環境</a>、<a href="{{ '/security/recon.html' | relative_url }}">nmap</a>、<a href="{{ '/security/web.html' | relative_url }}">Web脆弱性</a>、<a href="{{ '/security/network.html' | relative_url }}">Wireshark</a>、<a href="{{ '/security/legal.html' | relative_url }}">法律とルール</a>、<a href="{{ '/security/commands.html' | relative_url }}">コマンド一覧</a></td></tr>
  <tr><th><a href="{{ '/virt/' | relative_url }}">仮想化・コンテナ入門</a></th><td class="hp-sub"><a href="{{ '/virt/vm.html' | relative_url }}">VMとは</a>、<a href="{{ '/virt/docker.html' | relative_url }}">Dockerとは</a>、<a href="{{ '/virt/venv.html' | relative_url }}">venvとは</a></td></tr>
  <tr><th><a href="{{ '/electronics/' | relative_url }}">電子工作</a></th><td class="hp-sub"><a href="{{ '/electronics/basics.html' | relative_url }}">電気の基本</a>、<a href="{{ '/electronics/parts.html' | relative_url }}">主な部品</a>、<a href="{{ '/electronics/tools-safety.html' | relative_url }}">道具・安全・ルール</a>、<a href="{{ '/electronics/microcontroller.html' | relative_url }}">マイコンの選び方</a>、<a href="{{ '/electronics/esp32-drone.html' | relative_url }}">ESP32でドローン</a>、<a href="{{ '/electronics/calc.html' | relative_url }}">計算機</a>、<a href="{{ '/electronics/logic.html' | relative_url }}">論理回路</a></td></tr>
  <tr><th><a href="{{ '/prog/' | relative_url }}">プログラミング</a></th><td class="hp-sub"><a href="{{ '/prog/c/' | relative_url }}">C言語</a>（基礎・中上級・<a href="{{ '/prog/c/net/' | relative_url }}">ネットワーク</a>）、<a href="{{ '/prog/java/' | relative_url }}">Java</a>（基礎・中上級・ライブラリ紹介）、<a href="{{ '/prog/js/' | relative_url }}">JavaScript</a>（基礎・非同期・DOM）、<a href="{{ '/prog/algo/' | relative_url }}">アルゴリズム</a>（コード例は実行確認済み）</td></tr>
  <tr><th><a href="{{ '/se-glossary/' | relative_url }}">SE用語集</a></th><td class="hp-sub">ネットワーク、Web、OS、DB、セキュリティ、クラウド、設計、プロセス、AI、<a href="{{ '/se-glossary/search.html' | relative_url }}">検索</a></td></tr>
  <tr><td colspan="2" class="hp-group">■ 車・ツール</td></tr>
  <tr><th><a href="{{ '/car/' | relative_url }}">車</a></th><td class="hp-sub"><a href="{{ '/car/glossary.html' | relative_url }}">車の用語集</a>（アンダー・オーバー、デフ・LSD、ターボ、足回り、サーキット用語）、<a href="{{ '/car/search.html' | relative_url }}">検索</a>、<a href="{{ '/car/neoclassic/' | relative_url }}">ネオクラ（国産旧車）の仕様と中古価格</a></td></tr>
  <tr><th><a href="{{ '/variety/' | relative_url }}">便利ウェブツール</a></th><td class="hp-sub">電気料金計算機</td></tr>
  <tr><td colspan="2" class="hp-group">■ 用語</td></tr>
  <tr><th><a href="{{ '/terms/' | relative_url }}">調べた用語</a></th><td class="hp-sub">共和国・連邦、還暦・米寿、定格消費電力など</td></tr>
</table>

<h2 class="hp-bar">ニュース（自動更新）</h2>
<p><b>■ 領海・領空</b></p>
<ul class="hp-news">
  {%- for item in site.data.territory_news.items limit:5 %}
  <li><a href="{{ item.url }}" target="_blank" rel="noopener">{{ item.title }}</a> <span class="hp-small">（{{ item.source }} {{ item.published | date: "%m/%d %H:%M" }}）</span></li>
  {%- endfor %}
</ul>
<p class="hp-more"><a href="{{ '/territory/news.html' | relative_url }}">&gt;&gt; もっと見る</a></p>
<p><b>■ マーケット</b></p>
<ul class="hp-news">
  {%- for item in site.data.market_wire.items limit:5 %}
  <li><a href="{{ item.url }}" target="_blank" rel="noopener">{{ item.title }}</a> <span class="hp-small">（{{ item.source }} {{ item.published | date: "%m/%d %H:%M" }}）</span></li>
  {%- endfor %}
</ul>
<p class="hp-more"><a href="{{ '/investment/dashboard/market_wire.html' | relative_url }}">&gt;&gt; もっと見る</a></p>
<p><b>■ 中国</b></p>
<ul class="hp-news">
  {%- for item in site.data.cn_news.items limit:5 %}
  <li><a href="{{ item.url }}" target="_blank" rel="noopener">{{ item.title }}</a> <span class="hp-small">（{{ item.source }} {{ item.published | date: "%m/%d %H:%M" }}）</span></li>
  {%- endfor %}
</ul>
<p class="hp-more"><a href="{{ '/cn/news.html' | relative_url }}">&gt;&gt; もっと見る</a></p>

<div class="hp-foot">
  <p>Copyright &copy; 2026 shunchama. All rights reserved.<br>Built with GitHub Pages.</p>
</div>

</div>
