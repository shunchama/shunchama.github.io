---
layout: default
title: picocli（コマンドラインツール）
parent: Java：ライブラリ紹介
grand_parent: Java
nav_order: 10
date: 2026-11-28
---

{% raw %}
# picocli（コマンドラインツール）

**コマンドラインの引数を解析し、ヘルプとサブコマンドを備えた、本格的なCLIツール**を作るライブラリです。**アノテーション**で、オプションや引数を宣言します。

| 項目 | 内容 |
| --- | --- |
| 座標 | `info.picocli:picocli` |
| 動作確認 | picocli 4.7.7、JDK 21 |
| 特徴 | **1つのJARで依存なし**、**自動ヘルプ**、**シェル補完**、**GraalVMのネイティブイメージに対応** |

## 導入（Maven）

```xml
<dependency>
  <groupId>info.picocli</groupId>
  <artifactId>picocli</artifactId>
  <version>4.7.7</version>
</dependency>
```

## 1. 基本：オプションと引数

```java
import picocli.CommandLine;
import picocli.CommandLine.*;
import java.util.concurrent.Callable;

@Command(name = "greet", mixinStandardHelpOptions = true, version = "greet 1.0",
         description = "挨拶を表示します")
public class GreetCommand implements Callable<Integer> {

    @Parameters(index = "0", description = "挨拶する相手の名前")
    String name;

    @Option(names = {"-c", "--count"}, defaultValue = "1", description = "繰り返す回数（既定値: ${DEFAULT-VALUE}）")
    int count;

    @Option(names = {"-u", "--upper"}, description = "大文字にする")
    boolean upper;

    @Override
    public Integer call() {
        for (int i = 0; i < count; i++) {
            String msg = "Hello, " + name + "!";
            System.out.println(upper ? msg.toUpperCase() : msg);
        }
        return 0;                                    // 終了コード
    }

    public static void main(String[] args) {
        // 実際は、new CommandLine(new GreetCommand()).execute(args) の戻り値で、System.exit する
        int code1 = new CommandLine(new GreetCommand()).execute("Taro", "-c", "2");
        int code2 = new CommandLine(new GreetCommand()).execute("Hanako", "--upper");
        System.out.println("終了コード: " + code1 + ", " + code2);
    }
}
```

**実行結果**

```
Hello, Taro!
Hello, Taro!
HELLO, HANAKO!
終了コード: 0, 0
```

**実際のツールでは**：`public static void main(String[] args) { System.exit(new CommandLine(new GreetCommand()).execute(args)); }`と書き、実行時の引数をそのまま渡します。

## 2. 自動で作られる、ヘルプとエラーメッセージ

```java
import picocli.CommandLine;
import picocli.CommandLine.*;
import java.io.*;

public class HelpDemo {
    @Command(name = "copy", mixinStandardHelpOptions = true, version = "copy 2.1",
             description = "ファイルをコピーします", footer = "詳細は、ドキュメントを参照してください。")
    static class Copy implements Runnable {
        @Parameters(index = "0", paramLabel = "SRC", description = "コピー元") String src;
        @Parameters(index = "1", paramLabel = "DST", description = "コピー先") String dst;
        @Option(names = {"-r", "--recursive"}, description = "ディレクトリを、再帰的にコピーする") boolean recursive;
        @Option(names = "--mode", description = "コピーのモード（${COMPLETION-CANDIDATES}）") Mode mode = Mode.SAFE;
        enum Mode { SAFE, FORCE }
        public void run() { System.out.println("copy " + src + " -> " + dst + " mode=" + mode); }
    }

    public static void main(String[] args) {
        CommandLine cl = new CommandLine(new Copy());
        cl.usage(System.out);                                      // ヘルプを表示

        System.out.println("---- 正しい引数 ----");
        cl.execute("a.txt", "b.txt", "--mode", "FORCE");

        System.out.println("---- 不正な値 ----");
        StringWriter err = new StringWriter();
        cl.setErr(new PrintWriter(err));
        int code = cl.execute("a.txt", "b.txt", "--mode", "UNKNOWN");
        System.out.println("終了コード=" + code);
        System.out.println(err.toString().lines().findFirst().orElse(""));
    }
}
```

**実行結果**

