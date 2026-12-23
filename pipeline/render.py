import sys,subprocess,pathlib
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto(pathlib.Path('scene.html').resolve().as_uri()); g.evaluate('document.fonts.ready')
    if sys.argv[1]=='preview':
        for i,t in enumerate([0.6,3.5,7,12.5,14.8,18.8,21.5]):
            g.evaluate(f'render({t})'); g.screenshot(path=f'p{i}.png')
    else:
        ff=subprocess.Popen('ffmpeg -y -v error -f image2pipe -framerate 30 -i - -c:v libx264 -crf 20 -pix_fmt yuv420p silent.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(int(22.7*30)):
            g.evaluate(f'render({i/30})'); ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close(); ff.wait()
    b.close()
