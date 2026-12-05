# 検証: 検証指向言語・証明支援系・言語横断LLMベンチマークに関する記述（一次資料との照合）

- 対象: `reports/AI生成と機械検査に適した仕様記述言語.md`（本ファイルは報告書を編集しない）
- 照合日: 2026-12-05。GitHub件数は 2026-12-05 17:03 UTC に `gh api -X GET search/repositories -f q='language:X'` で取得。
- 方法: arXiv の PDF/HTML 本文、PMLR・ACL Anthology・Amazon Science・AWS Blog・MSR・GitHub raw ファイルを直接取得し、本文を grep して確認した。検索エンジンの要約は使っていない。
- 取得できなかったもの: `cacm.acm.org`（このセッションでは名前解決できない）。`api.github.com/repos/dafny-lang/...` はプロキシで拒否されたが、同じ内容を raw.githubusercontent.com の RELEASE_NOTES.md で確認した。
- 判定の凡例: 確認済み = 一次資料と一致。修正要 = 数値は合っているが条件・解釈・帰属に誤りや欠落がある。誤り = 一次資料と矛盾する。確認不能 = 一次資料に到達できない。

## 照合表

| 報告書の節 | 報告書の記述 | 判定 | 正しい値・表現 | 一次資料URL | 注記 |
|---|---|---|---|---|---|
| 冒頭／「LLMの学習量は…」 | GitHubで主要言語がPythonのリポジトリは37,217,354件、TLA+ 1,605、Isabelle 1,543、Alloy 1,384、Dafny 821、Quint 52 | 確認済み | 2026-12-05 17:03 UTC 時点で Python 37,219,443、TLA 1,605、Isabelle 1,543、Alloy 1,384、Dafny 821、Quint 52 | https://api.github.com/search/repositories?q=language:Dafny | 報告書に無い参考値: Rocq/Coq 8,995、Ada 10,725、Agda 3,422、Idris 2,520、F* 597、"Lean 4" 0（検索索引がまだ Lean 4 を割り当てていない）。証明支援系を含めると、TLA+ より多いのは Lean だけでなく Coq・Agda・Idris もある |
| 同上 | Leanは29,040件、2026年の新規は12月5日までに21,574件で前年2,909件の7倍 | 確認済み | 29,055件、2026年新規 21,580件、2025年 2,909件（約7.4倍）、2024年 1,495件 | 同上（`created:` 修飾子付き） | 比較用: TLA 2025年 211 → 2026年 365、Dafny 2025年 156 → 2026年 195 |
| 同上 | 「その中身は主に数学である」 | 確認済み（標本調査、一次資料なし） | 2026年作成のLeanリポジトリ300件（更新順）の説明文を分類: 数学語のみ110、ソフトウェア語のみ40、両方36、判別不能114 | 同上 | 「Claude agents」「AI-assisted research」などAI生成とみられる形式化が多い。2026年の急増は人手のコーパスではなくAI出力を反映している可能性がある |
| 同上 | Why3はLinguistに言語として登録されていない | 確認済み | languages.yml に Why3/WhyML の項目は無い | https://github.com/github-linguist/linguist/blob/main/lib/linguist/languages.yml | 範囲外だが注記: **Quint は Linguist に登録されている**（`Quint:`、拡張子 `.qnt`）。報告書の表の「Quint｜Linguist未登録」は誤り。`language:Quint` 検索で52件返ること自体が登録の証拠 |
| 同上・表 | The Stack v1 は TLA+ と Dafny を収録していない（表: Dafny・TLA+「Stack v1には無し」） | 修正要 | v1 については正しい。ただし **The Stack v2 の language_labels.csv には Dafny（.dfy）と TLA（.tla）が include_final=TRUE で含まれる**。Lean・Rocq・F*・Isabelle・Agda も TRUE | https://github.com/bigcode-project/the-stack-v2/blob/main/pull_requests_and_issues/language_labels.csv ; https://github.com/bigcode-project/bigcode-dataset/blob/main/language_selection/programming-languages-to-file-extensions.json | 表では Lean にだけ「Stack v2に登録」と書かれ、Dafny・TLA+ には v1 の欠落しか書かれていない。学習コーパスでの扱いが実際より不利に見える |
| 「LLMの学習量は…」 | vericoding（12,504課題）の成功率は Dafny 82.2%、Verus 44.2%、Lean 26.8% | 修正要 | 3つの数字は **9モデルの「model union」**（少なくとも1モデルが解いた割合）で、算出対象はFVAPPSを除く部分集合（Dafny 2,161 / Verus 2,166 / Lean 2,361課題）。**単一モデルの最高は Dafny 67.5%（Claude Opus 4.1）、Verus 30.9%（GPT-5）、Lean 17.9%（GPT-5）**。Verus は表では 44.3%（本文は44.2%）。概要では 82%/44%/27% | https://arxiv.org/pdf/2509.22908 （Table 3、§4.1） | 12,504 はベンチマーク全体の件数（Dafny 3,029 / Verus 2,334 / Lean 7,141）で、成功率の分母ではない |
| 同上 | 「同じ課題で言語を比べた数少ないベンチマーク」 | 修正要 | vericoding の課題は言語ごとに翻訳したもので、件数も仕様の強さも言語ごとに違う。AlgoVeri の著者は VeriCoding を「Unaligned」と分類し、80%超・40%超という数字は「初歩的な課題が多いために水増しされている」と述べる。vericoding の著者自身も、成功例のうち約9%は仕様が弱すぎ、約15%は翻訳が不十分だったと報告している | https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhao26bm/zhao26bm.pdf （Table 1、§2.4） ; https://arxiv.org/pdf/2509.22908 （§4） | |
| 同上 | 著者らはLeanの低さを、LLMの学習が数学の定理証明に偏っているためだと説明する | 確認済み | 原文は "Lean's lower success probably stems mostly from LLMs being trained primarily on mathematical theorem proving rather than code verification"。あわせて、足場コードが証明状態を返したのは1問あたり5回だけだったこと、新しいタクティク（grind 等）を使うプロンプトなら改善しうることも挙げている | https://arxiv.org/pdf/2509.22908 | 「probably」付きの推測である |
| 同上 | AlgoVeri（ICML 2026）、77の古典アルゴリズム、Dafny 40.3%、Verus 24.7%、Lean 7.8% | 確認済み（条件付き） | 3つとも **Gemini-3 Flash の1モデル**の値（15ラウンド修復後、LLM判定で意味的に濾過）。GPT-5.3 Codex は Dafny 42.86%、Verus 11.69%、Lean 11.69%（同率）。GPT-OSS-120B（10×15）は Lean 14.29% > Verus 10.39% | https://proceedings.mlr.press/v306/zhao26bm.html ; PDF Table 2 | 「同じ順位」は Gemini-3 Flash には当てはまるが、全モデルには当てはまらない |
| 同上 | Verusの証明合成は**単発の**44.7%から生成と修復のループで91.3%へ | 修正要 | 44.7%（67/150）の基準は**単発ではなく**、GPT-4o を1課題10分間くり返し呼ぶ方式（リーダーボードの注記では25試行、平均40.7回のLLM呼び出し）。AutoVerus は最大3試行・平均8.8回の呼び出しで137/150（91.3%）。課題はコードと仕様が与えられた上での証明注釈 | https://github.com/microsoft/verus-proof-synthesis/blob/main/leaderboard/data/verus-bench-results.json ; https://arxiv.org/pdf/2409.13082 （§7.2） | 改善の源は検査器出力の利用を含むマルチエージェント設計であり、試行回数を増やしたことではない |
| 同上 | 自然言語から検証済みのDafnyメソッドを合成する課題は10〜19%から58%へ（**検査器の出力を返して直させる反復の例**として） | 修正要 | 数値は正しい（GPT-4、MBPP 178問、人手評価、Signature 10%、Contextless 19%、検索拡張CoT 58%）。ただし58%は**プロンプト設計（検索拡張のchain-of-thought）と verify@5 のサンプリング**によるもので、検査器のフィードバックによる修復ループは使っていない | https://arxiv.org/abs/2402.00247v2 | 反復の効果を示す例としては、AlgoVeri（Gemini-3 で Dafny の合格率が修復で約3倍）、VerifyThisBench（o3-mini 3.62% → 9.37%）、DafnyBench（エラーを返して再試行）の方が適切 |
| 同上 | FM-benchの著者は、TLA+やCoqの仕様はACSLより**長く**生成しにくいと述べている | 誤り | 著者は長さに触れていない。証明断片の生成（SegGen）の言語別平均は **ACSL 34.92%、Dafny 15.97%、TLA+ 12.20%、Lean 11.99%、ACSL-WP 6.35%、Coq 6.15%**。著者の説明は「ACSLはC言語の注釈、DafnyはC#/Javaに似た文法だから生成しやすい」で、文法の近さを理由にしている。長さに関する記述は「ACSLの証明断片は通常1〜2行」というデータ作成上の注記だけ | https://aclanthology.org/2025.acl-long.1310.pdf （§4.3、Table 5） ; https://arxiv.org/html/2501.16207v4 | few-shot P@1 の平均: Dafny 20.83、TLA 18.21、Lean 16.00、Coq 12.53、ACSL 75.99。評価セットは小さい（Dafny 43証明・69断片、TLA+ 57証明・118断片） |
| 同上・表 | Lean 4: 関数仕様の健全かつ完全な生成は約52%（VERINA、ICLR 2026） | 確認済み | o3 で 52.3%、証明は 4.9%（1試行）、189課題。ICLR 2026 採択 | https://arxiv.org/abs/2505.23135 ; https://iclr.cc/virtual/2026/poster/10011965 | 健全性・完全性の判定はテストケースと `plausible` による性質テストで行い、形式証明ではない |
| 同上・表 | Dafny: 自然言語→検証済みメソッド 58% | 確認済み | 上の Misu et al. の行を参照 | https://arxiv.org/abs/2402.00247v2 | |
| 同上（表の下） | CLEVER: few-shotの仕様は71〜87%がコンパイルできても、参照仕様と同値だと証明できたのは最大1.24%、Claude Codeで41.6% | 確認済み（数値）／修正要（解釈） | few-shot はコンパイル 71.4〜87.0%、証明 0.62〜1.24%。COPRA+GPT-4o は 1.86%。Claude Code（コンパイラをループに入れたエージェント）は 100% / 41.6%。別の仕様生成パイプラインでは 154/161 | https://github.com/trishullab/clever/blob/main/docs/leaderboard.html ; https://arxiv.org/pdf/2505.13938 | 「proved」は、難読化された計算不能な参照仕様との**同値性の証明**に成功した割合。著者は「仕様の同値性の証明が主要なボトルネック」と書いている。したがって1.24%は意図どおりの仕様の割合の下限であり、「99%が意図とずれている」証拠ではない |
| 同上 | VERINAでは仕様が約52%、証明は5%未満 | 確認済み | 52.3% / 4.9% | https://arxiv.org/abs/2505.23135 | |
| 「汎用性と仕様向き要素…」表 | Why3は単独の言語だが**LLM評価が皆無**で、抽出先はOCaml中心 | 誤り（前半）／修正要（後半） | VerifyThisBench が Why3 を7つの検証ツールの一つとして評価している（ゼロショット最大1.30%、修復後最大10.39%（o4-mini）、XS版では修復後最大18.77%）。`why3 extract` は OCaml のほか C と Java（それぞれ部分集合）も出力でき、実行時アサーション検査付きのインタプリタもある | https://arxiv.org/pdf/2505.19271v2 （Table 1, 2） ; https://www.why3.org/doc/exec.html | |
| 同上表 | Lean以外の証明支援系（Rocq, Isabelle/HOL, Agda, Idris 2, F*, ACL2, PVS, HOL4）は産業実績があるが、ソフトウェア仕様でのLLM評価が乏しい | 修正要（部分的） | 産業実績は Rocq（CompCert）、Isabelle（seL4）、F*（HACL*）、ACL2（AMD・Centaur）、PVS（NASA DAIDALUS）、Agda（Cardano）で確認できた。**Idris 2 は見つからなかった**。ソフトウェアの**証明**についてのLLM評価は存在する: Rocq（Rango、CoqStoqで32.0%、ICSE 2025。FM-bench）、F*（60万〜94万行のデータセット、ICSE 2025）、Isabelle（Baldur、6,336定理）。**仕様を書く**課題の評価が乏しいという点は正しい | https://arxiv.org/abs/2412.14063 ; https://arxiv.org/abs/2405.01787 ; https://arxiv.org/abs/2303.04910 ; 産業実績の資料は下の補足表 | |
| 「汎用性と仕様向き要素…」本文 | LLMがACSL注釈の96〜98%を通したという報告（AutoACSL）。既存コードに注釈を付ける課題 | 確認済み | 604プログラム、Gemini-3 で仕様生成 98%、完全証明 96%。Frama-C/WP のフィードバックループ付き。コードのみを使う基準より完全証明率が24.7〜51.7ポイント改善 | https://arxiv.org/abs/2606.20969 | |
| 同上 | JML・SPARK・Verus はそれぞれ Java・Ada・Rust の関数に付ける注釈 | 確認済み | Verus: 「仕様と証明をRustで書く」。SPARK: Ada のアスペクトで、実行可能な意味論を持つ | https://www.microsoft.com/en-us/research/project/practical-system-verification/ ; https://docs.adacore.com/spark2014-docs/html/lrm/introduction.html ; https://www.openjml.org/documentation/checks.shtml | |
| 同上 | Dafnyは事前・事後条件、フレーム、停止性、ゴースト状態、集合と列、量化子を持つが、並行性・時相はIronFleetのようにTLA流の状態機械の詳細化として手で符号化する | 確認済み | MSRのページは Dafny を「imperative, sequential」と説明している。IronFleet の論文は「IronFleet embeds TLA in Dafny」と明記（MSRの紹介ページには Dafny の名前が無い） | https://www.microsoft.com/en-us/research/project/dafny-a-language-and-program-verifier-for-functional-correctness/ ; https://www.microsoft.com/en-us/research/wp-content/uploads/2015/10/ironfleet.pdf | |
| 「DafnyとLeanは関数単位の差分テスト…」 | AWSは毎秒約10億回呼ばれる認可エンジンを4年かけてDafnyで作り直し、可読なJavaへコンパイルし、本番の約10^15件のサンプルで差分テストとシャドーテストを行ったうえで、2024年に問題なく置き換えた | 確認済み | 原文: "invoked 1 billion times per second"、"Over a period of four years"、"readable, idiomatic Java"、"comparing against 10^15 production samples"、"deployed … in 2024 without incident" | https://cdn.amazon.science/bb/40/22ac44f84f6d8eb625ac9666a00f/formally-verified-cloud-scale-authorization.pdf | 掲載先は **ICSE 2025 Research Track**（SEIPではない）。https://conf.researchr.org/details/icse-2025/icse-2025-research-track/119/Formally-Verified-Cloud-Scale-Authorization 。速度の「3倍」と「65%」は同じ論文の中で矛盾していない。概要は「three times faster」。§VII は、高トラフィックの4サービスで平均レイテンシが69%、P99が83%、P99.9が85%改善し、**全サービス平均で65%のレイテンシ改善**と書く（65%短縮は約2.9倍の高速化に相当）。報告書は速度に触れていない |
| 同上 | Cedar: Dafnyモデルに対する差分ランダムテストで25件、証明で4件のバグ | 確認済み | 原文: "Via DRT, the production implementation in Rust is checked for equivalence with the Dafny model. In Cedar, 25 bugs have been found through DRT, and 4 bugs through failed proof attempts." | https://bhaktishh.github.io/papers/popl-24-src-poster.pdf | |
| 同上 | 後継のLeanモデルでは差分テストとPBTで21件、証明で4件 | 修正要 | FSE Companion '24 の論文は、DRT/PBTで21件、証明で4件（停止性の証明で1件、validator の健全性証明で3件）と書くが、これは Cedar 全体の累計で、Dafny には一度も触れていない。表3には「オープンソース化以前の版で修正済み」の項目も含まれる。**Dafny時代の25+4件と、独立した別の集計ではなく、重複しているとみるのが妥当** | https://arxiv.org/pdf/2407.01688 （§1、§3、付録A） | 同じ論文の表4は、**DRT/PBTが見逃したバグ9件**を挙げる。validator の停止しない不具合は証明でしか見つからなかった |
| 同上 | Leanモデルは1入力を約5µsで評価（Rustは約7µs）、毎晩数百万件、モデル・証明・差分テストが最新でなければリリースしない | 確認済み | ブログ（2024-04-08、Hietala & Torlak）の記述と一致 | https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development | FSE論文では中央値が Lean 6µs、Rust 10µs |
| 同上 | Dafnyは検証器の反例からテストを作る `dafny generate-tests` を持つ | 確認済み | リファレンスマニュアルでは「experimental」なコマンド。基本ブロック網羅が推奨 | https://dafny.org/dafny/DafnyRef/DafnyRef | |
| 同上 | `{:test}` メソッドからRustの `#[test]` を生成できる（v4.8.1） | 確認済み | RELEASE_NOTES の 4.8.1 節: "Dafny-to-Rust: `{:test}` methods generate `#[test]` wrappers in Rust that can be invoked using `cargo test`." | https://raw.githubusercontent.com/dafny-lang/dafny/master/RELEASE_NOTES.md | |
| 同上 | Agdaで書いたCardanoの台帳仕様は、Haskellへ変換してQuickCheckで本番実装と突き合わせているにもかかわらず、**仕様と本番実装が食い違っていった**（FMBC 2024） | 誤り | FMBC 2024 の論文に食い違いの報告は無い。仕様をMAlonzoでHaskellにコンパイルし、本番の自動テストで適合検査に使っていると書き、形式化の負担は「minuscule」（Agda約1万行に対しHaskell約20万行）としている。挙げている注意点は、本番のデータ構造が仕様と同型でない場合の変換コストだけ。IOGの経験報告（FUNARCH '24）も、仕様と実装が「乖離しうる（may diverge）」ので適合テストで検出すると書くだけで、実際に乖離した事例は報告していない | https://drops.dagstuhl.de/storage/01oasics/oasics-vol118-fmbc2024/OASIcs.FMBC.2024.2/OASIcs.FMBC.2024.2.pdf ; https://www.iog.io/api/research/pdf/ZZQVQ3ZZ | 「TLA+での実装テスト…」節の「Cardanoで起きた仕様と実装の乖離を防げる」も同じ理由で根拠を失う |
| 「海外ではTLA+が…」 | Dafnyの実績は認可エンジンとAWS Encryption SDKでAWSに集中する | 確認済み | ESDK は Dafny で書かれ、.NET と Rust のランタイムへトランスパイルされる | https://github.com/aws/aws-encryption-sdk-dafny | |
| 同上 | Cedarのチームは実行速度、ライブラリの充実、TCBの小ささを理由にDafnyからLeanへ移った（AWS Open Source Blog） | 修正要 | ブログはこの3点を**Leanを採用した理由**として挙げるが、Dafny には触れていない。移行を記録したPOPL 2024 SRCポスターが挙げる動機は、**Dafnyの証明の脆さ**（プログラムの小さな変更や Dafny/Z3 の小さな更新で検証がタイムアウトする）、メタ理論的な性質がSMTの自動化に向かないこと、そしてLeanの方が検証時間も差分テストの1リクエストあたり時間も**大幅に短い**こと（**Lean 4〜5µs に対し、Dafnyモデル（Javaへコンパイル）は 3,325〜3,410µs**）。Dafnyの証明の方がおおむね短いことも記している | https://bhaktishh.github.io/papers/popl-24-src-poster.pdf ; https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development | |
| 同上 | Lean 4にはCedarのほか、AWS Clean Roomsに組み込まれた差分プライバシー用サンプラー（SampCert）がある | 確認済み | 論文（PLDI 2025）は「AWSにデプロイした」とだけ書く。Clean Rooms の名前はリポジトリのREADMEにある。デプロイされたのはサンプラーだけで、DPクエリの実装はまだデプロイされていない | https://arxiv.org/abs/2412.01671 ; https://raw.githubusercontent.com/leanprover/SampCert/main/README.md | |
| 同上 | Microsoft SymCryptのRust暗号コードの検証（Lean） | 確認済み | MSRブログ（2026-07-13）: Rust を Aeneas で Lean に変換し、SHA-3 と ML-KEM の検証済みコード・仕様・証明を公開 | https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/ | |
| 同上 | 上記のLean事例はいずれも2023年以降と新しい | 確認済み | Cedar のLeanモデルは2024年4月時点で「過去6か月」に作成、SampCert は2024年12月、SymCrypt は2026年 | 同上 | |
| 「国内で製品名の出る事例は…」 | トヨタIT開発センターが研究プロジェクトでSPARK Proを採用 | 確認済み | **2013-04-23** の AdaCore・Altran のプレスリリース。目的は実行時エラーが無いことを証明できる実装を要求から作ること | https://www.electronicspecifier.com/news/analysis/toyota-itc-japan-selects-spark-pro-language-and-toolset-for-high-reliability-research-project | ベンダー資料で、13年前の研究プロジェクト |
| 同上 | 産総研とレピダムがCoqでTLSを形式化した2010〜2012年度の研究 | 確認済み | 平成22〜24年度、総額1.16億円。CoqによるC言語検証基盤（約15,000行）とTLSの形式化 | https://www2.nict.go.jp/commission/seika/h24/14801_gaiyo_g.pdf | |
| 「学習コストはTLA+の最大の弱点」 | CedarのLeanモデルはRust実装の約10分の1の規模で「とても読みやすい試作」 | 確認済み | 原文は "a highly readable prototype"、"the validator model is 10X smaller than its corresponding Rust implementation"。全体ではモデル1,673行に対しRust 24,915行（約1/15）。証明は5,714行で、最大の証明に18人日 | https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development | |
| 「TLA+は×を持たない唯一の候補…」 | Dafnyの高い数字は与えられた仕様に対してコードと証明を書く課題のもので、「意図から仕様を書く」課題はほとんど測られていない | 修正要 | Dafnyでも測られている: Misu et al.（自然言語→仕様＋コード＋証明、58%。報告書自身が引用）、Lahiri（FMCAD 2024、意図からの事後条件生成）、Clover（仕様生成は「まずまず成功」、一貫性検査が正しい例の最大87%を受理）、**VerifyThisBench（自然言語→仕様＋実装＋証明で Dafny はゼロショット最大4.55%、修復後最大11.04%）**、FM-bench（Dafny 15.97%）。結果は82.2%よりずっと低い | https://arxiv.org/abs/2406.09757 ; https://arxiv.org/abs/2310.17807 ; https://arxiv.org/pdf/2505.19271v2 | 「Dafnyを主言語にしない」という報告書の結論はむしろ補強される |
| 同上 | DafnyのGitHub上の存在量（821件）はTLA+（1,605件）の約半分 | 確認済み | 821 / 1,605 = 0.51 | GitHub search API | |
| 同上・「他の次点」 | Lean 4はvericodingでは3言語中最下位 | 確認済み | model union でも単一モデルでも最下位（17.9%）。AlgoVeri では GPT-5.3 Codex で Verus と同率 | 上記 | |
| 「TLA+での実装テストは…」 | Cedarと同じく、検査が通らなければリリースしない運用にすれば、Cardanoで起きた仕様と実装の乖離を防げる | 誤り（前提） | Cedarのリリース条件は確認済み。Cardanoで乖離が起きたという前提は一次資料で裏づけられない（上記） | 上記 | |
| 同上 | AWS自身もTLA+・P・Dafny・Leanを用途ごとに使い分けている | 確認済み（Dafny・Lean部分）／確認不能（TLA+・P部分） | Dafny（ICSE 2025）と Lean（Cedar・SampCert）は確認した | — | Brooker & Desai（CACM 2025）は cacm.acm.org に到達できず未確認 |
| 境界の表（Dafny行） | 根拠: 「vericoding 82.2%、AWSでの10^15件の差分テスト、Cedar」 | 修正要 | 82.2%は9モデルの union（単一モデルなら67.5%）。AWSの10^15件は、**Dafnyからコンパイルした本番エンジンそのものを既存のJavaエンジンと比べた**もので、Dafnyの参照モデルで別に書かれた実装を検査した例ではない。Cedarは、差分テストにはLeanの方が速く（Dafnyでは1件約3.3ms）、Dafnyから**移行した**事例である | 上記 | |
| 留保 | 異なるベンチマークや証明支援系の成功率は直接比べられないと警告する研究もある（arXiv 2608.05420） | 確認済み | Coq の小規模なパイロット研究で、関連研究の節に "their success rates cannot be compared directly" とある | https://arxiv.org/pdf/2608.05420 | より強い一次資料は AlgoVeri（既存の多言語ベンチマークは揃っていないと明言） |
| 結論 | PutnamBenchのLean部門は2024年の1/672から、2026年には複数のシステムが672/672 | 修正要 | 2024年7月時点のLean部門は**640問**（v1概要に "640 theorems"）。GPT-4o（pass@10）と COPRA がそれぞれ1問。672/672 は Aleph Prover（2026-08-26）、Humanfia（GPT-5.6、2026-08-27）、NEAR AI（DeepSeek V4、2026-09-04）、Forall（Claude Opus 5、2026-09-24）。Midas Prover は回答なしモードで672 | https://github.com/trishullab/PutnamBench/blob/main/docs/results.json ; https://arxiv.org/abs/2407.11214v1 | Isabelle は640/640（Varto、GPT-5.5、うち130問で形式化の修正が必要）、Rocq は最高 8/412 |

