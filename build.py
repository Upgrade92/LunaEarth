"""Assemble the static website and check the original offline download."""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
archive=Path('LUNA-EARTH-Rover.zip')
archive.write_bytes(b''.join((Path('parts') / f'{i:02}.bin').read_bytes() for i in range(13)))
assert sha256(archive.read_bytes()).hexdigest()=='3123da81c3235a03dd1670fe6bb33578179a7d1544a80ab3db8369c41e32c119'
with ZipFile(archive) as f:
    assert f.namelist()==['index.html']
    src=f.read('index.html')
style=b"""<style>
#roverDownload{background:#75f3d4;color:#071322;min-height:44px;font-size:14px;letter-spacing:0;border-radius:26px;display:inline-flex;align-items:center;gap:8px;font-weight:750;text-decoration:none;padding:0 16px;box-shadow:0 2px 14px #0004}
#roverDownload:hover{background:#aafeea}
#roverDownload:focus-visible{outline:2px solid white;outline-offset:3px}
#roverDownload svg{width:20px;height:20px}
@media(max-width:1020px),(max-height:590px){#roverDownload{padding:0;justify-content:center;min-height:37px;width:37px}#roverDownload span{display:none}}
@media(max-width:418px){#brand span{display:none}}
@media(min-width:1210px) and (max-width:1510px){body.walking #missionBar{top:calc(var(--pad) + 72px)}}
</style>"""
button=b"""<a href="./LUNA-EARTH-Rover.zip" download="LUNA-EARTH-Rover.zip" id="roverDownload" title="Rover Edition als ZIP herunterladen (17,8 MB)" aria-label="Rover Edition als ZIP herunterladen (17,8 MB)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4"/></svg><span>Download</span></a>"""
assert src.count(b'<nav>')==1
page=src.replace(b'</head>',style+b'</head>',1).replace(b'<nav>',b'<nav>'+button,1)
assert page.replace(style,b'').replace(button,b'')==src
assert len(page)<25000000
Path('index.html').write_bytes(page)
print(len(page),archive.stat().st_size)

assert sha256(page).hexdigest()=='e8dbe0d99acdad3ac3dd38aefe3ff7c92e9b91d081d8cd49b100e3cbe14ebf73'
