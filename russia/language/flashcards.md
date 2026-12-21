---
layout: default
title: キリル文字の暗記カード（読み方クイズ）
parent: ロシア語の読み方
grand_parent: ロシア・ソ連
nav_order: 11
date: 2026-12-21
---

# キリル文字の暗記カード（読み方クイズ）

**キリル文字33文字の読み方を当てるクイズ**です。**4択クイズと、めくるカード**の2種類があります。**間違えた文字は「苦手」にたまり、そこだけをくり返し、練習**できます。

> **カタカナは、日本語の音で近づけた目安**です（[キリル文字の一覧](./alphabet.html)）。**ロシア語には、日本語にない音（ы、巻き舌のр、軟子音など）があり、完全には、表せません**。**ъ・ьは、音がないため、4択からは、除いています（カードでは、出ます）**。

<div id="cd" style="border:1px solid #888;padding:12px;border-radius:6px;max-width:560px">
<div style="margin:6px 0"><label>モード<br><select id="cd-mode" style="width:100%;padding:6px;background:#fff;color:#222"><option value="l2s">文字 → 音（4択）</option><option value="s2l">音 → 文字（4択）</option><option value="card">めくるカード</option></select></label></div>
<div style="margin:6px 0"><label>範囲<br><select id="cd-range" style="width:100%;padding:6px;background:#fff;color:#222"><option value="all">全33文字</option><option value="vowel">母音字（А Е Ё И О У Ы Э Ю Я）</option><option value="tricky">英語と似て、音が違う（В Н Р С У Х）</option><option value="unique">ロシア語独特の形（Б Ж Ц Ч Ш Щ Ы Ю Я）</option><option value="weak">苦手だけ</option></select></label></div>
<div id="cd-score" style="margin:8px 0;font-weight:bold"></div>
<div id="cd-q" style="text-align:center;margin:12px 0;min-height:4em"></div>
<div id="cd-c"></div>
<div id="cd-f" style="margin-top:8px"></div>
<div id="cd-weak" style="margin-top:8px"></div>
<div style="margin-top:10px"><button id="cd-reset" type="button" style="padding:4px 12px;background:#fff;color:#222;border:1px solid #888;border-radius:6px">最初からやり直す</button></div>
</div>

