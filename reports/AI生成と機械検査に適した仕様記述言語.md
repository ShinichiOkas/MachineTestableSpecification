# 対象の振る舞いが仕様言語の選択を分ける

既存の仕様記述言語を一次資料で照合し直すと、AIでの生成しやすさ、機械検査、汎用的な記述力と仕様向きの要素、実装をテストする手段、産業実績のすべてで他を上回る言語は**一つに定まらない**。最終候補の9言語（TLA+、Quint、VDM、B/Event-B、Alloy 6、Dafny、Lean 4、Promela/SPIN、P）のうち、LLMの学習量と生成性能ではTLA+・Dafny・Lean 4の間に決定的な差がなく、三者を同じ課題で比べた唯一のベンチマークでは証明断片の生成の正答率が**約12〜16%**の範囲に収まり、しかもどの言語でも「検査器を通る」ことと「意図どおりである」ことの間に大きな隔たりがある。差がはっきり出るのは、状態・非決定性・時相といった仕様向きの要素を言語の中核に持つか（C2）、実装との突き合わせがどの型の振る舞いで実証済みか（C5）、国内実績（C6）の三点である。テストしたい実装が状態・並行・分散・時相を中心とするなら、ユーザーが挙げた要素をすべて言語として持ち、トレース検証とテスト生成で実装との食い違いを見つけた査読済み事例（Microsoft CCF、MongoDB）を持つ**TLA+**が最も筋がよい。ただし照合の道具は研究試作の段階にあり、AWSは設計どおりに実装されているかは「分からない」と自ら書き、学習コストは最も高く、国内の公開事例は講演資料と企業ブログにとどまる。入出力が決定的な関数や業務規則を大量の差分テストで確かめることが中心なら、実行可能なモデルを本番のリリース条件にまで組み込んだ**Lean 4**（AWS Cedar）か**Dafny**（AWSの認可エンジン）が上に来る。国内の前例を最重視するなら、仕様を実装のテストオラクルとして使い定量的な成果を公表した**VDM++**（FeliCa）が残るが、LLMの学習コーパスに言語ラベルがなく、生成性能の定量評価も存在しない。したがってユーザーが決めるべきことは、テスト対象の主な振る舞いの型と、国内前例とLLMの証拠のどちらを重んじるかであり、一つの言語に統一することを優先するなら、仕様向き要素を一つも欠かさないTLA+が最も無理の少ない選択になる。

## 汎用性と仕様向き要素の二条件で、候補は9言語に絞られる

最初のふるいには、ユーザーが言語そのものに求めた二つの条件を使った。記述対象を特定の実装言語・領域・側面に縛らないこと（C1）と、仕様向きの要素をライブラリの約束事ではなく言語定義として持つこと（C2）である。調査した約80の言語・記法のうち、この二条件で外れた系統とその理由を下表にまとめる。

| 系統 | 主な言語 | 外れた主な理由 |
|---|---|---|
| 実装言語への注釈型 | ACSL/Frama-C、JML、SPARK、Eiffel、Verus、Prusti、Creusot、Kani、Liquid Haskell、Stainless、Gobra/Nagini、VeriFast | 仕様が単一のホスト言語の型とメモリモデルに縛られ、別言語の実装やシステム全体を対象にできない |
| 中間検証言語 | Boogie、Viper、Why3/WhyML | 検証器を作るための層。Why3は単独でも書けるが、自然言語から仕様・実装・証明を書かせると修復後も最大約10%で、別言語の実装を検査した事例がない |
| 主流言語＋契約・PBTライブラリ | icontract、deal、CrossHair、Hypothesis、fast-check、jqwik | ユーザーが退けた「汎用言語＋ライブラリ」そのもの |
| 汎用関数型言語＋QuickCheck | Haskell、OCaml、Erlang | 実装テストの実績は最強級だが、一般のプログラミング言語でありPythonと同じ批判が当たる |
| 並行・実時間に特化したモデル検査 | SMV/NuSMV/nuXmv、UPPAAL、CSPm/FDR4、mCRL2、ペトリネット | データの抽象が弱いか対象が限られ、LLMの定量評価がほぼない。nuXmv・FDR4・UPPAALは商用利用に別ライセンスが要る |
| 時相論理 | LTL、CTL、MTL、STL | 性質を書く専用の言語で、システム自体は書けない |
| 汎用だが証拠か普及が不足 | Maude、FizzBee、CafeOBJ、CASL、Z、ASMETA | 保守が続くものもあるが、LLMの定量評価と産業事例が乏しい |
| 論理・制約・問合せ | SMT-LIB、TPTP、Prolog、Datalog/CodeQL、ASP、MiniZinc、K | ソルバーの交換形式か特定領域向け。PrologとKは汎用だが、集合や量化子を仕様として書く慣用がない |
| Lean以外の証明支援系 | Rocq、Isabelle/HOL、Agda、Idris 2、F*、ACL2、PVS、HOL4 | 産業実績はあるが、ソフトウェア仕様を書く課題でのLLM評価が乏しく、時相を言語として持たず、学習コストが高い |
| 標準モデリング言語 | SysML v2/KerML、UML+OCL、AADL+AGREE、SCXML、Simulink/Stateflow、Modelica、BPMN、DMN | 制御・物理・業務プロセスなど扱う側面が限られるか、UMLのモデルに縛られる |
| 半形式・テスト記述 | EARS、Gherkin、FRETish、Attempto CE、TTCN-3、Robot Framework | 形式的な意味論がない、例しか書けない、時相の性質しか書けない、またはシステムではなくテストを記述する |
| インタフェース・データ記述 | OpenAPI、AsyncAPI、TypeSpec、Smithy、CUE、ASN.1、JSON Schema | データの形と境界は書けるが、入出力の関係や状態遷移は書けない |
| AI時代の仕様駆動開発 | Kiro、GitHub Spec Kit、Tessl、OpenSpec | 仕様はMarkdownと構造化された自然言語で、形式化は道具の内部に隠れる |

