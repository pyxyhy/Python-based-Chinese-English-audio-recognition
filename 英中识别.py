import whisper
import librosa

def audio_segment_recognize(audio_path):
    model = whisper.load_model("base")
    # librosa读取音频，绕过whisper自带ffmpeg
    audio, sr = librosa.load(audio_path, sr=16000)

    result = model.transcribe(
        audio,
        language=None,
        condition_on_previous_text=False,
        word_timestamps=True
    )

    out_list = []
    for seg in result["segments"]:
        start = seg["start"]
        end = seg["end"]
        text = seg["text"].strip()
        lang = seg.get("language", result.get("language", "unknown"))

        if len(text) < 2:
            out_list.append({
                "time": f"{start:.1f} ~ {end:.1f}s",
                "type": "纯音乐/静音",
                "text": ""
            })
        else:
            lang_map = {"zh": "中文", "en": "英文"}
            lang_name = lang_map.get(lang, lang)
            out_list.append({
                "time": f"{start:.1f} ~ {end:.1f}s",
                "type": "人声说话",
                "language": lang_name,
                "lang_code": lang,
                "text": text
            })
    return out_list


if __name__ == "__main__":
    print("====音频中英识别工具====")
    print("支持格式：mp3、wav")
    print("请输入音频完整路径，例如：D:\\ytx\\test.mp3")
    print("输入 q 退出程序\n")

    while True:
        user_input = input("请输入音频文件完整路径：").strip()
        if user_input.lower() == "q":
            print("程序退出")
            break
        if not user_input:
            print("路径不能为空，请重新输入！\n")
            continue

        try:
            print(f"\n正在加载音频：{user_input}")
            res = audio_segment_recognize(user_input)
            print("\n====时间轴识别结果====")
            for item in res:
                print(f"【{item['time']}】 {item['type']}")
                if item["type"] == "人声说话":
                    print(f"    语种：{item['language']}")
                    print(f"    文本：{item['text']}")
                print("-" * 60)

        except FileNotFoundError:
            print("❌错误：找不到这个文件，请检查路径是否复制正确！\n")
        except Exception as e:
            print(f"❌处理出错：{e}\n")