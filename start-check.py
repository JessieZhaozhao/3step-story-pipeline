import subprocess, time, urllib.request

proc = subprocess.Popen(
    [r'C:\Users\xingrongyin\.workbuddy\binaries\node\versions\22.12.0\node.exe', r'server.js'],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    cwd=r'C:\Users\xingrongyin\WorkBuddy\2026-06-10-task-5\writing-pipeline'
)
time.sleep(4)

poll = proc.poll()
if poll is not None:
    print(f'Server exited with code {poll}')
    out = proc.stdout.read().decode('utf-8', errors='replace')
    print(f'Output: {out}')
else:
    print(f'Server running, PID={proc.pid}')
    try:
        resp = urllib.request.urlopen('http://localhost:8787/', timeout=5)
        print(f'Responding: HTTP {resp.status}, size={len(resp.read())}')
    except Exception as e:
        print(f'Not responding: {e}')
