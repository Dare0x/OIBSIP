"""Download version-checked inputs. Run from any working directory."""
from pathlib import Path
import hashlib
import shutil
import urllib.request
import zipfile

data = Path(__file__).resolve().parent / "data"
data.mkdir(exist_ok=True)
sources = [
    ("purchases.csv", "https://dataverse.harvard.edu/api/access/datafile/7616235?format=original", "6efb098a6e01a9acb6e215402a450f4a848ed1b102ca016f9be6c4f03c585e1e"),
    ("survey.csv", "https://dataverse.harvard.edu/api/access/datafile/7616231?format=original", "ac9c733b2948daeeb35638ab2771ae9f3c5055b8a1d224c19308a8d768c7d103"),
    ("uci.zip", "https://archive.ics.uci.edu/static/public/352/online+retail.zip", "f5385cbb54bbebf7196389109c6b0621faab0c304e3702548165e71c84aede8b"),
]
for name, url, expected in sources:
    path = data / name
    if not path.exists() or hashlib.file_digest(path.open("rb"), "sha256").hexdigest() != expected:
        temp = path.with_suffix(".part")
        with urllib.request.urlopen(url, timeout=180) as response, temp.open("wb") as output:
            shutil.copyfileobj(response, output)
        if hashlib.file_digest(temp.open("rb"), "sha256").hexdigest() != expected:
            raise ValueError(f"Source changed or download incomplete: {name}")
        temp.replace(path)
    print("Verified", name)
with zipfile.ZipFile(data / "uci.zip") as archive:
    archive.extract("Online Retail.xlsx", data)
