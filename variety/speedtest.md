---
layout: default
title: WiFi・回線の速度測定
parent: 便利ウェブツール
nav_order: 3
date: 2026-12-21
---

# WiFi・回線の速度測定

ブラウザだけでダウンロード速度、アップロード速度、応答時間（ping）、ゆらぎ（jitter）を測るページです。ボタンを押すと、約15秒で測定が終わります。

> 測定のとき、Cloudflareの公開された速度測定用サーバー（`speed.cloudflare.com`）にデータを送受信します。あなたのIPアドレスはそのサーバーに伝わります。このサイトからは、測定結果を保存・送信しません。

## 測定する

<div id="st" style="border:1px solid #888;padding:12px;border-radius:6px;max-width:560px">
<div style="text-align:center;margin:8px 0"><button id="st-go" type="button" style="padding:10px 28px;font-size:1.2em;cursor:pointer;background:#fff;color:#222;border:1px solid #888;border-radius:8px">測定を開始</button></div>
<div id="st-status" style="text-align:center;margin:8px 0;min-height:1.5em">ボタンを押すと測定を始めます。</div>
<table style="width:100%;text-align:center"><tr><td>ダウンロード<br><span id="st-dl" style="font-size:1.8em;font-weight:bold">-</span><br>Mbps</td><td>アップロード<br><span id="st-ul" style="font-size:1.8em;font-weight:bold">-</span><br>Mbps</td></tr><tr><td>応答時間（ping）<br><span id="st-ping" style="font-size:1.4em">-</span> ms</td><td>ゆらぎ（jitter）<br><span id="st-jit" style="font-size:1.4em">-</span> ms</td></tr></table>
<details style="margin-top:10px"><summary>測定サーバーの設定</summary><label>測定サーバー<br><input id="st-base" type="text" value="https://speed.cloudflare.com" style="width:100%;padding:4px;background:#fff;color:#222"></label></details>
</div>

<script>
(function(){
  function $(id){return document.getElementById(id);}
  var running=false,abortAll=null;
  function base(){return $('st-base').value.replace(/\/+$/,'');}
  function set(id,v){$(id).textContent=v;}
  function now(){return performance.now();}
  function fmt(x){return x>=100?x.toFixed(0):x.toFixed(1);}
  function median(a){a=a.slice().sort(function(x,y){return x-y;});var n=a.length;return n?(n%2?a[(n-1)/2]:(a[n/2-1]+a[n/2])/2):0;}
  function status(t){set('st-status',t);}
  function ping(signal){
    var times=[],i=0;
    function one(){
      if(i>=10)return Promise.resolve();
      i++;
      var t=now();
      return fetch(base()+'/__down?bytes=0&r='+Math.random(),{cache:'no-store',signal:signal}).then(function(r){return r.arrayBuffer();}).then(function(){if(i>1)times.push(now()-t);return one();});
    }
    return one().then(function(){
      var m=median(times),dev=0;
      for(var k=1;k<times.length;k++){dev+=Math.abs(times[k]-times[k-1]);}
      return {ping:m,jitter:times.length>1?dev/(times.length-1):0};
    });
  }
  function download(signal,secs){
    var bytes=0,start=now(),ctl=new AbortController(),streams=4,done=0;
    signal.addEventListener('abort',function(){ctl.abort();});
    var timer=setTimeout(function(){ctl.abort();},secs*1000);
    var ui=setInterval(function(){var s=(now()-start)/1000;if(s>0)set('st-dl',fmt(bytes*8/s/1e6));},300);
    function stream(){
      return fetch(base()+'/__down?bytes=100000000&r='+Math.random(),{cache:'no-store',signal:ctl.signal}).then(function(r){
        var rd=r.body.getReader();
        function pump(){return rd.read().then(function(x){if(x.done)return;bytes+=x.value.length;return pump();});}
        return pump();
      }).catch(function(e){if(ctl.signal.aborted)return;throw e;});
    }
    var ps=[];for(var i=0;i<streams;i++)ps.push(stream());
    return Promise.all(ps).then(function(){},function(e){throw e;}).then(function(){
      clearTimeout(timer);clearInterval(ui);
      var s=(now()-start)/1000;
      if(signal.aborted)throw new Error('aborted');
      return bytes*8/s/1e6;
    },function(e){clearTimeout(timer);clearInterval(ui);throw e;});
  }
  function upload(signal,secs){
    var chunk=new Uint8Array(2000000),bytes=0,start=now(),stop=false,loops=3;
    var ui=setInterval(function(){var s=(now()-start)/1000;if(s>0)set('st-ul',fmt(bytes*8/s/1e6));},300);
    function loop(){
      if(stop||signal.aborted)return Promise.resolve();
      return fetch(base()+'/__up?r='+Math.random(),{method:'POST',body:chunk,cache:'no-store',signal:signal}).then(function(r){return r.arrayBuffer();}).then(function(){bytes+=chunk.length;return loop();});
    }
    var timer=setTimeout(function(){stop=true;},secs*1000);
    var ps=[];for(var i=0;i<loops;i++)ps.push(loop());
    return Promise.all(ps).then(function(){
      clearTimeout(timer);clearInterval(ui);
      var s=(now()-start)/1000;
      return bytes*8/s/1e6;
    },function(e){clearTimeout(timer);clearInterval(ui);throw e;});
  }
  function run(){
    if(running){if(abortAll)abortAll.abort();return;}
    running=true;$('st-go').textContent='中止';
    set('st-ping','-');set('st-jit','-');set('st-dl','-');set('st-ul','-');
    var ac=new AbortController();abortAll=ac;
    status('遅延を測定中…');
    ping(ac.signal).then(function(p){
      set('st-ping',fmt(p.ping));set('st-jit',fmt(p.jitter));
      status('ダウンロードを測定中…（約8秒）');
      return download(ac.signal,8);
    }).then(function(d){
      set('st-dl',fmt(d));
      status('アップロードを測定中…（約6秒）');
      return upload(ac.signal,6);
    }).then(function(u){
      set('st-ul',fmt(u));
      status('完了しました。');
    }).catch(function(e){
      status(ac.signal.aborted?'中止しました。':'測定に失敗しました。測定サーバーに接続できない可能性があります。（'+e.message+'）');
    }).then(function(){running=false;abortAll=null;$('st-go').textContent='測定を開始';});
  }
  $('st-go').addEventListener('click',run);
})();
</script>