```
Usage: copy [-hrV] [--mode=<mode>] SRC DST
ファイルをコピーします
      SRC             コピー元
      DST             コピー先
  -h, --help          Show this help message and exit.
      --mode=<mode>   コピーのモード（SAFE, FORCE）
  -r, --recursive     ディレクトリを、再帰的にコピーする
  -V, --version       Print version information and exit.
詳細は、ドキュメントを参照してください。
---- 正しい引数 ----
copy a.txt -> b.txt mode=FORCE
---- 不正な値 ----
終了コード=2
Invalid value for option '--mode': expected one of [SAFE, FORCE] (case-sensitive) but was 'UNKNOWN'
```

## 3. サブコマンド

`git commit`、`git push`のように、**コマンドの中に、サブコマンド**を持たせます。

```java
import picocli.CommandLine;
import picocli.CommandLine.*;

@Command(name = "todo", subcommands = {TodoApp.Add.class, TodoApp.Done.class, TodoApp.ListCmd.class},
         description = "簡単なTODO管理")
public class TodoApp implements Runnable {

    public void run() { System.out.println("サブコマンドを指定してください（add / done / list）"); }

    @Command(name = "add", description = "タスクを追加する")
    static class Add implements Runnable {
        @Parameters(index = "0") String title;
        @Option(names = "--priority", defaultValue = "3") int priority;
        public void run() { System.out.println("追加: " + title + " (優先度 " + priority + ")"); }
    }

    @Command(name = "done", description = "タスクを完了にする")
    static class Done implements Runnable {
        @Parameters(index = "0") int id;
        public void run() { System.out.println("完了: #" + id); }
    }

    @Command(name = "list", description = "一覧を表示する")
    static class ListCmd implements Runnable {
        @Option(names = "--all") boolean all;
        public void run() { System.out.println("一覧（all=" + all + "）"); }
    }

    public static void main(String[] args) {
        CommandLine cl = new CommandLine(new TodoApp());
        cl.execute();
        cl.execute("add", "牛乳を買う", "--priority", "1");
        cl.execute("done", "7");
        cl.execute("list", "--all");
    }
}
```

**実行結果**

```
サブコマンドを指定してください（add / done / list）
追加: 牛乳を買う (優先度 1)
完了: #7
一覧（all=true）
```

## 4. 主な機能

| 機能 | 内容 |
| --- | --- |
| **型の自動変換** | `int`、`long`、`boolean`、`File`、`Path`、`enum`、`LocalDate`、`List<T>`など |
| **必須オプション** | `@Option(required = true)` |
| **複数値** | `List<String>`や配列のオプション（`-f a -f b`） |
| **パスワード入力** | `@Option(interactive = true)`：**エコーなしで、入力を求める** |
| **相互排他のオプション** | `@ArgGroup(exclusive = true)` |
| **検証** | `ParameterException`を投げて、エラーを返す |
| **シェル補完** | **bash/zshの補完スクリプト**を、自動生成 |
| **ANSIの色、スタイル** | ヘルプやエラーに、色を付ける |
| **GraalVM** | **ネイティブイメージ**用の設定を、自動生成（起動が速い、単体で配布できる） |
| **環境変数・設定ファイルからの既定値** | `defaultValueProvider` |

## 5. CLIツールの設計の指針

| 指針 | 内容 |
| --- | --- |
| **終了コード** | **成功は`0`、失敗は非0**。スクリプトから、使えるようにする |
| **標準出力と標準エラーを分ける** | **結果は`stdout`**、**ログ・エラーは`stderr`**（パイプで、結果だけを渡せる） |
| **ヘルプを充実させる** | **例**も含める |
| **既定値を、安全にする** | 破壊的な操作には、`--force`などを要求する |
| **冪等性** | 同じコマンドを、繰り返しても、問題が起きない |
| **機械が読める出力** | `--json`などのオプション |

## 6. 他の選択肢

| ライブラリ | 内容 |
| --- | --- |
| **Apache Commons CLI** | 古典的。機能は、少なめ |
| **JCommander** | アノテーションベース |
| **Spring Shell** | Springアプリを、対話的なシェルにする |
| **Clikt**（Kotlin） | Kotlin向け |

公式：<https://picocli.info/>（リンクは記憶に基づく）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
