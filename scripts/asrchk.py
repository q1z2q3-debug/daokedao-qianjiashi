import json,subprocess,sys,difflib
def asr(t):
    raw=subprocess.run(["mediakit-cli","shared","query-task","--task-id",t],capture_output=True,text=True).stdout
    d=json.loads(raw[raw.index('{'):])
    return ''.join(s['subtitle_text'] for s in d.get('subtitles',[]))
for no,t,exp in [x.split('|') for x in sys.argv[1:]]:
    a=asr(t)
    print(f"[{no}] {a}\n     相似 {difflib.SequenceMatcher(None,a,exp).ratio():.3f}")