### 補足: 報告書には無いが依頼で確認した項目（ノートの数値の照合）

| 項目 | ノートの記述 | 判定 | 一次資料での値 | URL |
|---|---|---|---|---|
| DafnyBench | 782プログラム、最良68% | 確認済み | 約53,000行、最良のモデルとプロンプトで68%（2024年6月）。vericoding の論文では同じ782課題で Opus 4.1 が89%、union が96%（2025年） | https://arxiv.org/abs/2406.08467 ; https://arxiv.org/pdf/2509.22908 |
| VeruSAGE | 849課題、Opus 4.5 で93.9% | 確認済み | hands-off で Opus 4.5 が797/849（93.9%、2026-01-21）、Sonnet 4.5 が80.9%、AutoVerus（o4-mini）が19.8%。NeurIPS 2026 E&D トラック | https://github.com/microsoft/verus-proof-synthesis/blob/main/leaderboard/data/verusage-bench-results.json ; https://arxiv.org/abs/2512.18436 |
| AutoSpec | 79%、1.592倍 | 確認済み | 79%のプログラムを検証、既存手法の1.592倍、X.509パーサにも適用 | https://arxiv.org/abs/2404.00762 |
| nl2postcond | 64件か70件か | 解決 | Defects4J の**64件の固有バグ（70個のバグを含むメソッド）**。FSEの紹介ページの「70」はメソッド数 | https://arxiv.org/pdf/2310.01831v2 |
| VerifyThisBench | o3-mini 3.62% → 9.37% | 確認済み | ゼロショット3.62%、修復後9.37%。7ツール（CBMC, Dafny, Frama-C, VerCors, VeriFast, Verus, Why3）、9モデル | https://arxiv.org/pdf/2505.19271v2 |
| miniF2F | 約89〜99% | 確認済み | DeepSeek-Prover-V2 が88.9%。Seed-Prover の99.6%は vericoding 論文での引用 | https://arxiv.org/abs/2504.21801 |
| ProofNet | Lean 4 移植の31.8%に誤り | 確認済み | 118件（31.8%）に形式化の誤り。EMNLP 2025 | https://arxiv.org/pdf/2406.07222 |
| FormalMATH | 構文的に正しい命題の60.7%を意味検査で除外 | 確認済み | 原文 "filters out 60.7% of syntactically correct but semantically misaligned statements" | https://arxiv.org/abs/2505.02735 |
| seL4 | HACMS でボーイングの無人ヘリ | 確認済み | Unmanned Little Bird、レッドチームは飛行中に侵入できなかった | https://sel4.systems/use.html |
| CompCert | Csmith は検証済み部分でバグを見つけなかった | 確認済み | 見つかったバグは検証されていない部分（フロントエンド等）だけ | https://www-old.cs.utah.edu/~regehr/papers/pldi11-preprint.pdf |
| HACL* | Firefox 57 の NSS | 確認済み | 2017-09-13、Curve25519 から導入 | https://blog.mozilla.org/security/2017/09/13/verified-cryptography-firefox-57/ |
| ACL2（AMD・Centaur） | AMD Athlon の浮動小数点を1億件で照合、x86仕様6万行 | 確認済み（一部修正要） | Athlon は1億件のテストベクタでACL2モデルとRTLシミュレータを照合。**K5 の FDIV は1995年**（ノートの「1993年」は Motorola CAP の年）。ACL2 の x86 仕様は6万行・240ファイル（2017年） | https://www.cs.utexas.edu/users/moore/publications/royal-society-talk.pdf ; https://www.cs.utexas.edu/~hunt/talks/2017-jason.pdf |
| NASA PVS | DAIDALUS | 確認済み | PVS で仕様化・検証し、Java/C++ 実装を公開。RTCA DO-365 の Appendix G に収録 | https://shemesh.larc.nasa.gov/fm/DAIDALUS/ |
| NVIDIA SPARK | 2018年のPoCで2つのアプリを3か月で移行 | 確認済み（ベンダー資料） | AdaCore のブログとケーススタディ、DevClass（2022） | https://www.adacore.com/blog/nvidia-security-team-what-if-we-just-stopped-using-c |

