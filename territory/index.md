---
layout: default
title: 領海・領空
nav_order: 5
has_children: true
date: 2026-11-29
parent: 軍事・安全保障
---

# 領海・領空

日本周辺の領海侵入・領空侵犯などの情報の見方と、関連する用語をまとめます。

{% assign news = site.data.territory_news %}
{% assign recent = news.items | slice: 0, 15 %}

## 最新の侵犯情報（自動収集）

領海侵入・領空侵犯・スクランブルなどの見出しを各媒体のRSSから自動で集めています（1日4回更新）。{% if news.updated %}最終更新: {{ news.updated | date: "%Y-%m-%d %H:%M" }} JST{% endif %}

<ul class="tn-top-list">
{%- for item in recent %}
  <li><span class="tn-top-tag">{{ item.category }}</span><a href="{{ item.url }}" target="_blank" rel="noopener">{{ item.title }}</a> <span class="tn-top-sub">{{ item.source }}・{{ item.published | date: "%m/%d" }}</span></li>
{%- endfor %}
</ul>

[すべて見る（検索・カレンダー付き）→](./news.html)

<style>
  .tn-top-list { list-style: none; margin: 8px 0 12px; padding: 0; }
  .tn-top-list li { margin: 0 0 8px; line-height: 1.5; }
  .tn-top-tag { font-size: 0.7em; color: #555; border: 1px solid #999; padding: 1px 6px; border-radius: 3px; margin-right: 6px; white-space: nowrap; display: inline-block; }
  .tn-top-sub { color: #777; font-size: 0.8em; white-space: nowrap; }
</style>

## 目次

- [領海・領空ニュース（自動収集）](./news.html)
- [情報源（どこで見られるか）](./sources.html)
- [用語の整理](./terms.html)
- [尖閣諸島（日本の立場）](./senkaku.html)
- [竹島（日本の立場）](./takeshima.html)

---

© 2026 shunchama. Built with GitHub Pages.
