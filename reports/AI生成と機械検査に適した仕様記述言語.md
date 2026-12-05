# 約80言語の比較がTLA+を選び出す

既存の約80の仕様記述言語・記法を7つの基準（C1〜C7）で比べた結果、実装をその仕様でテストするスクリプトの土台としては、**主言語にTLA+を選ぶのが最も妥当である**。TLA+は集合論と時相論理を基盤とし、ユーザーが挙げた仕様向きの要素（宣言的な記述、非決定性と抽象化、不変条件と詳細化、量化子、集合と関数、状態遷移、時相的な性質と公平性）をすべてライブラリではなく言語の中核に持ち、記述対象も分散プロトコルに限られない。「LLMが多く学習している」という条件はどの形式仕様言語でも絶対量としては満たせない（TLA+のリポジトリ数はPythonの約2万3千分の1）ため、形式言語どうしでの相対的な存在量と、検査器との反復で性能が上がるかどうかで判断した。その観点でTLA+は三点で抜きん出る。形式仕様言語の中で存在量が上位にあってLLM生成の評価研究が最も多いこと、TLC・Apalache・TLAPSという検査器がTLA+ Foundationのもとで保守されていること、そしてAWS・Microsoft・MongoDBでトレース検証とモデルベーステストによって実装と仕様を突き合わせ、実際のバグを見つけた査読済みの実績があることである。弱点も明確で、2026年の最良モデルでも一発で意味的に正しいTLA+を書ける割合は**9〜28%**にとどまり、学習コストは高く、日本の公開事例はブログ程度しかないため、LLMの出力を検査器と実装のトレースで確かめる反復ループが前提になる。次点は条件付きで二つあり、入出力が決定的な関数を大量に差分テストするのが主目的ならDafny（またはLean 4）、国内の産業実績を最優先するならVDMが上に来るが、VDMにはLLMに関する証拠が一つもない。

## LLMの学習量はどの仕様言語でも桁違いに少なく、性能を分けるのは検査器との反復

