# 動画づくりのツール（環境がリセットされても戻せるように保存）
- `setup_voicevox.sh` … Docker Hub の公式イメージ voicevox/voicevox_engine から VOICEVOX ENGINE を取り出して 127.0.0.1:50021 で起動
- `kbuild.py` … 読み上げ（VOICEVOX）→ 描画（PIL）→ ffmpeg で動画化
- `koilib.py` … 「恋の深層心理」シリーズの描画部品（背景・カード・字幕・人のピクト・ハート）
- `koi4.py` … #4 の台本と絵（`python3 -c "import koi4; koi4.render()"`）
- `koi1.py`〜`koi3.py` … #1〜#3（旧エンジン用。絵の参考）
## シリーズの決まり
- 声は VOICEVOX:四国めたん（style 2・speed 1.15）だけ。キャラ絵なし
- 字幕は下の1か所（72px・2行まで）。図の中に文章を書かない（数字・2〜3文字のみ）
- 人のピクトで1場面＝1枚の大きな絵。実験は「誰に・何をして・何を測ったか」を結果より先に
- ハートは HEART 曲線。全場面の静止画を並べて確認してから本番
