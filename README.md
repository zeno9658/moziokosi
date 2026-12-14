# 文字起こしツール（Python / Whisper）

音声・動画ファイルを OpenAI の Whisper で文字起こしし、テキストファイルに保存するコマンドラインツールです。大学の講義録音を復習用に文字にする目的で作りました。

## できること
- MP3・WAV・M4A・FLAC などの音声、MP4・MOV などの動画を文字起こし
- 日本語を指定して認識（`language="ja"`）
- 結果を元ファイルと同じ場所・同じ名前の `.txt` で保存

## 使った技術
- Python
- openai-whisper（`base` モデル、CPU 実行のため `fp16=False`）

## 動かし方
```bash
pip install openai-whisper   # ffmpeg も必要です
python transcribe.py <ファイルパス>
# 例: python transcribe.py ~/Desktop/lecture04.m4a
```

## メモ
- 動画は時間がかかるので、m4a に変換してから使うと速いです
- 精度を上げたいときは `transcribe.py` のモデルを `small` や `medium` に変えられます
