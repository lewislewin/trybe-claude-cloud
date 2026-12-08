# Usage: <cache>/venv/bin/python tts.py <video-dir> [--voice bm_george] [--speed 1.0]
# Reads <video-dir>/script.json ([{"id", "text"}]), writes <video-dir>/audio/<id>.wav and durations.json.
# A line whose text hasn't changed since the last run is not spoken again.
import json, subprocess, sys, os, argparse
p = argparse.ArgumentParser()
p.add_argument('dir'); p.add_argument('--voice', default='bm_george'); p.add_argument('--speed', type=float, default=1.0)
a = p.parse_args()
C = os.environ.get('STORY_VIDEOS_CACHE', os.path.expanduser('~/.cache/story-videos'))
beats = json.load(open(os.path.join(a.dir, 'script.json')))
ids = [b['id'] for b in beats]
if len(ids) != len(set(ids)):
    sys.exit('script.json has duplicate ids')
audio = os.path.join(a.dir, 'audio'); os.makedirs(audio, exist_ok=True)
K = None
durs = {}
for b in beats:
    wav = os.path.join(audio, b['id'] + '.wav'); key = os.path.join(audio, b['id'] + '.key')
    want = json.dumps([b['text'], a.voice, a.speed])
    if not (os.path.exists(wav) and os.path.exists(key) and open(key).read() == want):
        if K is None:
            import soundfile as sf
            from kokoro_onnx import Kokoro
            K = Kokoro(f'{C}/kokoro/kokoro-v1.0.onnx', f'{C}/kokoro/voices-v1.0.bin')
        samples, sr = K.create(b['text'], voice=a.voice, speed=a.speed, lang='en-gb' if a.voice.startswith('b') else 'en-us')
        raw = wav + '.raw.wav'; sf.write(raw, samples, sr)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'loudnorm=I=-16', '-ar', '44100', wav], check=True)
        os.remove(raw); open(key, 'w').write(want)
    durs[b['id']] = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav]))
json.dump(durs, open(os.path.join(a.dir, 'durations.json'), 'w'), indent=1)
print(f'{a.dir}: {len(durs)} lines, {round(sum(durs.values()))}s of narration')
