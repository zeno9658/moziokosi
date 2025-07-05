# Movie Transcribe

音声・動画ファイルから文字起こしを行うPythonスクリプトです。OpenAIのWhisperモデルを使用して、高精度な文字起こしを実行できます。

## 機能

- 音声ファイル（MP3, WAV, M4A, FLAC等）の文字起こし
- 動画ファイル（MP4, AVI, MOV等）の音声部分の文字起こし
- 日本語音声に最適化
- 結果をテキストファイルとして保存

## インストール

```bash
pip install openai-whisper
```

## 使用方法

```bash
python transcribe.py <ファイルパス>
```

### 使用例

```bash
# 音声ファイルの文字起こし
python transcribe.py audio.mp3

# 動画ファイルの文字起こし
python transcribe.py video.mp4

# 絶対パスでの指定
python transcribe.py /path/to/audio.m4a
```

## 出力

- 文字起こし結果がコンソールに表示されます
- 結果は元のファイルと同じ場所に `.txt` ファイルとして保存されます
- 例：`audio.mp3` → `audio.txt`

## 注意事項

- 初回実行時はWhisperモデルのダウンロードに時間がかかります
- CPUでの実行を想定しています
- より高精度が必要な場合は、スクリプト内のモデルサイズを変更できます

## ライセンス

MIT License
