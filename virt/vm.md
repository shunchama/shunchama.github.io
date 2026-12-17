---
layout: default
title: VMとは
parent: 仮想化・コンテナ入門
nav_order: 1
date: 2026-12-15
---

# VMとは（仮想マシン）

**VM(仮想マシン、Virtual Machine)**は、**1台の物理的なコンピュータの上に、ソフトウェアで作り出す、仮想のコンピュータ**です。

## 仕組み

- **ハイパーバイザー**と呼ばれるソフトウェアが、CPU・メモリ・ストレージなどの**物理的な資源を分割・割り当て**、その上で、**独立したOS(ゲストOS)**をまるごと動かします。
- 元になる側(物理マシン)を**ホスト**、その上で動くVM側を**ゲスト**と呼びます。

| 種類 | 特徴 | 例 |
| --- | --- | --- |
| **ホスト型** | 普段使っているOS(Windows・Macなど)の上に、アプリとしてインストールする | VirtualBox、VMware Workstation |
| **ハイパーバイザー型（ベアメタル型）** | OSを介さず、ハードウェアに直接インストールする。データセンターなどで使われる | VMware ESXi、Hyper-V、KVM、Xen |

## 何に使われるか

- **1台のサーバで、複数のOS・用途を同時に動かす**（サーバの集約）。
- **検証・学習**：壊れてもよい環境を作り、試してから本番に反映する。[Kaliで学ぶサイバーセキュリティ入門](../security/setup.html)でも、練習用の仮想マシンとして使っています。
- **クラウドサービス**（AWS・Google Cloud・Azureなど）の多くは、内部的にVMの技術で、利用者ごとに環境を分けています。
- **異なるOSを同じPCで使う**（Mac上でWindowsを動かす、など）。

## Dockerのコンテナとの違い

<figure style="margin:1em 0;text-align:center">
<svg viewBox="-5 0 720 306" style="width:100%;max-width:720px;height:auto" role="img" aria-label="仮想マシンとコンテナの構造の違い">
<text x="165" y="20" text-anchor="middle" font-size="15" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">仮想マシン（VM）</text><rect x="0" y="260" width="330" height="34" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="165" y="282" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ハードウェア（CPU・メモリ・ストレージ）</text><rect x="0" y="224" width="330" height="34" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="165" y="246" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ホストOS（ホスト型の場合）</text><rect x="0" y="188" width="330" height="34" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="165" y="210" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ハイパーバイザー（VirtualBox・KVMなど）</text><rect x="0" y="150" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.16"/><text x="52.3333" y="173" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ゲストOS</text><rect x="0" y="112" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="52.3333" y="135" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリ</text><rect x="0" y="74" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="52.3333" y="97" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリ</text><rect x="112.667" y="150" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.16"/><text x="165" y="173" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ゲストOS</text><rect x="112.667" y="112" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="165" y="135" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリ</text><rect x="112.667" y="74" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="165" y="97" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリ</text><rect x="225.333" y="150" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.16"/><text x="277.667" y="173" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ゲストOS</text><rect x="225.333" y="112" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="277.667" y="135" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリ</text><rect x="225.333" y="74" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="277.667" y="97" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリ</text><text x="545" y="20" text-anchor="middle" font-size="15" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">コンテナ（Docker）</text><rect x="380" y="260" width="330" height="34" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="545" y="282" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ハードウェア（CPU・メモリ・ストレージ）</text><rect x="380" y="224" width="330" height="34" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="545" y="246" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ホストOS（カーネル）</text><rect x="380" y="188" width="330" height="34" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="545" y="210" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">コンテナエンジン（Docker）</text><rect x="380" y="112" width="104.667" height="74" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.0"/><rect x="380" y="150" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="432.333" y="173" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリ</text><rect x="380" y="112" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="432.333" y="135" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリ</text><rect x="492.667" y="112" width="104.667" height="74" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.0"/><rect x="492.667" y="150" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="545" y="173" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリ</text><rect x="492.667" y="112" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="545" y="135" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリ</text><rect x="605.333" y="112" width="104.667" height="74" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.0"/><rect x="605.333" y="150" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="657.667" y="173" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリ</text><rect x="605.333" y="112" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="657.667" y="135" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリ</text><text x="165" y="60" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">OSごと複数動かす（重い・隔離が強い）</text><text x="545" y="60" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">カーネルは共有（軽い・隔離は弱め）</text>
</svg>
</figure>


[Docker](./docker.html)のコンテナと対比すると分かりやすくなります。

| | VM | コンテナ（Docker） |
| --- | --- | --- |
| 動かすもの | **OSごと丸ごと** | **OSのカーネルは共有**し、プロセスだけ隔離 |
| 起動時間 | 数十秒〜数分 | 数秒程度 |
| 隔離の強さ | **強い** | VMより弱い |
| 用途 | 異なるOSを動かす、強い隔離が必要な場合 | 同じOS系統で、軽く・多数動かしたい場合 |

## 注意点

- VMは、**物理資源を分け合う**ため、1台に詰め込みすぎると全体の性能が落ちます。
- ゲストOSも、通常のOSと同様に、**更新・パッチ適用が必要**です。放置すると脆弱性が残ります。

---

© 2026 shunchama. Built with GitHub Pages.