「よく学習されている」という条件は、形式仕様言語では絶対量として成り立たない。2026年12月5日時点のGitHub検索で主要言語がPythonのリポジトリは**37,217,354件**あるのに対し、TLA+は**1,605件**（約2万3千分の1）、Isabelleは1,543件、Alloyは1,384件、Dafnyは**821件**（約4万5千分の1）、Quintは52件しかない（[GitHub REST search API](https://api.github.com/search/repositories?q=language:TLA)）。学習コーパス側の扱いはさらに厳しい。VDM・Z・Event-B・Why3・OCLはGitHubの言語判定器Linguistに言語として登録されておらず（[Linguist languages.yml](https://github.com/github-linguist/linguist/blob/main/lib/linguist/languages.yml)）、Linguist系の判定器で言語ラベルを付けるThe Stack v2にもVDM・Event-B・Z・B・ASMのラベルはない（[the-stack-v2 language_labels.csv](https://github.com/bigcode-project/the-stack-v2/blob/main/pull_requests_and_issues/language_labels.csv)）。The Stack v1の言語対応表は、TLA+とDafnyをそもそも収録していなかった（[bigcode-dataset](https://github.com/bigcode-project/bigcode-dataset/blob/main/language_selection/programming-languages-to-file-extensions.json)）。唯一の例外がLeanで、リポジトリ数29,040件と形式言語の中で突出し、2026年の新規リポジトリは12月5日までに**21,574件**と前年の2,909件の7倍に伸びたが（同API）、その中身は主に数学である。

同じ課題で言語を比べた数少ないベンチマークは、学習量の順位と逆の結果を示す。形式仕様からコードと証明を合成するvericoding（12,504課題）の成功率はDafny **82.2%**、Verus 44.2%、Lean **26.8%**で、著者らはLeanの低さを、LLMの学習が数学の定理証明に偏っているためだと説明する（[Bursuc et al., arXiv 2509.22908](https://arxiv.org/pdf/2509.22908)）。77の古典アルゴリズムを同じ契約で比べたAlgoVeri（ICML 2026）もDafny 40.3%、Verus 24.7%、Lean 7.8%と同じ順位である（[PMLR v306](https://proceedings.mlr.press/v306/zhao26bm.html)）。学習量よりも効いているのは、検査器の出力をLLMに返して直させる反復だ。Verusの証明合成は単発の44.7%から生成と修復のループで91.3%へ（[verus-bench results](https://github.com/microsoft/verus-proof-synthesis/blob/main/leaderboard/data/verus-bench-results.json)）、自然言語から検証済みのDafnyメソッドを合成する課題は10〜19%から58%へ（[Misu et al., FSE 2024](https://arxiv.org/abs/2402.00247v2)）、要求からEvent-Bモデルを合成する課題の要求充足率は**0.40から0.94**へ上がった（[EventB_Agent artifact](https://github.com/HongshuW/EventB_Agent)）。

TLA+には2025〜2026年に専用の評価が少なくとも6本あり、結果は一貫している。30モデル・205仕様の評価では、構文検査（SANY）の最高合格率が26.6%、モデル検査（TLC）を通る意味的な合格は最高**8.6%**で、意味的に正しい出力は段階的なプロンプトでしか得られず、コードに特化したモデルはかえって成績が悪かった（[Bisharat et al., arXiv 2606.05792](https://arxiv.org/abs/2606.05792)）。TLCの実行で採点するTLA+-Benchでは最良モデルが既定で約16%、インタフェース名を与えると約26%（[arXiv 2607.23425](https://arxiv.org/abs/2607.23425)）、識別子を改名して暗記の影響を探ったALIASではClaude Opus 4.8の正答率が28%から18%に下がった（[arXiv 2610.29767](https://arxiv.org/abs/2610.29767v1)）。一方で構文はほぼ解決済みで、実行可能なJavaScriptとTLA+で仕様を書かせた研究では、全モデルが両方で構文的に正しい仕様を書いた（[JS-SAM, arXiv 2607.13092](https://arxiv.org/pdf/2607.13092)）。同じ実システム群でAlloyとPATも試したSysMoBenchでは、両者の生成物はほぼ全件が構文・型検査で落ち、著者らは「TLA+が依然として実用的な選択」と結論した（[SysMoBench, arXiv 2509.23130](https://arxiv.org/abs/2509.23130)）。反対方向の証拠もあり、FM-benchの著者はTLA+やCoqの仕様はACSLより長く生成しにくいと述べている（[Cao et al., ACL 2025](https://aclanthology.org/2025.acl-long.1310)）。

| 言語 | GitHubリポジトリ数 | 学習コーパスでの扱い | 仕様・検証タスクでのLLM実測（課題が異なるため横比較は不可） |
|---|---|---|---|
| Lean 4 | 29,040（2026年の新規21,574） | Linguist・Stack v2に登録。中身は数学が中心 | 仕様→コード＋証明 26.8%。関数仕様の健全かつ完全な生成 約52% |
| TLA+ | 1,605 | Linguistに登録、Stack v1には無し | 自然言語→仕様のTLC合格 8.6%（30モデル中の最高）〜28%（Opus 4.8） |
| Alloy 6 | 1,384 | Linguist・Stack v1/v2に登録 | 欠陥仕様の修復 GPT-4oで63〜74%。システム記述ではほぼ全件不合格 |
| Dafny | 821 | Linguistに登録、Stack v1には無し | 仕様→コード＋証明 82.2%。自然言語→検証済みメソッド 58% |
| Quint | 52 | Linguist未登録 | 公開ベンチマークなし |
| Event-B | 言語として未登録 | XMLで保存、Stack v2にラベル無し | GPT-5エージェントで要求充足93.8%（ツールなしの合成では40%） |
| VDM | 言語として未登録 | Stack v2にラベル無し | 研究なし |
| （参考）Python | 37,217,354 | — | — |

表のAlloyの修復率は、著者らが公開した実験データから算出した値である（[AlloySpecRepair results](https://github.com/Mohannadcse/AlloySpecRepair/tree/main/Results/RepairResults)）。これらの数字を読むには二つの注意が欠かせない。第一に、**検査を通ることと意図どおりであることは別物**である。Lean上のCLEVERでは、few-shotで生成した仕様の71〜87%がコンパイルできても、参照仕様と同値だと証明できたのは最大**1.24%**、エージェント型のClaude Codeでも41.6%だった（[CLEVER leaderboard](https://github.com/trishullab/clever/blob/main/docs/leaderboard.html)）。第二に、**仕様を書くことは証明を書くことよりずっと易しい**。Leanの関数単位の課題では健全かつ完全な仕様が約52%得られた一方、証明は5%未満だった（[VERINA, ICLR 2026](https://iclr.cc/virtual/2026/poster/10011965)）。本件は「仕様＋テスト」で使う前提なので、証明込みのvericodingの数字は測っている対象が半分ずれている。したがってC3は、形式言語どうしで見た相対的なコーパス量、仕様を書く課題での実測性能、意味の誤りを機械的に暴ける検査器の有無という三点で評価すべきで、最も効くのは三点目である。

この見方は、ユーザーが内部DSLを退けた判断も裏づける。GPT-4oは低頻度のAPI呼び出しを38.58%しか正しく書けず（[Jain et al., arXiv 2407.09726](https://arxiv.org/abs/2407.09726)）、Python上の論理プログラミング記法Pykeは、Logic-LMが使う三つのソルバー記法の中でLLMにとって最も扱いにくかった（[ALTA 2024](https://aclanthology.org/2024.alta-1.4.pdf)）。自作ライブラリはホスト言語の構文を借りられても、その意味についての学習量は借りられない。

## 汎用性と仕様向き要素の二条件で、約80言語は7言語に絞られる

最初のふるいには、ユーザーが言語そのものに求めた二条件を使った。特定の実装言語・領域・側面に縛られないこと（C1）と、仕様向きの要素をライブラリの約束事ではなく言語定義として持つこと（C2）である。この二条件で系統ごとに外れた言語と理由を下表にまとめる。

| 系統 | 主な言語 | 外れた主な理由 |
|---|---|---|
| 実装言語への注釈型 | ACSL/Frama-C, JML, SPARK, Eiffel, Verus, Prusti, Creusot, Kani, Liquid Haskell, Stainless, Gobra/Nagini, VeriFast | 仕様が単一のホスト言語の型とメモリモデルに縛られ、別言語の実装やシステム全体を対象にできない |
| 中間検証言語 | Boogie, Viper, Why3/WhyML | 検証器を作る人向け。Why3は単独の言語だがLLM評価が皆無で、抽出先はOCaml中心 |
| 主流言語＋契約/PBTライブラリ | icontract, deal, CrossHair, .NET Code Contracts, Hypothesis, fast-check, jqwik | ユーザーが退けた「汎用言語＋ライブラリ」そのもの |
| 汎用関数型言語＋QuickCheck | Haskell, OCaml, Erlang | 実装テストの実績は最強級だが、一般のプログラミング言語でありPythonと同じ批判が当たる |
| 並行・実時間に特化したモデル検査 | Promela/SPIN, SMV/NuSMV/nuXmv, UPPAAL, ペトリネット, CSPm/FDR4, mCRL2 | データの抽象が弱いか対象が限られる。LLM評価がない。商用利用に別ライセンスが要るものがある |
| 時相論理 | LTL, CTL, MTL, STL | 性質を書く専用の言語で、システム自体は書けない。主言語に組み込む補助言語の位置づけ |
| 汎用だが証拠や保守が不足 | Maude, FizzBee, CafeOBJ, CASL, Z, ASMETA | LLM評価がない。ツールが停滞しているか、一つの研究室に依存している |
| 論理・制約・問合せ | SMT-LIB, TPTP, Prolog, Datalog/CodeQL, ASP, MiniZinc, K, 数学記法 | ソルバー間の交換形式で人が読む仕様に向かないか、組合せ探索や静的解析など特定領域向け |
| Lean以外の証明支援系 | Rocq, Isabelle/HOL, Agda, Idris 2, F*, ACL2, PVS, HOL4 | 産業実績はあるが、ソフトウェア仕様でのLLM評価が乏しい。時相を持たず、学習コストが高い |
| 標準モデリング言語 | SysML v2/KerML, UML+OCL, AADL+AGREE, SCXML, Simulink/Stateflow, Modelica, BPMN, DMN | LLMでの生成が弱いか、制御・物理・業務プロセスなど扱う側面が限られる |
| 半形式・テスト記述 | EARS, Gherkin, FRETish, Attempto CE, TTCN-3, Robot Framework | 形式的な意味論がない、例しか書けない、時相の性質しか書けない、またはツールが休眠している |
| インタフェース・データ記述 | OpenAPI, AsyncAPI, TypeSpec, Smithy, CUE, ASN.1, JSON Schema | データの形や境界は書けるが、入出力の関係や状態遷移は書けない |
| AI時代の仕様駆動開発 | Kiro, GitHub Spec Kit, Tessl, OpenSpec, BMAD | Markdownと構造化された自然言語で書き、機械検査は構造とリンクの確認にとどまる |
| **最終候補** | **TLA+, Quint, Dafny, Lean 4, Alloy 6, VDM, B/Event-B**（参考としてP） | 以下で比較する |

主な除外にはそれぞれ根拠がある。注釈型のJML・SPARK・VerusはそれぞれJava・Ada・Rustの関数に付ける注釈で（[OpenJML](https://www.openjml.org/documentation/checks.shtml)、[SPARK RM](https://docs.adacore.com/spark2014-docs/html/lrm/introduction.html)、[MSR Verus](https://www.microsoft.com/en-us/research/project/practical-system-verification/)）、別言語の実装を仕様の対象にできない。LLMがACSL注釈の96〜98%を通したという報告もあるが（[AutoACSL, arXiv 2606.20969](https://arxiv.org/pdf/2606.20969)）、それは既存のコードに注釈を付ける課題で、意図から仕様を起こす課題ではない。モデル検査系ではライセンスも壁になり、nuXmvは非商用・学術目的に限られ（[nuXmv licence](https://nuxmv.fbk.eu/license.html)）、FDR4は学術の教育・研究以外は有償である（[FDR4](https://cocotec.io/fdr/)）。標準モデリング言語ではLLM生成の弱さが目立ち、SysML v2は17のLLMで評価して最高でもF1 62%・BLEU 4%（[SysMBench, arXiv 2508.03215](https://arxiv.org/html/2508.03215v1)）、OCLはGPT-5やClaude Sonnet 4.5でも誤りが多い（[ESEM 2026](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.48/LIPIcs.ESEM.2026.48.pdf)）。AI時代の仕様駆動開発で最も踏み込んだKiroでも、EARS形式の受け入れ基準から性質を抜き出してPBTを回す段階にとどまり、公式文書自身が「すべての要求がきれいに性質へ対応するわけではない」と認めている（[Kiro docs](https://kiro.dev/docs/specs/correctness/)）。Thoughtworks Radarも仕様駆動開発を「Assess」に置く（[Thoughtworks Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development)）。OpenAPIはSchemathesisで755件のバグを見つけた実績があるが（[Schemathesis, ICSE 2022](https://arxiv.org/abs/2112.10328)）、検査できるのはインタフェースの表面だけである。Zは主要なオープンソースツールCZTの最終更新が2024年11月（[CZT](https://github.com/community-z-users/czt)）、CafeOBJは最新版が2020年の1.6.0で（[CafeOBJ](https://github.com/CafeOBJ/cafeobj)）、どちらも保守が止まりつつある。

残った7言語の仕様向き要素には、はっきりした差がある。**TLA+**はZF集合論と行動の時相論理（TLA）の上に、集合・関数・列、∀/∃、CHOOSE、非決定的な次状態関係、含意としての詳細化、弱・強公平性を持つ（[TLA+ home](https://lamport.azurewebsites.net/tla/tla.html)）。プロトコル専用でもなく、Azure Cosmos DBは5つの整合性レベルの厳密な定義をTLA+仕様に委ねている（[Microsoft Learn](https://learn.microsoft.com/azure/cosmos-db/consistency-levels)）。Hackettらはサービス内部をまったく表さない約390行のクライアント視点の仕様で、10個の活性と14個の安全性、さらに強整合性が原子的なレジスタを詳細化していることを検査した（[Hackett et al., arXiv 2210.13661](https://arxiv.org/abs/2210.13661v1)）。関数の契約は、行動の実行条件と、変数の前後関係（`x`と`x'`）として書く。**Quint**は同じTLAの意味論を型付きのプログラマ向け構文で包んだ言語である（[quint](https://github.com/informalsystems/quint)）。**Dafny**は事前・事後条件、フレーム、停止性、ゴースト状態、集合と列、量化子を持つが（[MSR Dafny](https://www.microsoft.com/en-us/research/project/dafny-a-language-and-program-verifier-for-functional-correctness/)）、並行性や時相的な性質はIronFleetのようにTLA流の状態機械の詳細化として手で符号化する必要がある（[IronFleet](https://www.microsoft.com/en-us/research/publication/ironfleet-proving-practical-distributed-systems-correct/)）。**Lean 4**は依存型で何でも書けるが、状態と時相は言語の機能ではなくライブラリの約束事として持ち込むことになる。**Alloy 6**は可変のシグネチャと過去演算子付きのLTLを持ち、関係論理の宣言性は随一だが、解析は有界で、仕様そのものは実行できない（[Alloy 6](https://github.com/AlloyTools/alloytools.github.io/blob/master/alloy6.md)）。**VDM**は集合・列・写像という抽象型、データ型の不変条件、暗黙的な事前・事後条件を持ち、VDM++で並行性、VDM-RTで実時間を扱うが、時相論理はない（[Overture: VDM](https://github.com/overturetool/overturetool.github.io/blob/master/method/index.md)）。**Event-B**は集合論・詳細化・証明が中核で、活性を扱うには追加の証明規則が要る（[awesome-event-b](https://github.com/eventb-rossi/awesome-event-b)）。参考として残した**P**は、通信する状態機械としてシステムを書き、仕様を大域モニタとして書く操作的な言語である（[What is P?](https://p-org.github.io/P/whatisP/)）。

## 実装テストは、TLA+のトレース検証とDafny/Leanの差分テストで実証済み

### TLA+はトレース検証で実装の食い違いを毎回見つけた

トレース検証は、実装の実行記録が仕様の許す振る舞いになっているかを検査する手法である。Cirstea・Kuppe・Merzらは、実装の実行トレースを記録するJava計装API、トレースと仕様を結び付けるTLA+演算子、TLCを走らせるスクリプトを整備してトレース検証を制約付きのモデル検査に帰着させ、記録するのは選んだ仕様変数の更新だけでよいとした。この手法を適用した分散プログラムでは、**すべてで仕様と実装の食い違いが見つかった**（[Cirstea et al., arXiv 2404.16075](https://arxiv.org/abs/2404.16075)）。MicrosoftのConfidential Consortium Framework（CCF）では、モデル検査・シミュレーション・トレース検証を組み合わせて合意プロトコルの**バグを6件（安全性5件、活性1件）**見つけた。トレース仕様は元の仕様に行番号の変数を加えたもので、トレースの末尾まで到達できなければ不一致と判定する。トレース検証で重大な安全性バグを捉えたことが、トレース検証への追加投資につながった（[Howard et al., NSDI 2025](https://www.usenix.org/system/files/nsdi25-howard.pdf)）。

MongoDBの事例は成功と失敗の両方を示す。2020年、既存のC++サーバに後からトレース収集を組み込んで高水準のTLA+仕様と照合する試みは、手書きテスト5件と乱択テスト1件に適用した段階で「労力に見合わない」として打ち切られた。一方、Realm Syncの操作変換アルゴリズムでは仕様の全振る舞いを列挙してC++の単体テストを生成し、**分岐網羅100%**を達成した（[Davis et al., PVLDB 2020](https://www.vldb.org/pvldb/vol13/p1346-davis.pdf)）。成否を分けたのは言語ではなく、仕様の粒度が実装の観測できるイベントに合っていたかどうかである。MongoDBはその後も適合性検査の取り組みを公表している（[MongoDB engineering blog](https://www.mongodb.com/company/blog/engineering/conformance-checking-at-mongodb-testing-our-code-matches-our-tla-specs)）。

### DafnyとLeanは関数単位の差分テストを本番規模で回した

AWSは毎秒約10億回呼ばれる認可エンジンを4年かけてDafnyで作り直し、可読なJavaへコンパイルして、本番の約10^15件のサンプルで差分テストとシャドーテストを行ったうえで、2024年に問題なく置き換えた（[Amazon, ICSE 2025](https://cdn.amazon.science/bb/40/22ac44f84f6d8eb625ac9666a00f/formally-verified-cloud-scale-authorization.pdf)）。認可言語Cedarでは、Dafnyモデルに対する差分ランダムテストで25件、証明で4件のバグが見つかり（[POPL 2024 SRC poster](https://bhaktishh.github.io/papers/popl-24-src-poster.pdf)）、後継のLeanモデルでは差分テストとPBTで21件、証明で4件が見つかった（[How We Built Cedar, arXiv 2407.01688](https://arxiv.org/abs/2407.01688)）。Leanモデルは1入力を約5µsで評価し（Rustは約7µs）、毎晩数百万件を流し、モデル・証明・差分テストが最新でなければリリースしない（[AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development)）。Dafny自体も、検証器の反例からテストを作る`dafny generate-tests`を持ち（[Dafny Reference Manual](https://dafny.org/dafny/DafnyRef/DafnyRef)）、`{:test}`メソッドからRustの`#[test]`を生成できる（[v4.8.1 release notes](https://newreleases.io/project/github/dafny-lang/dafny/release/v4.8.1)）。

この方式自体は言語を選ばない。VolvoのAUTOSAR仕様3,000ページ超をErlangのQuickCheckモデルにした事例では、複数ベンダーの実装から200件を超える問題が出た（[Arts et al., ICSTW 2015](https://research.chalmers.se/en/publication/219899)）。弱点も報告されており、Agdaで書いたCardanoの台帳仕様はHaskellへ変換してQuickCheckで本番実装と突き合わせているにもかかわらず、仕様と本番実装が食い違っていった（[FMBC 2024](https://drops.dagstuhl.de/storage/01oasics/oasics-vol118-fmbc2024/OASIcs.FMBC.2024.2/OASIcs.FMBC.2024.2.pdf)）。

### 残りの候補は実績か適用範囲が弱い

QuintはRust向けのQuint Connectで仕様から導いたシナリオを実装に対して再生でき、crates.ioでの累計ダウンロードは約15.6万件あるが、事例はベンダー自身のものに限られる（[quint-connect](https://github.com/informalsystems/quint-connect)、[crates.io](https://crates.io/crates/quint-connect)）。PのPObserveは計装なしでサービスのログを仕様のモニタと照合でき、2023年にAWSで作られたが、効果の数値は公開されていない（[PObserve docs](https://p-org.github.io/P/advanced/pobserve/pobserve/)、[Brooker & Desai, CACM 2025](https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/)）。VDMはVDMJのインタプリタをそのまま実行可能なテストオラクルとして使え、組合せテスト生成・JUnit連携・Javaコード生成も持つ（[VDMJ](https://github.com/nickbattle/vdmj)、[VDM-VSCode](https://github.com/overturetool/vdm-vscode)）。B/Event-Bは証明したモデルからC・Ada・Rustなどのコードを生成し、作り方そのもので正しさを保証するのが主な路線で、独立に書かれた実装をテストする道具ではない（[linguist PR #7651](https://github.com/github-linguist/linguist/pull/7651)）。Alloyの実装テスト研究（TestEra、Korat）は、おおむね2009〜2015年のものである（[Alloy case studies](https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/case-studies.md)）。

### トレース照合はAIが書いた仕様の検査も兼ねる

この節で最も重要なのは、**トレースとの適合を調べることが、AIが書いた仕様の検査も兼ねる**点である。実システム11件でLLMのTLA+モデリング能力を測るSysMoBenchは、構文と実行時検査に各0.15、実システムのトレースとの適合と専門家の書いた不変条件に各0.35の重みを置いて採点する（[SysMoBench README](https://github.com/specula-org/SysMoBench)）。つまり「実装をテストするスクリプト」と「AIが書いた仕様が意図どおりかを確かめる仕組み」は、同じトレース照合で実現できる。どの言語を選んでも、実装の出来事を仕様の行動や変数に写すアダプタは案件ごとのコードとして書くことになり、労力の大半はそこにかかる。ただしそれは普通のテストコードであって仕様言語ではないので、ユーザーが退けた内部DSLの問題を仕様の層に持ち込むことにはならない。

## 産業実績は、海外ではTLA+・Dafny・Lean、国内ではVDMが突出する

### 海外ではTLA+が複数企業で最も厚い

AWSは早くからTLA+を使い、DynamoDBでは技術者一人が約2週間で言語を習得して仕様を書いたと報告している（[Newcombe et al., CACM](https://cacm.acm.org/research/how-amazon-web-services-uses-formal-methods/)）。2025年時点でもTLA+・P・PBT・決定的シミュレーション・障害注入を組み合わせている（[Brooker & Desai, CACM 2025](https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/)）。MicrosoftのAzure Cosmos DBは整合性レベルの公式定義をTLA+仕様に置き、仕様を書く過程で文書の誤りを2件見つけ、28日間続いた優先度の高い障害の根本原因の説明にも役立てた（[Hackett et al., arXiv 2210.13661](https://arxiv.org/pdf/2210.13661)）。ツールが続くことにも裏づけがある。2023年4月にLinux Foundation傘下でTLA+ Foundationが発足し（[TechCrunch](https://techcrunch.com/2023/04/21/linux-foundation-launches-new-organization-to-maintain-tla/amp/)）、ApalacheはCAV 2026でツール論文を発表して2026年10月にv0.62.3を公開した（[CAV 2026](https://dl.acm.org/doi/10.1007/978-3-032-32519-8_8)、[Apalache releases](https://github.com/apalache-mc/apalache/releases)）。同財団の助成によるファジング研究はTLA+のツール群に110件の問題（うちApalacheが17件）を見つけており、保守が活発であることと、バグがまだ残っていることの両方を示している（[FuzzTLA, arXiv 2612.06013](https://arxiv.org/html/2612.06013)）。

他の候補の実績は、特定の組織か領域に集中する。Dafnyは前述の認可エンジンとAWS Encryption SDKでAWSに集中し（[aws-encryption-sdk-dafny](https://github.com/aws/aws-encryption-sdk-dafny)）、Cedarのチームは実行速度、ライブラリの充実、信頼して使う基盤（TCB）の小ささを理由にDafnyからLeanへ移った（[AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development)）。Lean 4にはCedarのほか、AWS Clean Roomsに組み込まれた差分プライバシー用のサンプラー（[SampCert, arXiv 2412.01671](https://arxiv.org/abs/2412.01671)）や、Microsoft SymCryptのRust暗号コードの検証（[MSR blog](https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/)）があるが、いずれも2023年以降と新しい。B/Event-Bは鉄道に強く、CLEARSYのSIL4対応プラットフォームはBによる証明で単体テストと結合テストを置き換えるとしており（[CSSP Handbook](https://github.com/CLEARSY/CSSP-Programming-Handbook)）、BはEN 50128/IEC 62279の附属書に記載され、後継のEN 50716でも残っている（[awesome-event-b](https://github.com/eventb-rossi/awesome-event-b)）。Alloyの事例一覧は教育と研究が中心である（[Alloy case studies](https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/case-studies.md)）。

### 国内で製品名の出る事例はVDMだけ

日本の事例に絞ると構図が変わる。公開情報で製品レベルの適用が名前付きで確認できたのは**VDMだけ**である。モバイルFeliCa ICチップのファームウェア開発にVDM++を適用した報告がFM 2008にあり（論文本文は本調査で未確認）（[Kurita et al., FM 2008](https://doi.org/10.1007/978-3-540-68237-0_31)）、同じ取り組みの栗田太郎氏は2009年と2015年（招待講演）にOverture Workshopで続報を発表している（[7th Overture Workshop](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/7th-Overture-Workshop.md)、[overtureweb.bib](https://github.com/overturetool/overturetool.github.io/blob/master/publications/overtureweb.bib)）。Overtureの利用者一覧には小松製作所、SCSK、Designers' Den、SRA、NIIが載り（掲載時期は不明）（[Overture community](https://github.com/overturetool/overturetool.github.io/blob/master/community/index.md)）、CSK/SCSKが開発したVDMToolsはGPLv3で公開され（[vdmtools](https://github.com/vdmtools/vdmtools)）、SRAの小田朋宏氏によるViennaTalkは2026年12月時点でも更新が続く（[ViennaTalk](https://github.com/tomooda/ViennaTalk)）。2026年5月には第24回Overture WorkshopがNII（東京）で開かれた（[24th Overture Workshop](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/24th-overture-workshop.md)）。

これに対してTLA+の国内事例は、トレタがTLA+とPlusCalで分散システムを設計した記事（[note](https://note.com/hden/n/nf7098496da0f)）や、Finatextの試用記事（[Zenn](https://zenn.dev/finatext/articles/52a31182887493)）といったブログ記事にとどまる。ほかに見つかったのは、トヨタIT開発センターが研究プロジェクトでSPARK Proを採用したこと（[Electronic Specifier](https://www.electronicspecifier.com/news/analysis/toyota-itc-japan-selects-spark-pro-language-and-toolset-for-high-reliability-research-project)）、IPAの報告書がEvent-B/Rodinの国内利用を記録しているとされること（本調査では原本未読）（[IPA](https://www.ipa.go.jp/archive/files/000004620.pdf)）、産総研とレピダムがCoqでTLSを形式化した2010〜2012年度の研究（[NICT](https://www2.nict.go.jp/commission/seika/h24/14801_gaiyo_g.pdf)）程度で、国内の公開事例はどの言語でも薄い。

### 学習コストはTLA+の最大の弱点

AWSの形式手法の使い方を批判的に検証した論文は、繰り返し現れる課題として「急な学習曲線と、適切な抽象度の選び方の難しさ」を挙げる一方、AWS自身は2〜3週間で習得したと報告していることも記している（[Formal Methods in Industry, ACM](https://dl.acm.org/doi/abs/10.1145/3815784?af=R)）。LLMは書く手間を減らすが、生成された仕様が意図どおりかを審査するには依然として専門性が要る。この点では他の候補に分がある。CedarのLeanモデルはRust実装の約10分の1の規模で「とても読みやすい試作」と評され（[AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development)）、VDMはASCIIで書けるプログラミング言語風の構文で、VDMJは日本語の文字やdocx形式のソースにも対応している（[VDMJ](https://github.com/nickbattle/vdmj)）。

## TLA+を主言語とし、決定的な関数に限りDafnyで補う構成が、7基準を最もよく満たす

最終候補を基準ごとにまとめると下表になる。評価は本調査の判断である（◎強い、○十分、△弱い、×不適または証拠なし。C6の括弧内は国内事例）。

| 言語 | C1 汎用性 | C2 仕様要素 | C3 LLM | C4 検査ツール | C5 実装テスト | C6 産業実績（国内） | C7 可読性 |
|---|---|---|---|---|---|---|---|
| **TLA+** | ◎ | ◎ | ○ | ◎ | ◎ | ◎（△） | △ |
| Quint | ◎ | ○ | △ | ○ | ○ | △（×） | ○ |
| Dafny | ○ | ○ | ◎ | ◎ | ◎ | ◎（×） | ○ |
| Lean 4 | ◎ | ○ | ○ | ◎ | ◎ | ○（×） | △ |
| Alloy 6 | ○ | ◎ | △ | ○ | △ | △（×） | ○ |
| VDM | ◎ | ○ | × | ○ | ○ | ○（◎） | ○ |
| B / Event-B | ○ | ○ | △ | ◎ | ○ | ◎（△） | △ |
| （参考）P | ○ | △ | △ | ○ | ◎ | ◎（×） | ○ |

### TLA+は×を持たない唯一の候補で、判断の分かれ目はC3の重みにある

TLA+は7基準のうち5つで◎を取り、×が一つもない唯一の候補であり、ユーザーが言語そのものに求めたC1とC2でもどちらも◎を取る。判断が分かれるのはC3の重み付けで、LLMでの生成の実測を最重視するならDafnyが上に来る。それでもDafnyを主言語にしない理由は三つある。Dafnyの高い数字は「与えられた仕様に対してコードと証明を書く」課題のもので、ユーザーに必要な「意図から仕様を書く」課題はほとんど測られていない。DafnyのGitHub上の存在量（821件）はTLA+（1,605件）の約半分で、「一般的な言語」という意味でも優位にない。そして時相的な性質と非決定性を手で符号化する必要があり、汎用的な記述力という要求に直接響く。本調査はDafnyを最初から除くつもりも優遇するつもりもなく比べたが、その結果、Dafnyは関数の契約の領域では最上位でも、システム全体の仕様言語としてはTLA+に及ばなかった。

他の次点を主言語にしない理由も明確である。Lean 4は存在量と伸びで群を抜くが、中身は数学で、ソフトウェア検証のvericodingでは3言語中最下位であり、状態と時相もライブラリの約束事に頼る。VDMは仕様要素・ツール・国内実績の釣り合いがよいが、LLMに関する研究が一件もなく主要な学習コーパスに言語ラベルすらないので、C3を要件に含める以上は主言語にできない。Alloy 6は宣言的な仕様要素では最も純粋だが、SysMoBenchではLLMの出力がほぼ全件構文・型検査で落ち、仕様を実行できず、産業実績も薄い。Event-Bはツールを組み込んだループでのLLM合成が要求充足93.8%と目を引くが、単一の研究で公開コーパスはほとんどなく、本来の路線は独立した実装のテストではなく作り方による正しさの保証である。QuintはTLA+の意味論を保ったまま構文を親しみやすくしているが、TLA+では構文の誤りはすでにほぼ解消されており、残っている問題は意味の誤りなので、Quintの利点は主なボトルネックに効かない。しかも存在量は52件、バージョンは1.0未満で、事例もベンダー自身のものに限られる。

### TLA+での実装テストは、仕様の検査とトレース照合を一つのループにする

これまでの証拠と整合する手順はこうなる。まず要求をEARS形式などの構造化された自然言語で整理し、LLMにそれをTLA+へ翻訳させる。構造化された自然言語（FRETish）を中間表現にすると時相論理への翻訳精度が1.57倍になったという報告がある（[ARTEMIS, ICSE 2026](https://cs.stanford.edu/~trippel/pubs/mendoza_ICSE26.pdf)）。生成した仕様は構文をSANYで、不変条件と時相的な性質をTLCまたはApalacheで検査し、誤りをLLMに返して直させる。次に実装に計装を入れ、仕様の変数に対応する状態の更新を記録してトレース仕様で照合する。不一致は仕様の誤りか実装のバグのどちらかなので、人が判定する。小さく閉じたアルゴリズムでは、TLCで振る舞いを列挙して単体テストを生成する方式を併用する。最後にCedarと同じく、仕様の検査とトレース照合が通らなければリリースしない運用にすれば、Cardanoで起きた仕様と実装の乖離を防げる。入出力が決定的で大量の差分テストが必要な部品に限っては、その部品の参照モデルだけをDafny（またはLean 4）で書いて補う。AWS自身もTLA+・P・Dafny・Leanを用途ごとに使い分けている。

この選択には四つのリスクが残る。一発生成の意味的な正確さは9〜28%と低く、コードに特化したモデルはかえって成績が悪いため（[Bisharat et al., arXiv 2606.05792](https://arxiv.org/abs/2606.05792)）、検査器とのループと人による審査は省けない。トレース照合のアダプタには案件ごとの開発費がかかり、仕様が実装より抽象的すぎるとMongoDBのように頓挫する。TLCとApalacheは有限・有界のインスタンスしか検査しないため、無限の領域にわたる性質はTLAPSによる証明か標本による検査に頼ることになる。そして社内に説明できる国内の前例は、VDMほど揃っていない。優先する条件によって答えが変わる境界は次のとおりである。

| 優先する条件 | 選ぶ言語 | 根拠 |
|---|---|---|
| 状態・並行性・時相を含む一般のシステムを、AIでの生成と実装との突き合わせの両方で扱う | **TLA+** | C1・C2が◎、トレース検証の査読済み実績 |
| 入出力が決定的な部品を大量に差分テストし、LLM生成の成功率を最優先する | Dafny（次点はLean 4） | vericoding 82.2%、AWSでの10^15件の差分テスト、Cedar |
| 国内の産業実績と、実行可能な仕様の読みやすさを最優先する | VDM（VDMJ） | FeliCa、活発なOSSツール。LLM支援の効果は自前で確かめる必要がある |
| 鉄道など、認証規格のもとで証明による正しさが要る | B / Event-B | EN 50128系の附属書、CLEARSYのSIL4対応プラットフォーム |
| 非同期のイベント駆動サービスを本番ログで監視したい | P | AWSのPObserve |

この判断の確度には三つの留保が付く。調査ノートの数値の多くはarXivの本文ではなく検索結果の要約から取ったもので、本番の判断の前に原典で確かめる必要がある。LLMの評価はベンチマークごとに課題・採点方法・モデルの世代が異なり、異なるベンチマークや証明支援系の成功率は直接比べられないと警告する研究もある（[arXiv 2608.05420](https://arxiv.org/pdf/2608.05420)）。同じシステムの仕様をTLA+・Dafny・VDM・Alloyで書かせて意図への忠実さを比べた研究は見つからなかった。また、IPAの報告書などの一次資料を読めていないため、国内事例は少なめに見積もられている可能性がある。

## 結論

「LLMがよく学習している仕様言語」という問いへの答えは直感に反する。形式仕様言語の範囲では学習量は生成性能をほとんど予測せず、性能を分けるのは速い検査器と、現実と照らし合わせる意味的な検査である。TLA+が選ばれるのは、LLMがTLA+を上手に書けるからではない（まだ書けない）。仕様そのものを検査するTLC・Apalacheと、実装と照合するトレース検証という二つの機械検査が最も揃っているからであり、しかも後者はAIが書いた仕様が意図どおりかを確かめる手段そのものでもある。その結果、「AIで生成しやすい」と「実装をテストできる」という二つの要求が一つの反復ループにまとまる。この構成では自作になる部分が仕様言語から計装とアダプタに移るので、投資すべき先は独自の記法ではなく、トレースの書式と計装の約束事になる。

次の一手は、代表的なコンポーネントを一つ選んだ小規模な実地比較である。状態を持つ部分はTLA+で、決定的な関数の部分はDafnyで、それぞれLLMに仕様を書かせ、トレース検証と差分テストで見つかった欠陥の数と、人が審査にかけた時間を測る。モデルの世代交代は速く、PutnamBenchのLean部門は2024年の1/672から2026年には複数のシステムが672/672に達した（[PutnamBench results](https://github.com/trishullab/PutnamBench/blob/main/docs/results.json)）。1年半以上前のC3の数字は判断材料として古いので、言語の比較は公開ベンチマークに頼り切らず、自社の題材で測り直すのが確実である。
