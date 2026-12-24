---
layout: default
title: 更新履歴
nav_exclude: true
---

# 更新履歴

記事の公開・更新日の新しい順です。

{%- assign cat_keys = "investment,geo,prog,statistics,cn,taiwan,japan,russia,coldwar,ukraine,jerusalem,palestine,politics,japanese,english,se-glossary,car,japan-economy,empire,japan-tech,japan-lead,defense,territory,variety,terms,pc,security,virt,electronics,law,econ" | split: "," -%}
{%- assign cat_labels = "投資,地理,プログラミング,統計,中国,台湾,大日本帝国,ロシア,冷戦,ウクライナ,エルサレム,パレスチナ,政党メディア,日本語,英語,SE用語集,車,日本経済,帝国,日本の技術,日本のリード分野,軍事,領海領空,ツール,用語,PC・ハードウェア,セキュリティ,仮想化・コンテナ,電子工作,法律,経済学" | split: "," -%}
{%- assign dated_pages = site.pages | where_exp: "item", "item.date" -%}
{%- assign sorted_pages = dated_pages | sort: "date" | reverse -%}
<p>記事数：{{ dated_pages.size }}</p>
<ul>
  {%- for p in sorted_pages %}
  {%- assign key = p.path | split: "/" | first -%}
  {%- assign label = key -%}
  {%- for k in cat_keys -%}
    {%- if k == key -%}{%- assign label = cat_labels[forloop.index0] -%}{%- endif -%}
  {%- endfor %}
  <li>{{ p.date | date: "%Y/%m/%d" }} [{{ label }}] <a href="{{ p.url | relative_url }}">{{ p.title | default: p.name }}</a></li>
  {%- endfor %}
  <li>2026/02/08 サイトを開設しました。</li>
</ul>
