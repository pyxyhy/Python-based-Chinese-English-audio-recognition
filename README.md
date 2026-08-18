# Python-based-Chinese-English-audio-recognition
音频中英识别工具，识别音频片段，区分人声说话与背景音乐，识别中文/英文。

## 依赖安装
```bash
pip install openai-whisper torch librosa
使用说明
运行程序
bash
python 英中识别.py
根据提示输入音频完整路径，支持 wav /mp3
输入 q 退出程序
功能
用户手动输入音频完整路径
输出时间轴，区分【人声说话】/【纯音乐 / 静音】
自动识别片段语种：中文 / 英文
注意事项
CPU 运行出现 FP16 警告为正常提示，无需处理
ffmpeg 版本老旧时，程序会使用 librosa 读取音频绕过 ffmpeg
不要上传 mp3/wav 音频样本到仓库