除外の根拠は系統ごとに確かめた。JML・SPARK・VerusはそれぞれJava・Ada・Rustの関数に付ける注釈で（[OpenJML](https://www.openjml.org/documentation/checks.shtml)、[SPARK RM](https://docs.adacore.com/spark2014-docs/html/lrm/introduction.html)、[MSR Verus](https://www.microsoft.com/en-us/research/project/practical-system-verification/)）、LLMがACSL注釈の96〜98%を通したという報告も、既存のCコードに注釈を付ける課題での値である（[AutoACSL, arXiv 2606.20969](https://arxiv.org/abs/2606.20969)）。Why3は自然言語から仕様・実装・証明を書かせる多ツール比較で、修復後も最大**10.39%**にとどまった（[VerifyThisBench, arXiv 2505.19271](https://arxiv.org/pdf/2505.19271v2)）。モデル検査系ではライセンスも壁になり、nuXmvは非商用・学術目的に限られ（[nuXmv licence](https://nuxmv.fbk.eu/license.html)）、FDR4は学術の教育・研究以外は有償で（[FDR4](https://cocotec.io/fdr/)）、UPPAALも学術機関の非商用以外は商用ライセンスが要る（[UPPAAL downloads](https://uppaal.org/downloads/)）。保守の停滞を理由にした除外は慎重に扱う必要がある。Maudeは2026年10月にも版を出し（[Maude NEWS](https://raw.githubusercontent.com/maude-lang/Maude/master/NEWS)）、CafeOBJも2024年11月に1.6.2を出し（[CafeOBJ](https://github.com/CafeOBJ/cafeobj)）、ZはCZTこそ2024年11月で止まったがProBが扱い続けている（[CZT](https://github.com/community-z-users/czt)、[ProB2-UI](https://github.com/hhu-stups/prob2_ui)）。これらを外す理由は保守ではなく、LLMの定量評価と産業事例の乏しさにある。OCLを外す理由も生成性能ではない。GPT-5はPathOCLの115仕様のうち80〜91件（70〜79%）を正しく書いており（[ESEM 2026](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.48/LIPIcs.ESEM.2026.48.pdf)）、問題はUMLのクラスモデルに縛られること（C1）である。

AI時代の仕様駆動開発ツールは2026年に一段進んだ。Kiroは要求をLLMで形式論理に変換し、SMTソルバーで矛盾・曖昧さ・欠落を検査する機能を2026年5月に加え（[Kiro blog](https://kiro.dev/blog/deep-spec-analysis/)）、EARS形式の受け入れ基準から性質を抜き出してPBTも回す。ただし公式文書自身が「すべての要求がきれいに性質へ対応するわけではない」「正しさの証拠であって証明ではない」と書き（[Kiro docs](https://kiro.dev/docs/specs/correctness/)）、形式化は道具の内部に隠れていて、ユーザーが読み書きする仕様言語にはならない。OpenAPIはSchemathesisで16対象中14対象から755件の不具合を見つけたが（[Schemathesis, ICSE 2022 Companion](https://arxiv.org/abs/2112.10328)）、検査できるのはインタフェースの表面である。

残った9言語の仕様向き要素を下表に比べる。評価は本調査の判断である（◎言語の中核に持つ、○持つが制約がある、△符号化や外部の仕組みが要る、×持たない）。

| 要素 | TLA+ | Quint | VDM++ | B/Event-B | Alloy 6 | Dafny | Lean 4 | Promela | P |
|---|---|---|---|---|---|---|---|---|---|
| 宣言的な記述 | ◎ | ○ | ○ | ◎ | ◎ | ○ | ◎ | △ | △ |
| 抽象化・非決定性 | ◎ | ◎ | ○ | ◎ | ◎ | ○ | △ | ○ | ○ |
| 契約・不変条件 | ○ | ○ | ◎ | ◎ | ○ | ◎ | ○ | △ | ○ |
| 量化子・集合・関係 | ◎ | ○ | ○ | ◎ | ◎ | ○ | ◎ | × | △ |
| 状態遷移 | ◎ | ◎ | ○ | ◎ | ◎ | ○ | △ | ◎ | ◎ |
| 時相的な性質・公平性 | ◎ | ○ | × | △ | ◎ | △ | △ | ◎ | ○ |

表の差は二つの方向に分かれる。第一に、ユーザーが挙げた要素をすべて言語として持つのは**TLA+だけ**である。TLA+はZF集合論と行動の時相論理の上に、集合・関数・列、量化子、CHOOSE、非決定的な次状態関係、含意としての詳細化、弱・強公平性を持つ（[TLA+ High-Level View](https://lamport.azurewebsites.net/tla/high-level-view.html)）。プロトコル専用でもなく、Azure Cosmos DBは5つの整合性レベルの厳密な定義をTLA+仕様に委ねている（[Microsoft Learn](https://learn.microsoft.com/en-us/azure/cosmos-db/consistency-levels)）。Hackettらはサービスの内部を表さない約390行のクライアント視点の仕様で10個の活性と14個の安全性を検査し、強整合性が原子的なレジスタを詳細化することも確かめた。作成には2人月かかった（[Hackett et al., arXiv 2210.13661](https://arxiv.org/html/2210.13661)）。弱点は契約で、事前・事後条件の専用構文はなく、行動の実行条件と変数の前後関係（`x`と`x'`）として書く。Quintは同じTLAの意味論を型付きのプログラマ向け構文で包んだ言語だが（[Quint README](https://raw.githubusercontent.com/quint-co/quint/HEAD/quint/README.md)）、公平性や詳細化をどこまで扱えるかは本調査で確認していない。Alloy 6も可変のシグネチャと過去演算子付きのLTLを持つが、解析はスコープで有界で（時間はnuXmvで非有界にできてもデータは有界のまま）、仕様は実行できない（[Alloy 6](https://github.com/AlloyTools/alloytools.github.io/blob/master/alloy6.md)）。AWSは2011年頃にAlloyを試し、入れ子のレコードを含む動的な列のような豊かなデータ構造を表せないとしてTLA+を選んでいる（[Newcombe et al. 2014 著者版](https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf)）。

第二に、契約を言語の中核に持つ言語は時相を持たない。VDMは集合・列・写像という抽象型、データ型の不変条件、事前・事後条件による暗黙的な定義を持ち、VDM++で並行性を直接書き、VDM-RTで実時間を扱うが（[Overture: VDM](https://github.com/overturetool/overturetool.github.io/blob/master/method/index.md)、[VDMJ](https://github.com/nickbattle/vdmj)）、時相論理は言語に含まれない（一般的な理解で、一次資料では確認していない）。Event-Bは集合論・詳細化・証明が中核で、活性を扱うには追加の証明規則が要る（[awesome-event-b](https://github.com/eventb-rossi/awesome-event-b)）。Dafnyは事前・事後条件、フレーム、停止性、ゴースト状態、集合と列、量化子を持つが、Microsoft Researchは「命令型で逐次的」な言語と説明し（[MSR Dafny](https://www.microsoft.com/en-us/research/project/dafny-a-language-and-program-verifier-for-functional-correctness/)）、分散システムの活性はIronFleetのように「TLAをDafnyに埋め込んで」書いた（[IronFleet](https://www.microsoft.com/en-us/research/wp-content/uploads/2015/10/ironfleet.pdf)）。Lean 4は依存型で何でも書けるが、状態遷移と時相は言語の機能ではない。この「埋め込み」は、ユーザーがPythonと自作ライブラリについて退けた「約束事による仕様」と同じ構造を、仕様の層に持ち込む。逆の端にいるPromelaとPは、状態遷移と時相には強いが宣言的なデータの記述に弱い。Promelaは並行プロセスとチャネルの言語で、集合・写像・量化子を持たない（[spinroot](https://spinroot.com/spin/whatispin.html)）。Pは通信する状態機械としてシステムを書き、仕様を大域モニタとして書く操作的な言語である（[What is P?](https://p-org.github.io/P/whatisP/)）。

## LLMの証拠は、TLA+・Dafny・Leanを数ポイントの差でしか分けない

「LLMが多く学習している一般的な仕様言語」は、絶対量としてはどこにも存在しない。2026年12月5日時点のGitHub検索で、主要言語がPythonのリポジトリは約3,722万件あるのに対し、TLA+は**1,605件**（約2万3千分の1）、Isabelleは1,543件、Alloyは1,384件、Dafnyは**821件**、Promelaは708件、Quintは52件しかない（[GitHub search API](https://api.github.com/search/repositories?q=language:TLA)）。形式言語の中でTLA+が上位とも言えず、証明支援系ではLeanが29,055件、Rocq/Coqが8,995件、Agdaが3,422件、Idrisが2,520件とTLA+を上回る。Leanは2026年の新規リポジトリが12月5日までに21,580件と前年の約7.4倍に急増したが、本調査で2026年作成の300件の説明文を分類すると数学のみが110件、ソフトウェアのみが40件で、AIエージェントが生成したとみられる形式化が多かった（[GitHub search API](https://api.github.com/search/repositories?q=language:Lean)）。人が書いたソフトウェア仕様のコーパスが増えたことを意味しない。

学習コーパスでの扱いは言語ラベルで決まる。The Stack v2はTLA+、Dafny、Alloy、Promela、Lean、Isabelleにラベルを付けて収録しているが、VDM・Event-B・B・Z・ASMのラベルはない（[the-stack-v2 language_labels.csv](https://github.com/bigcode-project/the-stack-v2/blob/main/pull_requests_and_issues/language_labels.csv)）。GitHubの言語判定器LinguistにもVDM・Event-B・Zの項目はなく、Quintは2026年6月のv9.6.0で登録された（[Linguist languages.yml](https://github.com/github-linguist/linguist/blob/main/lib/linguist/languages.yml)、[github-linguist 9.6.0](https://rubygems.org/gems/github-linguist/versions/9.6.0)）。古典的Bは2026年1月に登録されたが、登録を提案した本人が「学術的すぎるか企業的すぎるので公開リポジトリにはほとんど置かれない」と書いている（[Linguist PR #7651](https://github.com/github-linguist/linguist/pull/7651)）。VDMとEvent-Bは、LLMの学習データの面で構造的に不利である。

| 言語 | GitHubリポジトリ数 | Stack v2のラベル | 主な実測値（課題が異なるため横比較は不可） |
|---|---|---|---|
| Lean 4 | 29,055（2026年新規21,580、数学とAI生成が中心） | 有 | 関数仕様の健全かつ完全な生成52.3%（証明は4.9%）。参照仕様との同値証明はfew-shotで最大1.24%、エージェントで41.6% |
| TLA+ | 1,605 | 有 | 自然言語→仕様の最良単一モデルで16〜38%（採点方式で変わる）。新世代11モデル平均で実システムのトレース適合約46% |
| Alloy 6 | 1,384 | 有 | 欠陥仕様の修復はGPT-4oで38件中63〜74%、357件中49〜56%（2024年世代） |
| Dafny | 821 | 有 | 仕様→コード＋証明は単一モデル最高67.5%（9モデル合併で82.2%）。自然言語→仕様＋実装＋証明は修復後でも最大11.04% |
| Promela | 708 | 有 | GPT-4oによる反例誘導の修復で68.1%（国内の研究） |
| Quint | 52 | 無（Linguistは2026年6月に登録） | 公開ベンチマークなし |
| Event-B | 言語として未登録（RodinはXMLで保存） | 無 | GPT-5エージェントで要求充足率0.94（ツール込みの最良ベースラインは0.76） |
| VDM | 言語として未登録 | 無 | 定量評価なし。LLMにVDM++を書かせる試行と、VDM仕様からLLMで実装を生成する研究がある |
| P | 言語として未登録 | 無 | 公開された評価なし |

同じ課題で言語を比べた研究は少なく、比べ方を揃えると差は縮む。TLA+・Dafny・Leanを同じ課題群で評価した唯一のベンチマークFM-benchでは、証明断片の生成の平均正答率がACSL 34.92%、**Dafny 15.97%、TLA+ 12.20%、Lean 11.99%**、Coq 6.15%で、上位三者の差は4ポイントに収まる。評価集合はDafny 43証明、TLA+ 57証明と小さく、著者はACSLとDafnyの優位をC・C#・Javaに近い構文で説明している（[Cao et al., ACL 2025](https://aclanthology.org/2025.acl-long.1310.pdf)）。Dafnyの高い成功率として広く引かれる「82.2%」は、仕様が与えられた課題でコードと証明を書く課題について、9モデルのうち一つでも解けた割合（合併）である。単一モデルの最高はDafny **67.5%**（Claude Opus 4.1）、Verus 30.9%、Lean 17.9%（いずれもGPT-5）だった（[Bursuc et al., arXiv 2509.22908](https://arxiv.org/pdf/2509.22908)）。課題を揃えたAlgoVeriの著者は、この種の数字を「初歩的な課題が多いために水増しされている」と批判する。その77アルゴリズムではGemini-3 FlashがDafny 40.3%、Verus 24.7%、Lean 7.8%だったが、GPT-5.3 CodexではVerusとLeanが11.69%で並び、順位はモデルで入れ替わる（[AlgoVeri, ICML 2026](https://proceedings.mlr.press/v306/zhao26bm.html)）。意図から仕様を書く工程まで含めると、Dafnyの優位は消える。自然言語から仕様・実装・証明を書かせたVerifyThisBenchで、Dafnyは修復後でも最大11.04%で、Verusの21.43%を下回った（[VerifyThisBench](https://arxiv.org/pdf/2505.19271v2)）。

TLA+の生成性能は、採点方式を揃えて読むと、しばしば引かれる「一発で9〜28%」より高い。Bisharatらの30モデル評価の概要にある「最高8.6%」はオープンモデル25個を合算した値で、単一モデルではGPT-5がfew-shotで**26.9%**（26課題中7件）、DeepSeek-R1 8Bが段階的プロンプトで53.8%だった。ただし他のプロンプト戦略でのTLC失敗の97〜99%は実行環境側の失敗で、この論文は根拠として弱い（[Bisharat et al., ICSOFT 2026](https://arxiv.org/html/2606.05792)）。TLC実行で採点するTLA+-Benchでは、最良のClaude Opus 4.5が16%、インタフェース名を与えると26%で、GPT-5は4%、オープンモデルは最大1%だった。失敗の7割以上はTLCの設定ファイルでの名前の束縛ミスである（[TLA+-Bench, arXiv 2607.23425](https://arxiv.org/html/2607.23425)）。識別子を改名して暗記の影響を探ったALIASでは、Claude Opus 4.8の正答率が名前一致の採点で28.3%から18.2%に下がった。しかし振る舞いで採点すると38.4%から35.3%で差は有意でなく、著者は下落の大半を採点方式に帰している（[ALIAS, arXiv 2610.29767](https://arxiv.org/html/2610.29767)）。構文も「解決済み」とまでは言えず、TLA+-Benchの構文合格は最前線モデルで63〜89%で、SysMoBenchの論文本文も「LLMは構文エラーを常に持ち込む」と書く（[SysMoBench, arXiv 2509.23130](https://arxiv.org/html/2509.23130)）。一方でエージェントによる反復は急速に効いている。SysMoBenchの著者らが新世代の11モデルで再実行した結果は、構文がほぼ満点、実システムのトレースとの適合が平均約46%、不変条件が約41%で、同じグループのエージェントSpeculaは現行の課題で両方とも満点を取るという（[SIGOPS blog, 2026年5月](https://www.sigops.org/2026/can-llms-model-real-world-systems-in-tla/)）。Speculaは48のOSSから249件のバグを見つけたとも報告している（[Specula, arXiv 2607.25333](https://arxiv.org/abs/2607.25333)）。

他の候補の証拠は一段薄い。Leanは関数単位の仕様を書く課題の実測が最も多く、VERINAではo3が健全かつ完全な仕様を52.3%書いた一方で、証明は4.9%にとどまった（判定はテストと性質テストで、形式証明ではない）（[VERINA, arXiv 2505.23135](https://arxiv.org/abs/2505.23135)）。CLEVERではfew-shotの仕様の71〜87%がコンパイルできても、参照仕様との同値を証明できたのは最大1.24%、コンパイラを回すClaude Codeで41.6%だった。同値証明そのものが難所なので、これは意図どおりの割合の下限である（[CLEVER leaderboard](https://github.com/trishullab/clever/blob/main/docs/leaderboard.html)）。Event-Bでは要求からモデルを合成するGPT-5エージェントの要求充足率が0.94だったが、比較したベースライン（自動証明器付きのLLM、Cursor、PAT-Agent）もすでに0.69〜0.76に達しており、エージェントの上積みは最良ベースライン比で約18ポイント、所要時間は1システムあたり平均約74分だった（[Event-B Agent, FSE 2026](https://arxiv.org/abs/2605.17475)）。古典的Bでは、ChatGPTは学生が正しい形式仕様を書く力を有意に改善しなかった（[arXiv 2502.07789](https://arxiv.org/abs/2502.07789)）。Alloyの修復率はGPT-4oで38件中63〜74%、357件の部分集合では49〜56%で、いずれも2024年世代の値である（[Alhanahnah et al., EMSE 2025](https://arxiv.org/abs/2404.11050)）。実システムをAlloyで書かせた結果がほぼ全滅だったという報告は1システム・4モデル・各3回の予備評価で、同じSpinlockではTLA+が全モデルで構文と実行時検査を通り、トレース適合は80〜100%だった（[SysMoBench](https://arxiv.org/html/2509.23130)）。VDMには生成性能の定量評価がない。日立の研究グループは、LLMに書かせたVDM++には軽微な構文誤りがあったが、その仕様の検証で仕様の抜けを見つけたと報告し（[情報処理学会SES 2024](https://ipsj.ixsq.nii.ac.jp/records/239279)）、Aichernig & HavelundはNASAのSAFERのVDM仕様からLLMにPythonを書かせ、PBTと、独立に生成した2実装の相互監視で検査した（[Aichernig & Havelund 2025](https://doi.org/10.1007/978-3-032-01377-4_1)）。Promelaでは、GPT-4oに反例を返してモデルを直させると68.1%が検証を通った（欠陥箇所を正確に特定できた場合は88.9%）（[情報処理学会SES 2025](https://ipsj.ixsq.nii.ac.jp/records/2004379)）。QuintとPには生成支援の道具（Quint LLM Kit、PeasyAI）はあるが、公開された評価はない。

これらの数字を言語の優劣として読む前に、**検査を通ることと意図どおりであることは別物**だと押さえる必要がある。TLA+-Benchの著者は素の正答率が実力を約2.5倍過大に見せると見積もり、300出力のうちミューテーション検査まで通ったのは5件だった（[TLA+-Bench](https://arxiv.org/html/2607.23425)）。検証器に導かれた修復でGPT-4oのTLC合格は100件中20件から88件に増えたが、その88件のうち87件では生成された設定ファイルが不変条件を検査していなかった（[arXiv 2612.04376](https://arxiv.org/abs/2612.04376)）。AlgoVeriではDafnyの検証合格から意味的な正解へ約15ポイント落ち、`assume`でごまかす出力もあった（[AlgoVeri](https://proceedings.mlr.press/v306/zhao26bm.html)）。人が書いた形式化も例外ではなく、ProofNetのLean 4移植の31.8%に誤りがあった（[Poiroux et al., arXiv 2406.07222](https://arxiv.org/pdf/2406.07222)）。

何が生成のしやすさを決めるかについては、学習量と主流言語への構文の近さを挙げる著者が多い。SysMoBenchの著者はAlloyとPATの弱さを「TLA+よりずっと普及していない」ことに帰している。一方、数学に偏ったLeanがソフトウェア検証で最下位になる例は、量よりも用途の合った学習データが効くことを示す。実行可能なJavaScriptをTLA+の遷移関係の形で書かせた事例研究では、TLCまで通ったTLA+仕様が4本中1本だったのに対しJavaScriptは4本すべてで、著者は「契約の形が最も効き、次にプロンプト、言語は効かない」と結論した。ただし単著で、著者はそのパターンの考案者である（[JS-SAM, arXiv 2607.13092](https://arxiv.org/html/2607.13092)）。ユーザーが退けた自作の内部DSLについては、GPT-4oが低頻度のAPI呼び出しを38.58%しか正しく書けないという結果がその判断を支える（[Jain et al., arXiv 2407.09726](https://arxiv.org/abs/2407.09726)）。広く使われるPython製の制約モデリングライブラリCPMpyがMiniZincを上回った例（[CP-Bench, arXiv 2506.06052](https://arxiv.org/abs/2506.06052)）は普及した既製ライブラリの話で、自作のものには当てはまらない。結局、C3は最終候補の中でTLA+・Dafny・Leanを○、他を△とする以上の差を付けられない。効果が大きいのは言語の選択よりも、検査器との反復と、意味の誤りを暴く検査（ミューテーション、トレース適合、実装との差分）の設計である。

## 実装との突き合わせは、関数では本番運用、システムでは研究段階にある

実装を仕様でテストする方法は、言語によらず二つの型に分かれ、成熟度がはっきり違う。

### 決定的な関数は、実行可能なモデルとの差分テストで本番まで来ている

AWSの認可言語Cedarは、Leanで書いた読みやすいモデルとRustの本番実装に同じランダム入力を毎晩数百万件流して結果を比べ、**モデル・証明・差分テストが最新でなければリリースしない**（[AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development)）。Leanモデルは1,673行でRust実装の24,915行よりずっと小さく、1入力の評価は約5µsでRust（約7µs）より速い。Cedarのチームはもともと同じ方式をDafnyで回していたが、小さな変更やZ3の更新で証明がタイムアウトする脆さと、Javaへコンパイルしたモデルが1件あたり3,325〜3,410µsかかる遅さを理由にLeanへ移った（[POPL 2024 SRCポスター](https://bhaktishh.github.io/papers/popl-24-src-poster.pdf)）。テストの限界も記録されており、Cedarの論文は差分テストとPBTが見逃したバグ9件を挙げ、検証器が停止しない不具合は停止性の証明でしか見つからなかった（[How We Built Cedar, arXiv 2407.01688](https://arxiv.org/pdf/2407.01688)）。

AWSは毎秒約10億回呼ばれる認可エンジンを4年かけてDafnyで作り直し、読みやすいJavaへコンパイルし、本番の約10^15件のサンプルで旧エンジンとの差分テストとシャドーテストを行ったうえで、2024年に問題なく置き換えた（[Amazon, ICSE 2025](https://cdn.amazon.science/bb/40/22ac44f84f6d8eb625ac9666a00f/formally-verified-cloud-scale-authorization.pdf)）。ここではDafnyのコードそのものが本番のエンジンで、比較の相手は旧エンジンだった。仕様とは別に書かれた実装を参照モデルで検査する構成とは型が違う。Dafnyは検証器の反例からテストを作る実験的な`dafny generate-tests`を持ち（[Dafny Reference Manual](https://dafny.org/dafny/DafnyRef/DafnyRef)）、`{:test}`メソッドからRustの`#[test]`を生成できる（[Dafny release notes](https://raw.githubusercontent.com/dafny-lang/dafny/master/RELEASE_NOTES.md)）。

この型の最も古い大規模な前例は日本にある。FeliCaネットワークスはモバイルFeliCaのICチップ開発（2004〜2006年）で、社内のテストスクリプト言語一つで、VDMToolsで動かすVDM++仕様とC++実装の両方を駆動し、仕様に起因する欠陥の比率を従来の約40%から**18.5%**に下げた（[IPA 2013年1月報告書 HS01](https://www.ipa.go.jp/archive/digital/iot-en-ci/keishikisyuho/hjuojm000000m6wx-att/000026875.pdf)）。続くプロジェクト（2008〜2012年）では、VDM++の事前・事後条件から同値類と境界値を抜き出してテストを作り、仕様と実装の両方に流した（同報告書 HS02）。さらにVDM++仕様を、約1.8×10^19通りの入力空間を持つ乱択テストの内部状態生成器と期待値生成器に再利用した（[IPA 2013年度版 Part III B-8](https://www.ipa.go.jp/archive/files/000039241.pdf)）。Woodcockらの調査によれば、3年3か月・50〜60人の開発で677ページのVDM++外部仕様（コメント込み約100KLOC、うち約60KLOCがVDM++のテストケース）を書き、要求と仕様の欠陥440件のうち**278件をVDM++で見つけ**（レビューで162件、インタプリタでのテスト実行で116件）、ファームウェアは数百万個のチップで出荷された（[Woodcock et al. 2009 著者稿](https://homepage.divms.uiowa.edu/~tinelli/classes/181/Fall20/Papers/Wood09.pdf)）。今日のVDMJもインタプリタ、組合せテスト生成、JUnit連携を持ち（[VDMJ](https://github.com/nickbattle/vdmj)）、VDM-VSCodeは証明責務に対する反例探索とJavaコード生成を備える（[VDM-VSCode](https://github.com/overturetool/vdm-vscode)）。

言語を問わない例もある。VolvoのAUTOSAR仕様3,000ページ超をErlangのQuickCheckモデルにした事例では、複数ベンダーの実装から200件を超える問題が出た（[Arts et al., ICSTW 2015](https://research.chalmers.se/en/publication/219899)）。Agdaで書いたCardanoの台帳仕様もHaskellへコンパイルして本番実装の適合性テストに組み込まれ、形式化の負担は約1万行対約20万行で「ごくわずか」とされている（[FMBC 2024](https://drops.dagstuhl.de/storage/01oasics/oasics-vol118-fmbc2024/OASIcs.FMBC.2024.2/OASIcs.FMBC.2024.2.pdf)）。この論文に仕様と実装が乖離したという報告はなく、注意点として挙がっているのは本番のデータ構造が仕様と異なる場合の変換の手間だけである。

### 状態を持つシステムは、トレース検証とテスト生成で食い違いを見つけるが、道具は試作段階

状態遷移を中心とするシステムでは、実装の実行記録が仕様の許す振る舞いかを調べるトレース検証と、仕様の振る舞いからテストを生成する方式が使われる。Cirstea・Kuppe・Loillier・Merzは、Javaの計装API、トレースと仕様を結ぶTLA+の演算子、TLCを走らせるスクリプトでトレース検証を制約付きのモデル検査に帰着させ、選んだ変数の更新だけを記録すればよいとした。2相コミット、KVストア、EWD998、Raftの2実装、CCFに適用して**すべてで仕様と実装の食い違いが見つかった**が、その中には実装の誤りだけでなく、仕様が厳しすぎた例や原子性の粒度の不一致も含まれる（[Cirstea et al., SEFM 2024](https://arxiv.org/abs/2404.16075)）。MicrosoftのCCFでは、モデル検査・シミュレーション・トレース検証の組み合わせで合意プロトコルのバグ**6件（安全性5、活性1）**を本番への影響前に見つけた。6件すべてがトレース検証によるものではないが、トレース検証で重大な安全性バグを捉えたことが追加投資につながった。約400行のトレース仕様はCIに組み込まれたが、導入時にはトレース仕様に88件、合意仕様に107件の変更が要った（[Howard et al., NSDI 2025](https://www.usenix.org/system/files/nsdi25-howard.pdf)）。

MongoDBの事例は成否の分かれ目を示す。Realm Syncの操作変換アルゴリズムでは、TLA+仕様の全振る舞いから3クライアント・3要素の条件で4,913件のC++単体テストを生成し、配列の合併規則の86分岐すべてを網羅した（手書きテストは21%、AFLのファジングは92%）。工数は1人1か月だったが、実際に見つかったバグはC++を写したTLA+のモデル検査によるもので、生成テストによるものではない。一方、既存のC++サーバのトレースを高水準の仕様と照合する試みは2人で10週間かけた後に打ち切られ、著者は実装と仕様の対応が近くなかったことを原因に挙げた（[Davis et al., PVLDB 2020](https://www.vldb.org/pvldb/vol13/p1346-davis.pdf)）。著者のDavisは2025年にも、適合性検査は「TLA+が主流になる前に解決すべき深刻な問題」で、道具はまだ研究の試作段階だと書いている（[MongoDB engineering blog](https://www.mongodb.com/company/blog/engineering/conformance-checking-at-mongodb-testing-our-code-matches-our-tla-specs)）。

AWSはこの型でTLA+を使っていない。2014年の論文は「実行コードが検証済みの設計を正しく実装しているとどうして分かるのか。答えは、分からない、である」と書く（[Newcombe et al. 2014 著者版](https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf)）。AWSでログによる適合性検査を担うのは**P**のPObserveで、追加の計装なしに、構造化されたサービスログを利用者の書くパーサで読み、Pの仕様モニタと照合する。効果の数値は公開されていない（[PObserve docs](https://p-org.github.io/P/advanced/pobserve/pobserve/)）。QuintにはRust実装へ仕様由来のシナリオを再生するQuint Connectがあり、crates.ioでの累計ダウンロードは15万件を超えるが、その大半は直近90日に集中し、事例はベンダー自身のものである（[quint-connect](https://raw.githubusercontent.com/quint-co/quint-connect/HEAD/connect/README.md)、[crates.io](https://crates.io/api/v1/crates/quint-connect)）。

国内では、北陸先端大がデンソー・ルネサスと組んだOSEK OSの検証で、約2,800行のPromela設計モデルから786の環境を81.4秒で生成し、モデルの期待値をオラクルにした**742,748件**のテストを約3か月かけてシミュレータで実行した（[IPA 2015年度版 15-B-13](https://www.ipa.go.jp/archive/files/000049411.pdf)）。スクウェア・エニックスはファイナルファンタジーXV ポケットエディションのサーバで、TLA+で確かめた性質を実装に対してもテストしたが、効果の数値は公表していない（[AWS Summit Tokyo 2018](https://d1.awsstatic.com/events/jp/2018/summit/tokyo/customer/37.pdf)）。国内でトレース検証を本番やテストのログに適用した事例は見つからなかった。B/Event-Bは証明したモデルからC・Ada・Rustなどのコードを生成して作り方で正しさを保証する路線が主で（[Linguist PR #7651](https://github.com/github-linguist/linguist/pull/7651)）、ProBがMC/DCテスト生成とトレース再生を持つものの（[ProB2-UI release history](https://github.com/hhu-stups/prob2_ui/blob/master/doc/prob2ui_release_history.md)）、独立に書かれた実装をテストした事例は見つからなかった。Alloyの実装テスト研究（TestEra、Korat）はおおむね2015年以前のものである（[Alloy case studies](https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/case-studies.md)）。

### 実装のテストは、AIが書いた仕様の検査も兼ねる

どちらの型でも、実装との突き合わせは仕様そのものの誤りを暴く。AWSの認可エンジンでは、実験室の差分テストで仕様と旧エンジンの食い違い13件、シャドーテストで仕様の不正確さによる不一致7件が見つかり、道具や証明の問題は見つからなかった（[Amazon, ICSE 2025](https://cdn.amazon.science/bb/40/22ac44f84f6d8eb625ac9666a00f/formally-verified-cloud-scale-authorization.pdf)）。FeliCaでVDM++が見つけた278件も仕様側の欠陥だった。SysMoBenchはLLMの書いたTLA+を、構文と実行時検査に各0.15、実システムのトレースとの適合と専門家の不変条件に各0.35の重みで採点する（[SysMoBench README](https://github.com/specula-org/SysMoBench)）。つまり、実装をテストするスクリプトは、AIが書いた仕様が意図どおりかを確かめる最も強い仕組みでもある。どの言語を選んでも、実装の出来事や入出力を仕様に写すアダプタは案件ごとのコードとして書くことになり、MongoDBの例のとおり、労力と失敗はそこに集中する。この層は仕様言語ではなく普通のテストコードだが、トレースの書式や計装の約束事は自作になるので、小さく保つべきである。

## 産業実績は、海外と国内で順位が入れ替わる

### 海外ではTLA+が最も広く、B・Dafny・Leanは特定の組織か領域に集中する

AWSは2011年からTLA+を設計に使い、DynamoDBでは技術者一人が数週間で言語を習得して詳細な仕様を書いた（[Newcombe et al. 2014 著者版](https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf)）。MicrosoftはAzure Cosmos DBの仕様化で公開文書の誤り2件を見つけ、依存する別のAzureサービスで28日間続いた優先度の高い障害の原因の説明に役立て（[Hackett et al.](https://arxiv.org/html/2210.13661)）、CCFでは前述のとおり実装の誤りを見つけた。2023年4月にはAWS・Oracle・Microsoftを創設会員としてLinux Foundation傘下にTLA+ Foundationが発足し（[TechCrunch](https://techcrunch.com/2023/04/21/linux-foundation-launches-new-organization-to-maintain-tla/)）、ApalacheとTLAPSの開発も同財団のもとに移った（[Apalache README](https://raw.githubusercontent.com/apalache-mc/apalache/main/README.md)、[TLAPS README](https://raw.githubusercontent.com/tlaplus/tlapm/main/README.md)）。

Bは鉄道に強く、CLEARSYのSIL4対応プラットフォームは「数学的な証明で仕様への適合を保証し、単体テストと結合テストを省く」と述べる（[CSSP Handbook](https://github.com/CLEARSY/CSSP-Programming-Handbook)）。ただし鉄道規格EN 50716:2023の附属書は形式手法の例としてCSP、CCS、HOL、LOTOS、OBJ、時相論理、VDM、Z、B、モデル検査を並べており、規格そのものはBを他と区別しない（[EN 50716:2023](https://www.nek.no/wp-content/uploads/2025/03/nek-en-50716_2023_en_001.pdf)）。Dafnyの本番実績は前述の認可エンジンとAWS Encryption SDKでAWSに集中する（[aws-encryption-sdk-dafny](https://github.com/aws/aws-encryption-sdk-dafny)）。Leanの実績はCedar、AWS Clean Roomsに組み込まれた差分プライバシーのサンプラー（[SampCert, arXiv 2412.01671](https://arxiv.org/abs/2412.01671)）、MicrosoftのSymCryptのRust暗号コードの検証（[MSR blog](https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/)）と、いずれも2023年以降に集中する。PはAWSの主要製品のチームで設計の検討に使われている（[P case studies](https://p-org.github.io/P/casestudies/)）。Alloyの事例一覧は教育と研究が中心である（[Alloy case studies](https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/case-studies.md)）。

### 国内ではSPINとVDM++が定量的な事例を持ち、TLA+は現役だがブログが中心

日本に絞ると順位が入れ替わる。名前と数値の出る産業事例が最も厚いのは**Promela/SPIN**である。東芝は状態遷移表をPromelaに変換してSPINで検査し、プロジェクトあたりのテスト工程の費用を平均約30%減らした（[IPA 2013年度版 Part III B-10](https://www.ipa.go.jp/archive/files/000039241.pdf)）。富士通は通信制御の状態遷移表に適用して、基本設計で見つかるバグを約10%増やし、結合テストのバグを10〜20%、出荷後のバグを約50%減らした（[IPA 2015年度版 15-B-2](https://www.ipa.go.jp/archive/files/000049400.pdf)）。日立オートモティブシステムズは40万行を超える車載ソフトでC言語からPromelaへの半自動変換を数年にわたり実用し（[IEICE Trans. 2020](https://www.jstage.jst.go.jp/article/transinf/E103.D/8/E103.D_2019FOP0002/_article/-char/en)）、北陸先端大の青木利晃氏はFM 2026の招待講演で、10社を超える自動車会社との共同研究と二つの商用OSの検証を報告した（[FM 2026 ABZ](https://conf.researchr.org/details/fm-2026/fm-2026-abz-2026/21/Practical-Applications-of-Formal-Methods-to-Automotive-Systems-From-In-Vehicle-Syste)）。

**VDM++**には、前述のFeliCaのほか、SCSK（旧日本フィッツ）の証券バックオフィス製品TradeOne（2003〜2004年）（[IPA 2013年1月報告書 HS06](https://www.ipa.go.jp/archive/digital/iot-en-ci/keishikisyuho/hjuojm000000m6wx-att/000026875.pdf)）と、IPAが東京証券取引所の設計書で行った実験（300ページを254人時で記述し31件を指摘、うち21件が要修正）（[IPA 2012年4月報告書](https://www.ipa.go.jp/archive/files/000004620.pdf)）があり、定量的な事例が揃う。ただしいずれも2003〜2012年のもので、FeliCaが現在もVDM++を使っているかを示す2020年以降の資料はない。現在の活動は、SRAの小田朋宏氏によるViennaTalk（2026年12月も更新）（[ViennaTalk](https://github.com/tomooda/ViennaTalk)）、宮崎大学のVDM++からの境界値テスト自動生成BWDM（[CiNii](https://cir.nii.ac.jp/crid/1390589518735962112)）、2026年5月にNII（東京）で開かれた第24回Overture Workshop（[24th Overture Workshop](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/24th-overture-workshop.md)）など、研究と小さなコミュニティが中心である。Overtureの利用者一覧に載る小松製作所やSCSKなどの名前は、2014年のリポジトリ取り込み時から変わっていない（[Overture community](https://github.com/overturetool/overturetool.github.io/blob/master/community/index.md)）。

**B/Event-B**には、鉄道総研のB手法による信号装置の研究（2009〜2015年）（[CiNii](https://cir.nii.ac.jp/crid/1050564287859187072)）、NECがESMPRO/ServerManagerの仕様段階にEvent-Bを適用し、集合記法を状態遷移モデルの裏に隠してAlt-Ergoで自動証明率100%を得た事例（Atelier Bの証明器だけでは約21%）（[情報処理学会全国大会 2014](https://ipsj.ixsq.nii.ac.jp/record/104367/files/IPSJ-Z76-1B-4.pdf)）、東証の設計書でのIPA実験（3チーム）、JAXAとNIIによる自動運転車の安全アーキテクチャの詳細化（2023年）（[arXiv 2401.04875](https://arxiv.org/abs/2401.04875)）と、研究開発寄りの事例が続く。**TLA+**の国内事例は、スクウェア・エニックスの講演資料（2018年）、トレタ（2021年）（[note](https://note.com/hden/n/nf7098496da0f)）、NTTデータ（2025年）（[Zenn](https://zenn.dev/nttdata_tech/articles/8d1a28e41b1177)）、サイボウズの詳細化証明（2025年）（[Cybozu Inside Out](https://blog.cybozu.io/entry/2025/10/01/080000)）、Finatext（2026年）（[Zenn](https://zenn.dev/finatext/articles/52a31182887493)）と、形式言語の中で最も現在進行形だが、ほぼすべてが企業ブログで、査読論文や公的報告書はない。Dafny・Lean・Alloy・Pの国内産業事例は見つからず、Dafnyには大学の研究が一件あるだけだった。

国内の文脈として、定量的な事例報告の山は2010〜2015年のIPA/SECの事業にあり、IPAの形式手法の資料は現在アーカイブに移り、2026年の報告書の関心はSysML v2とMBSEに移っている（[IPA システムズエンジニアリング動向調査 2026](https://www.ipa.go.jp/digital/software-survey/systems_engineering/rqr7mi000000kvjb-att/systems_engineering_report2026.pdf)）。2026年5月に東京で開かれたFM 2026のIndustry Dayには日本企業の発表がなかった（[FM 2026 Industry Day](https://conf.researchr.org/track/fm-2026/fm-2026-industry-day)）。国内のLLMと形式仕様の研究も、日立のVDM++、長谷川・鵜林・鷲崎のPromela修復、SysML v2と、既存のコミュニティがある言語に向かっている。

### 検査器の信頼性と学習コストにも差がある

検査器の判定をLLMとの反復に使う以上、その誤判定は無視できない。TLA+ Foundationの助成によるファジング研究FuzzTLAは、TLA+の道具群に110件の問題を見つけた。うちApalacheが57件（誤判定17件）、TLCが26件（誤判定4件）で、誤判定は合計**22件**だった。ただし査読前の単著プレプリントで、著者はApalacheの共著者である（[FuzzTLA, arXiv 2612.06013](https://arxiv.org/html/2612.06013)）。ApalacheはCAV 2026でツール論文を出し（[Springer](https://link.springer.com/chapter/10.1007/978-3-032-32519-8_8)）、最新は2026年11月のv0.63.0である（[Apalache CHANGES](https://raw.githubusercontent.com/apalache-mc/apalache/main/CHANGES.md)）。TLCとApalacheは有限・有界のインスタンスしか検査しないので、無限の領域にわたる性質はTLAPSによる証明か標本による検査に頼る。他の言語では、VDMJは2026年12月にも更新されているが少数の開発者に支えられている。B/Event-BはProB 1.4.0（2026年9月）、Rodin 3.10、テキスト形式のRossiと道具が揃い、LeanはLean FROのもとで開発が続き、Quintは1.0未満の0.35.0である（[npm](https://registry.npmjs.org/@informalsystems%2Fquint)）。

学習コストはTLA+の最大の弱点とされるが、確かな数字は少ない。AWSの2014年の論文は、新人から上級の技術者までが2〜3週間で有用な結果を出したと報告する（[Newcombe et al. 2014 著者版](https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf)）。AWSの形式手法の利用を批判的に検証したWoodcock & Larsenの論文（Formal Aspects of Computing、2026年）は、概要でAWSの公開証拠は選択的で生存者バイアスがありうるとしているが、本文は読めていない（[Crossref](https://api.crossref.org/works/10.1145/3815784)）。VDMはASCIIで書けるプログラミング言語風の構文で、VDMJは日本語の文字やdocx形式のソースにも対応する（[VDMJ](https://github.com/nickbattle/vdmj)）。FeliCaでは形式手法の経験者がいない50〜60人の体制を、CSKによる日本語の研修と外部コンサルタントで立ち上げた（[Woodcock et al. 2009](https://homepage.divms.uiowa.edu/~tinelli/classes/181/Fall20/Papers/Wood09.pdf)）。CedarのLeanモデルは「とても読みやすい試作」と評されるが、最大の証明には18人日かかった（[AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development)）。LLMは書く手間を減らすが、生成された仕様が意図どおりかを審査するには依然として専門性が要るので、学習コストは審査者を育てるコストとして残る。

## 選択を決めるのは、対象の振る舞いと国内前例の重み

訂正した証拠で最終候補を同じ基準で評価し直すと、下表になる。評価は本調査の判断である（◎強い、○十分、△弱い、×不適または証拠なし）。

| 言語 | C1 汎用性 | C2 仕様要素 | C3 LLM | C4 検査ツール | C5 実装テスト | C6 海外 | C6 国内 | C7 可読性 |
|---|---|---|---|---|---|---|---|---|
| **TLA+** | ◎ | ◎ | ○ | ◎（誤判定の報告あり） | ○（両型で実証、道具は試作） | ◎ | △（講演・ブログ） | △ |
| Quint | ◎ | ○ | △ | ○（1.0未満） | △（ベンダー事例のみ） | △ | × | ○ |
| **VDM++** | ◎ | ○（時相なし） | △ | ○ | ○（FeliCaで実証、2004〜2012年） | △ | ◎（2003〜2012年） | ○ |
| B / Event-B | ○ | ○ | △ | ◎ | △ | ◎（鉄道） | ○ | △ |
| Alloy 6 | ○ | ◎（有界） | △ | ○ | △ | △ | × | ○ |
| **Dafny** | ○ | ○（時相なし） | ○ | ◎ | ○ | ○（AWSに集中） | × | ○ |
| **Lean 4** | ◎ | ○（状態・時相は符号化） | ○ | ◎ | ◎（決定的な関数） | ○（2023年以降） | × | △ |
| Promela/SPIN | △ | △ | △ | ○ | ○ | 未確認 | ◎ | ○ |
| P | ○ | △ | △ | ○ | ○（本番ログ、数値なし） | ○（AWS） | × | ○ |

この表から読めることは三つある。第一に、×を持たない候補はTLA+だけではなく、×の有無や◎の数で単一の勝者は決まらない。第二に、C3はTLA+・Dafny・Leanの三者を区別せず、VDMとEvent-Bは学習データの構造的な不利を抱える。第三に、差が実際に出るのはC2の時相、C5の型、C6の地域であり、それぞれが「何をテストしたいか」と「誰に説明するか」に対応する。

| ユーザーが優先する条件 | 選ぶ言語 | 根拠 | 受け入れるリスク |
|---|---|---|---|
| テスト対象が状態・並行・分散・時相を中心とし、一つの汎用仕様言語に統一したい | **TLA+** | C1・C2が◎、トレース検証とテスト生成の査読済み事例、システム仕様のLLM研究が最多 | 照合の道具は研究試作でアダプタは案件ごと、学習コスト、国内はブログ中心 |
| 同上だが、プログラマ向けの構文とRust実装へのテスト接続を重視する | Quint（TLA+と同じ意味論） | 型付き構文、Quint Connect | 1.0未満、独立した事例とLLM評価がない |
| 入出力が決定的な関数・業務規則・判定ロジックを大量の差分テストで確かめたい | **Lean 4**（構文の親しみやすさを優先するなら**Dafny**） | Cedar（リリース条件化、1入力約5µs）、AWS認可エンジン（10^15件） | 時相は書けない、国内実績がない |
| 国内の産業前例と日本語での可読性を最重視し、LLM支援の効果は自社で確かめる | **VDM++**（VDMJ） | FeliCa（仕様を実装のテストオラクルに使った定量的前例） | LLMの学習データと評価が最も乏しい、事例は2012年以前、保守者が少ない |
| 非同期のイベント駆動サービスを本番ログで継続的に照合したい（補助） | P | PObserve | 宣言的な仕様要素が弱い、効果の数値がない |
| 組込みの並行制御を、国内で実績のある方法で検査したい（補助） | Promela/SPIN | 東芝・富士通・デンソー・日立Astemoの事例、OSEKでのテスト生成 | 集合・量化子がなく、汎用の仕様言語という要件を満たさない |

一つの言語に絞ることを優先するなら、答えは**TLA+**になる。ユーザーが挙げた仕様向き要素のうち、状態と時相を含むすべてを言語として持つ最終候補はTLA+だけで、DafnyやLeanで同じことをすると、退けたはずの「約束事による埋め込み」を仕様の層に持ち込むことになるからである。C3でTLA+がDafnyやLeanに劣るという証拠はなく、システム全体の仕様を書く課題の研究はTLA+が最も多い。C5でもトレース検証とテスト生成の両方に実例がある。ただしこの選択は、決定的な関数については最も成熟した方式（Leanの差分テストをリリース条件にする運用）を手放し、照合の道具を自前で整え、審査できる人を育て、国内の公的な前例がないまま説明責任を負うことを意味する。二言語の構成が許されるなら、状態を持つ部分をTLA+で、決定的な関数をLean 4またはDafnyで書く構成が、本調査で確認できた実績に最もよく沿う。AWSも公開資料の範囲で、TLA+（設計）、Dafny（認可エンジン）、Lean（Cedar）のそれぞれを使っている。

どの言語を選んでも、証拠と整合する手順は同じ形になる。要求をEARSのような構造化された自然言語で整理してからLLMに仕様へ翻訳させ、構文・型・モデル検査を通し、不変条件を本当に検査しているかをミューテーションで確かめ、誤りを返して直させる。構造化された中間表現を挟むと時相論理への翻訳精度がLLMによって1.43〜1.57倍になったという報告があるが、これは中間表現から論理式へ決定的に対応づけられる場合の値で、EARSからTLA+への翻訳にそのまま移せるわけではない（[ARTEMIS, ICSE 2026](https://cs.stanford.edu/~trippel/pubs/mendoza_ICSE26.pdf)）。次に、決定的な部分は差分テストで、状態を持つ部分はトレース検証かテスト生成で実装と突き合わせ、不一致が仕様の誤りか実装のバグかを人が判定する。最後にCedarと同じく、仕様の検査と突き合わせが通らなければリリースしない運用にする。Kiroのように形式化を道具の内部に隠してSMTで要求を検査する製品もあるので（[Kiro blog](https://kiro.dev/blog/deep-spec-analysis/)）、要求段階の前処理として併用するかも検討に値する。

ユーザーが決めるべきことは三つに絞られる。テスト対象の主な振る舞いが状態・並行・時相か決定的な入出力か、そして両方なら二言語の構成を許すか。国内の前例による説明しやすさと、LLMの証拠の厚さのどちらを重んじるか。トレースの書式と計装、照合アダプタを案件ごとに開発・保守する体制を持てるか、である。

この判断には未確認の主張が残る。主なものを下表に示す。

| 主張 | 状態 | 影響する基準 |
|---|---|---|
| AWSがTLA+・P・Dafny・Leanを用途ごとに使い分け、2023年にPObserveを作り、利用の拡大とともに多くの技術者がTLA+の習得に苦労した（Brooker & Desai, CACM 2025） | ACMのサイトから本文を取得できず未確認。書誌のみ確認（[Crossref](https://api.crossref.org/works/10.1145/3729175)） | C5・C6・C7 |
| AWSの形式手法の利用で「急な学習曲線」が繰り返し現れる課題である（Woodcock & Larsen, FAC 2026） | 概要のみ確認、引用句は未照合 | C7 |
| SysMoBenchの新世代モデルの平均（適合約46%、不変条件約41%）とSpeculaの満点 | 論文本文ではなく著者ブログの値 | C3 |
| PObserve、Quint Connect、スクウェア・エニックスのTLA+由来テストの効果 | 公開された数値がない | C5 |
| FuzzTLAの誤判定の件数 | 査読前の単著プレプリント | C4 |
| FeliCaが現在もVDM++を使っているか | 2020年以降の資料がない | C6 |
| VDMが時相論理を持たないこと、Quintの公平性・詳細化の対応範囲 | 一次資料で未照合 | C2 |
| EN 50128:2011附属書のBの記述、FM 2008のFeliCa論文の本文 | 有償規格・本文は未読（FeliCaの数値はWoodcockらとIPAで確認） | C6 |
| SPINのNASA/JPLやLucent、PのS3など海外の事例 | 未検証の手がかりにとどまる | C6 |
| 2026年のLeanリポジトリ急増の中身 | 300件の標本による分類のみ | C3 |

加えて、同じシステムの仕様をTLA+・Dafny・Lean・VDM・Alloyで書かせて意図への忠実さを比べた研究は見つからなかった。LLMの評価は世代交代が速く、PutnamBenchのLean部門は2024年7月にGPT-4oが640問中1問しか解けなかったが、2026年8〜9月には複数のシステムが672問すべてを解いた（[PutnamBench results](https://github.com/trishullab/PutnamBench/blob/main/docs/results.json)）。1年以上前のC3の数字は判断材料として古くなる。

## 結論

「LLMがよく学習している仕様言語はどれか」という問いは、形式仕様言語の範囲では決め手にならない。採点方式と合併集計の違いを補正すると、TLA+・Dafny・Leanの生成性能の差は数ポイントに縮む一方、どの言語でも検査を通った出力の多くが意図とずれており、その隔たりは言語間の差より一桁大きい。だから言語を選ぶ軸は学習量ではなく、テストしたい実装の観測できる振る舞いに合った照合関係（決定的な関数なら差分テスト、状態を持つシステムならトレース検証）を、その言語がどれだけ自然に書けるかに移る。しかもその照合関係は、実装のバグだけでなくAIが書いた仕様の誤りも暴く。AWSの認可エンジンで見つかった7件の仕様の不正確さや、FeliCaでVDM++が見つけた278件の仕様欠陥がその例で、仕様言語の選定と実装テストの設計は別々の問題ではない。

投資すべき先は、独自の記法ではなく、トレースの書式・計装・照合アダプタと、検査が通らなければリリースしない運用である。言語の決定を急ぐより、代表的なコンポーネントを一つ選び、状態を持つ部分をTLA+で、決定的な部分をLean 4（またはDafny、国内前例を重んじるならVDM++）でLLMに書かせ、突き合わせで見つかった欠陥の数と人が審査にかけた時間を測る小規模な実地比較のほうが、公開ベンチマークが答えられない問いに答えられる。モデルの世代交代は速いので、その測定は自社の題材で繰り返すのが確実である。
