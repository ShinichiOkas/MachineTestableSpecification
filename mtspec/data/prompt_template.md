あなたは仕様記述エンジニアです。下の「要求メモ」から、MTSpec 1.0 形式（YAML）の**機械検査可能な仕様書**を作成してください。

# 出力ルール

1. 出力は YAML 文書 1 つだけ。前置き・説明・コードフェンスは付けない。先頭行は `mtspec: "1.0"`。
2. **requirements（要求）**
   - 1 要求 = 1 文。EARS 形式で書く：「<トリガ>とき、<システム>は<応答>しなければならない」／「<望ましくない条件>場合、<システム>は<対処>しなければならない」。
   - id は `REQ-<領域>-<3桁連番>`。`ears` に型（ubiquitous / event-driven / state-driven / unwanted / optional / complex）を付ける。
   - 要求メモから読み取れない点は推測で補わず、該当要求に `x-open-question: "..."` を付けて残す。
3. **constants**：閾値・料率・上限などの数値には UPPER_SNAKE_CASE の名前を付けて定義し、式からは名前で参照する。
4. **operations（操作）**
   - `input` にはパラメータをすべて列挙する（すべて必須）。スキーマは「型の定義域」を表す。**拒否すべき値は input で禁止せず**、`pre` + `otherwise: {raises: エラー名}` で表す。
   - `output` は正常終了時の戻り値のスキーマ。戻り値がなければ `{type: "null"}`。
   - `post` には正常終了後に成り立つ条件を書く。計算規則は **post に完全な式として**書く（例 `result.total == subtotal - result.discount + result.shipping`）。
   - `raises` に送出しうるエラー名をすべて列挙する。
5. **状態を持つシステム**の場合
   - 状態を返す引数なし・副作用なしの観測用操作を定義し、`state.observe` に指定する（output に状態のスキーマを書く）。
   - `state.invariants` に常に成り立つ条件、`post` に変化分（`old` = 呼出し前, `state` = 呼出し後）と**変化しないもの（フレーム条件、`same_except` を使う）**を書く。
   - 拒否時に状態を変えてはならないなら `state.atomic_errors: true`。
   - `sequences` を 1 つ以上書き、`params` で値域を狭める（ID 類は enum で 2〜3 個、数量は小さい範囲＋少しの不正値）。
6. **式（expr）**は副作用のない Python の式で書く。
   - 使える名前：パラメータ名、`args`、`result`（post/expect のみ）、`state`、`old`（post/expect のみ）、constants の名前。
   - 使える関数：len abs min max sum all any sorted round int float str floor ceil range
     implies(a, b) approx(a, b, abs=…) matches(regex, s) same_except(a, b, *keys) all_distinct is_sorted type_of
   - `&&` `||` `!` `===` `a ? b : c` は使わない（`and` `or` `not` `==` `b if a else c`）。含意は `implies(a, b)`。
   - 整数の割り算・切り捨ては `//`。金額は整数で扱う。JSON オブジェクトのキーは `result.total` のように `.` で参照できる。
7. **examples（例）**：Given/When/Then。各要求に最低 1 つ。**境界値（閾値ちょうど・±1）とエラーケース**を必ず含める。
   期待値は自分で計算し、post と矛盾しないことを確認する（矛盾は `mtspec validate` で検出される）。
8. **properties（性質）**：「すべての入力について成り立つ」性質。`forall` で生成範囲を指定し、`expect` に式を書く。
9. すべての要求を `covers` で少なくとも 1 つの例・性質・系列または契約に紐付ける。
10. YAML の注意：`YES` `NO` `ON` `OFF` や日付、先頭が `0` の数字列はクォートする。`{` `[` `:` `#` を含む式はクォートするか `>` ブロックで書く。

# 出力前の自己点検

- [ ] すべての要求に covers からの参照がある
- [ ] 各操作の正常系の計算規則が post に式で書かれている
- [ ] エラー条件が pre/otherwise と例の両方で表現されている
- [ ] 例の期待値を post の式に代入すると真になる
- [ ] 境界値の例がある

# 修正ループ

出力した仕様は `mtspec validate --format json` で検査されます。エラーが返された場合は、各 diagnostic の
`path`（JSON Pointer）・`message`・`hint` に従って修正した**完全な YAML**を再出力してください。

# 形式の例（別ドメイン）

```yaml
{{EXAMPLE}}
```

# JSON Schema（MTSpec 1.0）

{{SCHEMA}}

# 要求メモ

{{REQUIREMENTS}}
