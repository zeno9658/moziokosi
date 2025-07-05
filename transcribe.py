

import whisper
import sys
import os

def transcribe_audio(file_path):
    """
    指定された音声/動画ファイルから文字起こしを行います。

    Args:
        file_path (str): 文字起こしするファイルのパス。
    """
    # ファイルの存在確認
    if not os.path.exists(file_path):
        print(f"エラー: ファイルが見つかりません: {file_path}")
        return

    # Whisperモデルのロード
    # モデルは 'tiny', 'base', 'small', 'medium', 'large' から選べます。
    # 'base'は多言語に対応しており、速度と精度のバランスが良いモデルです。
    # より高い精度が必要な場合は 'medium' や 'large' を試してください。
    try:
        print("Whisperモデルをロードしています... (初回はダウンロードに時間がかかります)")
        # CPUでの実行を想定し、fp16=Falseを指定
        model = whisper.load_model("base")
    except Exception as e:
        print(f"モデルのロード中にエラーが発生しました: {e}")
        return

    # 文字起こしの実行
    print(f"ファイルの文字起こしを開始します: {os.path.basename(file_path)}")
    try:
        # fp16=False はCPUでの実行時に推奨されます
        result = model.transcribe(file_path, fp16=False, language="ja")
    except Exception as e:
        print(f"文字起こし中にエラーが発生しました: {e}")
        return

    # 出力ファイル名の決定
    output_filepath = os.path.splitext(file_path)[0] + ".txt"

    # 結果をファイルに保存
    try:
        with open(output_filepath, "w", encoding="utf-8") as f:
            f.write(result["text"])
        print(f"\n文字起こし結果をファイルに保存しました: {output_filepath}")
    except Exception as e:
        print(f"ファイルへの書き込み中にエラーが発生しました: {e}")
        return

    # 結果の表示
    print("\n--- 文字起こし結果 ---")
    print(result["text"])
    print("---------------------\n")

if __name__ == "__main__":
    # コマンドライン引数からファイルパスを取得
    if len(sys.argv) < 2:
        print("使用法: python transcribe.py <ファイルパス>")
        sys.exit(1)

    # スクリプトの引数で渡されたファイルに対して処理を実行
    input_file = sys.argv[1]
    transcribe_audio(input_file)