## (a) TLA+・Dafny・Lean の比較を変える修正

1. **Dafnyの「C3 ◎」の主な根拠（82.2%）は9モデルの union である。** 単一モデルなら67.5%で、AlgoVeri の著者はこの種の数字を「揃っていない課題による水増し」と批判している。課題を揃えた AlgoVeri では、Dafny の最良値は40〜43%である。
2. **TLA+・Dafny・Lean の3つを同じ課題で比べた唯一のベンチマーク（FM-bench）では、3者の差は小さい。** SegGen の平均は Dafny 15.97%、TLA+ 12.20%、Lean 11.99%（few-shot では 20.83 / 18.21 / 16.00）。報告書はFM-benchをTLA+に不利な証拠としてだけ引用し、その理由（「長い」）も誤っている。C3でTLA+を○、Dafnyを◎とする差は、この直接比較では支持されにくい。
3. **意図から仕様を書く課題を含めると、Dafnyの優位は消える。** VerifyThisBench（自然言語→仕様＋実装＋証明）では Dafny は修復後でも最大11.04%で、Verus（21.43%）より低い。報告書の「Dafnyを主言語にしない」という結論は補強されるが、C3を◎とする評価とは食い違う。
4. **Cedarは「決定的部品の差分テストにはDafny」という推奨の根拠にならず、むしろLeanを支持する。** チームはDafnyの証明の脆さ（タイムアウト）を理由に移行し、差分テストでの1件あたりの評価時間は Lean 4〜5µs に対し Dafnyモデル（Java） 約3.3msだった。境界の表の「Dafny（次点はLean 4）」は、根拠に照らすと「Lean 4 または Dafny」が妥当である。
5. **AWSの10^15件は「参照モデルで別に書かれた実装を検査した」例ではない。** Dafnyからコンパイルしたコードそのものを本番に入れ、旧エンジンを基準に差分テストとシャドーテストを行った。報告書が提案する、仕様と別に書かれた実装を参照モデルで検査する構成とは型が違う。
6. **Cardanoの「乖離」は一次資料に無い。** Agda→Haskell→QuickCheck の適合検査は、成功例として報告されている。「実行可能モデル＋差分テスト」の型はLean（Cedar）とAgda（Cardano）の両方で産業実績があることになり、報告書が最後に挙げるリスク論（Cardanoのような乖離を防ぐ）は根拠を失う。
7. **仕様を書く課題の実測が最も多いのはLeanである。** VERINA では o3 で健全かつ完全な仕様が52.3%、CLEVER ではエージェントが参照仕様との同値性を41.6%で証明した。Leanの低い数字（26.8%、7.8%）は証明が律速する課題のもので、報告書が重視する「仕様＋テスト」の用途では、Leanの評価（C3 ○）は過小評価の可能性がある。
8. **コーパスの議論が古い。** The Stack v2 には Dafny も TLA+ も入っている。また GitHub の件数では、Rocq/Coq（8,995）、Agda（3,422）、Idris（2,520）も TLA+（1,605）より多い。「TLA+は形式言語の中で存在量が上位」という記述は、証明支援系を含めると成り立たない。

