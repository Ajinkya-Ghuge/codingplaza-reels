import sys,subprocess,pathlib
from playwright.sync_api import sync_playwright
SP=1.2
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto(pathlib.Path('scene.html').resolve().as_uri());g.evaluate('document.fonts.ready')
    if sys.argv[1]=='preview':
        for i,t in enumerate([.5,3.9,9.8,12,16,19.5,22.8,27.5,30.2,32.6,33.9,39,41,44]):
            g.evaluate(f'render({t})');g.screenshot(path=f'p{i}.png')
    else:
        a,z,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        ff=subprocess.Popen(f'ffmpeg -y -v error -f image2pipe -framerate 30 -i - -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p {out}'.split(),stdin=subprocess.PIPE)
        for i in range(a,z):
            g.evaluate(f'render({i/30*SP})');ff.stdin.write(g.screenshot(type='jpeg',quality=90))
        ff.stdin.close();ff.wait()
    b.close()
