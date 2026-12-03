"""ACE Music API: minimal cover demo.

A song -> its style description, lyrics and score -> a new version with acemusic1.1-preview.

    pip install requests
    export ACE_API_KEY=<your API key>
    python cover.py song.mp3                                  # same style
    python cover.py song.mp3 "Jazz trio, smoky female vocal"  # new style
"""
import os, re, sys, time, uuid, requests

API = "https://api.acemusic.ai"
HEADERS = {"Authorization": f"Bearer {os.environ['ACE_API_KEY']}"}


def submit(capability, params):
    """Submit a task and return its task_id."""
    r = requests.post(f"{API}/v1/tasks", json={"capability": capability, "params": params},
                      headers={**HEADERS, "Idempotency-Key": str(uuid.uuid4())}, timeout=120)
    r.raise_for_status()
    return r.json()["task_id"]


def wait(task_id):
    """Poll a task every 5 seconds until it finishes; return its result."""
    while True:
        r = requests.get(f"{API}/v1/tasks/{task_id}", headers=HEADERS, timeout=30)
        if r.status_code == 429 or r.status_code >= 500:   # temporary: poll again
            time.sleep(5)
            continue
        r.raise_for_status()
        task = r.json()
        if task["status"] == "succeeded":
            return task["result"]
        if task["status"] == "failed":
            raise SystemExit(f"{task['capability']} failed: {task['error']['message']}")
        time.sleep(5)


song, new_style = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)

# 1. Upload the original song
with open(song, "rb") as f:
    r = requests.post(f"{API}/v1/uploads", headers=HEADERS, files={"file": f}, timeout=300)
r.raise_for_status()
audio_url = r.json()["url"]
print("1. Uploaded")

# 2. Read its style description + lyrics, and its score (both run at the same time)
describe_id = submit("song_describe", {"audio_url": audio_url})
score_id = submit("score_transcribe", {"audio_url": audio_url})
description, score = wait(describe_id), wait(score_id)
print("2. Style:", description["caption"])
print("   Lyrics:\n" + description["lyrics"])
print("   Score:\n" + score["abc"])

# 3. Generate the cover: same lyrics and melody, original or new style.
#    For a new style, drop the original's sound notes from the lyrics
#    ("[soft piano enters]", "[Verse 1: female]" -> "[Verse 1]") so they don't pull it back.
lyrics = description["lyrics"]
if new_style:
    lyrics = re.sub(r"\s*\[[a-z][^\]]*\]", "", lyrics)             # sound notes
    lyrics = re.sub(r"\[([^\]:]+):[^\]]*\]", r"[\1]", lyrics)      # singer notes
    lyrics = "\n".join(line for line in lyrics.splitlines() if line.strip())
cover_id = submit("song_generate", {
    "model": "acemusic1.1-preview",
    "caption": new_style or description["caption"],
    "lyrics": lyrics,
    "abc": score["abc"],
})
cover = wait(cover_id)["songs"][0]

# 4. Download it (the link is valid for 7 days)
with open("cover.mp3", "wb") as f:
    f.write(requests.get(cover["audio_url"], timeout=300).content)
print(f"3. Saved cover.mp3 ({cover['duration_sec']:.0f}s)")
