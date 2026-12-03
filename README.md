# acemusic_api_demo

English | [中文](README.zh-CN.md)

A minimal example of making a **cover song** with the [ACE Music API](https://acemusic.ai/api-docs/): take a song, read its style, lyrics and score, then generate a new version with `acemusic1.1-preview`.

## How it works

```text
song.mp3 ──upload──▶ song_describe    ──▶ style + lyrics ─┐
                     score_transcribe ──▶ score (ABC)    ─┴─▶ song_generate (acemusic1.1-preview) ──▶ cover.mp3
```

1. Upload the original song.
2. `song_describe` reads its style description and lyrics; `score_transcribe` reads its melody and chords as an ABC score. Both run at the same time.
3. `song_generate` with `acemusic1.1-preview` sings the same lyrics over the same melody, in the original style or one you choose.
4. The result is saved as `cover.mp3`.

## Usage

Create an API key in the [AceMusic console](https://acemusic.ai/developer/keys/), then:

```bash
pip install requests
export ACE_API_KEY=<your API key>
```

Keep the original style:

```bash
python cover.py song.mp3
```

Or give it a new style:

```bash
python cover.py song.mp3 "Heavy metal, distorted electric guitars, double kick drums, gritty male rock vocal"
```

The script prints the style, lyrics and score it read, then saves `cover.mp3` in the current folder. A short song takes about half a minute end to end.

## Notes

- **Input**: mp3, wav, flac, m4a or ogg, up to 8 minutes and 64 MB.
- **Cost**: one run uses an upload, a song description, a score transcription and one generation. See [API pricing](https://acemusic.ai/api-docs/pricing/).
- **Bigger style changes**: when a new style is given, the script removes the original's sound notes from the lyrics (such as `[soft piano enters]` or `[Verse 1: female]`), so they don't pull the cover back toward the original arrangement.
- **Melody and voice**: the score keeps the original melody and key, so a change of singer (e.g. female to male) may not always follow the style text.
- **Keep your key private**: call the API from server-side code only.

Full API documentation: https://acemusic.ai/api-docs/