## (b) 一次資料にあって報告書に無い重要な証拠

- **AWS認可エンジン（ICSE 2025）**
  - 実験室での差分テストで仕様と旧エンジンの食い違いを13件、シャドーテストで仕様の不正確さによる不一致を7件見つけた。原文は "no issues were found with tools or proofs"。
  - 工数は「仕様・証明・実装」「コンパイル」「テストと検証」に三等分された。
  - 手書きの入力生成器で命令網羅83%・分岐網羅72%を得た。
  - 8回のシャドー版を経て置き換え、置き換え後も旧エンジンを1か月シャドーで動かした。
  - 報告書の主張「機械検査は実装より仕様の誤りを暴く」を直接支える証拠である。
- **Cedar（FSE Companion '24）**
  - DRT/PBTが見逃したバグ9件を挙げている（表4）。うち validator が停止しない不具合は、停止性の証明でしか見つからなかった。
  - 証明とモデルの行数比はおよそ3.4対1。
  - テストだけの運用には限界があるという証拠である。
- **vericoding**
  - 成功例のうち約9%は仕様が弱すぎ、約15%は翻訳が不十分だった。
  - 自然言語の説明を加えても有意な改善はなかった。
  - Dafnyの検証だけの課題（DafnyBench）は、1年で68%から96%（union）に上がった。
