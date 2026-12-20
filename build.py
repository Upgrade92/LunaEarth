"""Build the site and verify that the offline edition is identical."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile

archive = Path("LUNA-EARTH-Rover.zip")
blocks = sorted(Path("parts").glob("*.bin"))
archive.write_bytes(b"".join(part.read_bytes() for part in blocks))
assert sha256(archive.read_bytes()).hexdigest() == "f1ca334b51440807119e84b940dfe2c5ba997a9d702148621a2f0ca21234f6f3"
with ZipFile(archive) as file:
    assert file.namelist() == ["index.html"]
    page = file.read("index.html")
assert sha256(page).hexdigest() == "ffcd706029ef23062e0cecc43a4d4dc8557f7dd07e984dff95377ab7e40b9401"
Path("index.html").write_bytes(page)