## 結果の見方

| 項目 | 意味 | 目安 |
| --- | --- | --- |
| ダウンロード | 下りの速度（見る・読み込む） | 動画の視聴や通常の閲覧は、数Mbps〜数十Mbpsで足りるとされる |
| アップロード | 上りの速度（送る） | ビデオ会議や写真の送信で使う |
| ping | 往復の応答時間 | 小さいほどよい。オンラインゲームやビデオ会議では特に重要 |
| jitter | pingのばらつき | 大きいと、通話や対戦が不安定になる |

具体的な基準値（何Mbps以上なら快適か）は、用途やサービスごとに異なります。ここでは確認できていません。利用するサービスの推奨値を確認してください。

## 測定のコツ

- 他の端末やアプリの通信を止めてから測ります。
- 時間帯を変えて、数回測ります。夜は混みやすいとされます。
- WiFiの場合、ルーターに近い場所と遠い場所で比べると、WiFiの影響が分かります。
- 有線（LAN）でつないで測るとWiFiを除いた、回線そのものの速度に近づきます。
- ブラウザ拡張やVPNを切ってから測ります。VPNが有効だと、遅く出ることがあります。

## 結果が遅いときの確認

| 確認すること | 内容 |
| --- | --- |
| ルーターの位置 | 壁や家電から離す。高い場所に置く |
| WiFiの帯域 | 2.4GHz帯は届きやすいが混みやすい。5GHz帯は速いが壁に弱い（一般的な説明） |
| 接続台数 | 多いと遅くなる |
| ルーターの再起動 | 改善する場合がある |
| 回線・プロバイダー | 夜だけ遅いなら、混雑が原因の場合がある |
| 契約プラン | 「最大1Gbps」は理論値で、実測はそれより低くなるのが普通 |

## このツールの限界

- ブラウザで測るため、専用アプリより低めに出ることがあります。
- 測定サーバーまでの距離・混雑の影響を受けます。
- 測定値は、WiFiとインターネット回線の遅い方に近くなります。WiFiだけの速度ではありません。
- 実際のサービス（動画サイト、ゲームなど）の体感とは、一致しないことがあります。
- 測定サーバーに接続できない環境（会社のネットワーク制限など）では、測定に失敗します。
- 測定サーバーの欄で、別の測定サーバーを指定できます。同じ仕様のサーバー（`/__down`と`/__up`を持つもの）が必要です。
- このページは開発した環境では、実際のCloudflareのサーバーには接続できず、動作確認は手元の模擬サーバーで行いました。実サーバーでの結果は確認できていません。

## 関連ページ

- [冬の節約術（暖房・電気・ガス）](./winter-saving.html)
- [電気料金計算機](./calc_electricity_price.html)

[← 便利ウェブツールに戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
