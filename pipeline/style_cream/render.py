import sys,subprocess,pathlib,glob
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    g.goto(pathlib.Path('scene.html').resolve().as_uri());g.evaluate('document.fonts.ready')
    g.evaluate("Promise.all(%s.map(s=>{const i=new Image();i.src=s;return i.decode()}))"%glob.glob('?[0-9].png'))
    if sys.argv[1]=='preview':
        for i,t in enumerate([.3,2.8,4.8,8.8,12.8,17.4,21.6,25.4,27.2,30]):
            g.evaluate(f'render({t})');g.screenshot(path=f'p{i}.png')
    else:
        a,z,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        ff=subprocess.Popen(f'ffmpeg -y -v error -f image2pipe -framerate 30 -i - -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p {out}'.split(),stdin=subprocess.PIPE)
        for i in range(a,z):
            g.evaluate(f'render({i/30})');ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();ff.wait()
    b.close()
