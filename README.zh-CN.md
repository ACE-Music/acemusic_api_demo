# acemusic_api_demo

[English](README.md) | 中文

用 [ACE Music API](https://acemusic.ai/api-docs/) 做**翻唱（cover）**的最简示例：输入一首歌，先读出它的风格、歌词和曲谱，再用 `acemusic1.1-preview` 生成一个新版本。

## 流程

```text
song.mp3 ──上传──▶ song_describe    ──▶ 风格 + 歌词 ─┐
                   score_transcribe ──▶ 曲谱（ABC）  ─┴─▶ song_generate（acemusic1.1-preview）──▶ cover.mp3
```

1. 上传原曲。
2. `song_describe` 读出风格描述和歌词，`score_transcribe` 读出旋律和和弦（ABC 曲谱），两个任务同时跑。
3. `song_generate` 用 `acemusic1.1-preview`，照着原来的旋律唱原来的歌词，风格可以沿用原曲，也可以自己指定。
4. 结果保存为 `cover.mp3`。

## 用法

先在 [AceMusic 控制台](https://acemusic.ai/developer/keys/) 创建 API Key，然后：

```bash
pip install requests
export ACE_API_KEY=<你的 API Key>
```

沿用原曲风格：

```bash
python cover.py song.mp3
```

或者指定一个新风格（风格描述用英文效果最好）：

```bash
python cover.py song.mp3 "Heavy metal, distorted electric guitars, double kick drums, gritty male rock vocal"
```

脚本会打印读出的风格、歌词和曲谱，然后在当前目录保存 `cover.mp3`。一首短歌从头到尾大约半分钟。

## 说明

- **输入**：mp3、wav、flac、m4a 或 ogg，最长 8 分钟、不超过 64 MB。
- **费用**：跑一次包含一次上传、一次歌曲描述、一次读谱和一次生成，价格见 [API 定价](https://acemusic.ai/api-docs/pricing/)。
- **风格差别更大**：指定新风格时，脚本会先去掉歌词里原曲的声音描述（如 `[soft piano enters]`、`[Verse 1: female]`），避免它们把翻唱拉回原来的编曲。
- **旋律和人声**：曲谱保留了原曲的旋律和调，所以换演唱者（比如女声换男声）不一定能按风格描述实现。
- **保管好 API Key**：只在服务端调用 API。

完整 API 文档：https://acemusic.ai/api-docs/