- **AlgoVeri**
  - 「忠実度の差」: Gemini-3 Flash は Dafny で、検証を通った割合から意味的に正しい割合へ約15ポイント下がる。`assume` を使ったごまかしもある。
  - 誤り分析では、Dafnyではモデルが論理の正しさに集中できるのに対し、VerusとLeanでは構文と意味の壁に阻まれ続ける。
- **VerifyThisBench** は Why3・Frama-C・VeriFast・VerCors・CBMC・Dafny・Verus の結果を同じ課題で並べている。仕様抽出を含む唯一の多ツール比較で、すべて25%以下である。
- **FM-bench**
  - 失敗の大部分は構文エラーである（付録B）。
  - 7〜8Bのモデルを形式データで微調整すると、DeepSeek-R1-671B と同等になった。
  - TLA+ 生成への小規模な微調整が有効だという示唆になる。
- **形式化の忠実度**
  - ProofNet の Lean 4 移植は31.8%が誤っていた。
  - FormalMATH では、構文的に正しい命題の60.7%が意味の不一致で除外された。
  - PutnamBench の Isabelle で全問を解いた結果は、130問の形式化の修正を伴っていた。
  - 人手で作った形式化でも意味の誤りが多いことを示し、報告書の「検査を通ることと意図どおりであることは別物」をより強く支える。
- **Lean以外の証明支援系にもソフトウェア検証のLLM評価がある。** Rango（CoqStoq、32.0%）、F* の60万行データセット（ICSE 2025）、Baldur（Isabelle）。
- **VeruSAGE**: システム規模の Verus の証明で Opus 4.5 が93.9%。ただし人手の補題を除いた版では、最も難しいプロジェクトで41%、1課題96ドル。
- **2026年のLeanリポジトリ急増の中身**: 標本では数学の形式化が中心で、AIエージェントが生成したとみられるものが多い。リポジトリ数を「学習コーパスの量」の代理指標とする議論の前提に影響する。
- **範囲外の発見**: Quint は Linguist に登録済みで、報告書の表の記述は誤りである。