<script>
(function(){
  function $(id){return document.getElementById(id);}
  var L=[
['А','а','アー','ア','日本語の「ア」'],['Б','б','ベー','ブ','英語の b'],['В','в','ヴェー','ヴ','英語の v（B ではない）'],['Г','г','ゲー','グ','英語の g'],['Д','д','デー','ドゥ','英語の d'],['Е','е','イェー','イェ','語頭や母音のあとで y の音がつく'],['Ё','ё','ヨー','ヨ','常に強勢'],['Ж','ж','ジェー','ジュ','measure の s に近い濁った音'],['З','з','ゼー','ズ','英語の z'],['И','и','イー','イ','日本語の「イ」'],['Й','й','イ・クラートカヤ','イ（短い）','母音のあとにつく短い「イ」'],['К','к','カー','ク','英語の k'],['Л','л','エル','ル','舌先を上の歯の裏につける'],['М','м','エム','ム','英語の m'],['Н','н','エヌ','ヌ','英語の n（H ではない）'],['О','о','オー','オ','強勢がないと「ア」に近い'],['П','п','ペー','プ','英語の p'],['Р','р','エル','ル（巻き舌）','舌先を震わせる（P ではない）'],['С','с','エス','ス','英語の s（C ではない）'],['Т','т','テー','トゥ','英語の t'],['У','у','ウー','ウ','唇を丸める（Y ではない）'],['Ф','ф','エフ','フ','英語の f'],['Х','х','ハー','ハ（喉の摩擦音）','息を強く出す（X ではない）'],['Ц','ц','ツェー','ツ','日本語の「ツ」'],['Ч','ч','チェー','チ','日本語の「チ」'],['Ш','ш','シャー','シュ','舌を巻いたような「シュ」'],['Щ','щ','シシャー','シ（長めの軟らかい）','「シ」を長めに軟らかく'],['Ъ','ъ','硬音符','（音なし）','前後の音を切って発音'],['Ы','ы','ウィー','ウとイの中間','口を横に引いて「ウ」'],['Ь','ь','軟音符','（音なし）','直前の子音を軟らかくする'],['Э','э','エー','エ','日本語の「エ」'],['Ю','ю','ユー','ユ','日本語の「ユ」'],['Я','я','ヤー','ヤ','日本語の「ヤ」']];
  var RANGES={all:null,vowel:'АЕЁИОУЫЭЮЯ',tricky:'ВНРСУХ',unique:'БЖЦЧШЩЫЮЯ'};
  var weak={},pool=[],cur=null,asked=0,right=0,locked=false;
  function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
  function buildPool(){
    var r=$('cd-range').value,mode=$('cd-mode').value,p=[];
    for(var i=0;i<L.length;i++){
      var x=L[i];
      if(mode!=='card'&&x[3]==='（音なし）')continue;
      if(r==='weak'){if(weak[x[0]])p.push(x);}
      else if(RANGES[r]===null||RANGES[r].indexOf(x[0])>=0)p.push(x);
    }
    return p;
  }
  function reset(){asked=0;right=0;weak={};$('cd-weak').textContent='';next();}
  function score(){$('cd-score').textContent='正解 '+right+' / 出題 '+asked;var w=Object.keys(weak);$('cd-weak').textContent=w.length?'苦手：'+w.join(' '):'';}
  function btn(label,fn){var b=document.createElement('button');b.type='button';b.textContent=label;b.style.cssText='display:block;width:100%;margin:6px 0;padding:10px;font-size:1.1em;cursor:pointer;background:#fff;color:#222;border:1px solid #888;border-radius:6px';b.addEventListener('click',fn);return b;}
  function next(){
    locked=false;pool=buildPool();var q=$('cd-q'),c=$('cd-c'),f=$('cd-f');q.innerHTML='';c.innerHTML='';f.innerHTML='';score();
    var mode=$('cd-mode').value;
    if(pool.length===0){q.textContent='この範囲に、出題できる文字がありません。';return;}
    var x=pool[Math.floor(Math.random()*pool.length)];
    if(cur&&pool.length>1){while(x===cur){x=pool[Math.floor(Math.random()*pool.length)];}}
    cur=x;
    if(mode==='card'){
      q.innerHTML='<span style="font-size:4em">'+x[0]+' '+x[1]+'</span>';
      c.appendChild(btn('めくる（答えを見る）',function(){f.innerHTML='<b>'+x[3]+'</b>（'+x[2]+'）<br>'+x[4];c.innerHTML='';c.appendChild(btn('覚えた',function(){asked++;right++;delete weak[x[0]];next();}));c.appendChild(btn('もう一度',function(){asked++;weak[x[0]]=1;next();}));}));
      return;
    }
    var others=shuffle(L.filter(function(y){return y!==x&&y[3]!==x[3]&&y[3]!=='（音なし）';})).slice(0,3);
    var opts=shuffle([x].concat(others));
    if(mode==='l2s'){
      q.innerHTML='<span style="font-size:4.5em">'+x[0]+' '+x[1]+'</span><br>この文字の音は？';
      opts.forEach(function(o){c.appendChild(btn(o[3],function(){answer(o===x,x);}));});
    } else {
      q.innerHTML='<span style="font-size:2.2em">'+x[3]+'</span><br>この音の文字は？';
      opts.forEach(function(o){c.appendChild(btn(o[0]+' '+o[1],function(){answer(o===x,x);}));});
    }
  }
  function answer(ok,x){
    if(locked)return;locked=true;asked++;
    if(ok){right++;delete weak[x[0]];}else{weak[x[0]]=1;}
    var f=$('cd-f');
    f.innerHTML=(ok?'<b style="color:#1a7f37">正解！</b>':'<b style="color:#c0201a">不正解</b>')+'　'+x[0]+' '+x[1]+'＝'+x[3]+'（名前：'+x[2]+'）<br>'+x[4];
    var b=btn('次へ',next);f.appendChild(b);score();
  }
  ['cd-mode','cd-range'].forEach(function(id){$(id).addEventListener('change',reset);});
  $('cd-reset').addEventListener('click',reset);
  reset();
})();
</script>

## 覚え方のヒント

- **英語と形も音も同じ**：А К М О Т。**まず、ここから**。
- **英語と形が同じで音が違う**（まちがえやすい）：**В（ヴ）、Н（ヌ）、Р（ル）、С（ス）、У（ウ）、Х（ハ）**。**「範囲」で「英語と似て、音が違う」を選ぶと集中して、練習できる**。
- **形が、独特**：**Б Ж Ц Ч Ш Щ Ы Ю Я**。
- **苦手がたまったら、「苦手だけ」でくり返す**。
- **文字を覚えたら、[読み方のルール](./rules.html)と[単語とカタカナ読み](./words.html)に進む**。

## 関連ページ
- [キリル文字の一覧（33文字）](./alphabet.html)
- [五十音をロシア語（キリル文字）で書くと](./gojuon.html)
- [ロシア語習得マップ](./roadmap.html)

[← ロシア語の読み方に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
