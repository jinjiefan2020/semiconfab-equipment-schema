# SPDX-License-Identifier: MIT
"""Check built archives and installations in their isolated environments."""
from base64 import urlsafe_b64encode
from importlib.metadata import distribution
from email.parser import BytesParser
from hashlib import sha256
import json
from pathlib import Path
import sys
import tarfile
import zipfile

ROOT = Path(__file__).resolve().parent
EXPRESSION = "MIT AND Apache-2.0"
LICENSES = ("LICENSE", "LICENSES/Apache-2.0.txt")


def verify_installed():
    """Check the installed RECORD and bytes, including pip's rebuild of the sdist."""
    dist = distribution("schemavalidator")
    assert dist.metadata.get_all("License-Expression") == [EXPRESSION]
    assert sorted(dist.metadata.get_all("License-File")) == sorted(LICENSES)
    files = list(dist.files or ())
    metadata, = [f for f in files if str(f).endswith(".dist-info/METADATA")]
    assert Path(sys.prefix).resolve() in dist.locate_file(metadata).resolve().parents
    hashes = {}
    for path in LICENSES:
        expected = metadata.parent / "licenses" / path
        record, = [f for f in files if f == expected]
        text = dist.locate_file(record).read_bytes()
        assert text == (ROOT / path).read_bytes()
        assert record.hash.mode == "sha256" and record.size == len(text)
        assert record.hash.value == urlsafe_b64encode(sha256(text).digest()).decode().rstrip("=")
        hashes[path] = sha256(text).hexdigest()
    return {"version": dist.version, "expression": EXPRESSION, "installed_license_sha256": hashes}


def verify(artifact):
    with (zipfile.ZipFile(artifact) if artifact.suffix == ".whl" else tarfile.open(artifact)) as a:
        wheel = isinstance(a, zipfile.ZipFile)
        if wheel:
            names = a.namelist()
            metadata, = [n for n in names if n.endswith(".dist-info/METADATA")]
            folder = metadata.rsplit("/", 1)[0]
            read = a.read
            prefix = folder + "/licenses/"
        else:
            members = a.getmembers()
            assert not any(x.issym() or x.islnk() for x in members)
            names = [x.name.split("/", 1)[1] for x in members if x.isfile()]
            folder, = {x.name.split("/", 1)[0] for x in members}
            metadata = "PKG-INFO"
            read = lambda name: a.extractfile(folder + "/" + name).read()
            prefix = ""
        assert len(set(names)) == len(names)
        assert not any(n.startswith("docs/") or n.endswith("CC-BY-4.0.txt") or
                       n.endswith(("catalog.json","price_estimates.json",".whl")) for n in names)
        msg = BytesParser().parsebytes(read(metadata))
        assert msg.get_all("License-Expression") == [EXPRESSION]
        assert not msg.get_all("License")
        assert sorted(msg.get_all("License-File")) == sorted(LICENSES)
        hashes = {}
        for path in LICENSES:
            text = read(prefix + path)
            assert text == (ROOT / path).read_bytes()
            hashes[path] = sha256(text).hexdigest()
        assert "SemiconFab.org" in read(prefix + "LICENSE").decode()
        assert "APPENDIX" in read(prefix + LICENSES[1]).decode()
        assert EXPRESSION in (ROOT / "README.md").read_text(encoding="utf-8")
        assert EXPRESSION in (ROOT / "LICENSING.md").read_text(encoding="utf-8")
        assert EXPRESSION in (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        assert EXPRESSION.encode() in read(metadata)
        schema = read("schemavalidator/schema.json")
        assert schema == (ROOT / "schema/schema.json").read_bytes()
        if not wheel:
            assert schema == read("schema/schema.json")
            assert EXPRESSION.encode() in read("LICENSING.md")
            assert EXPRESSION.encode() in read("README.md")
        for module in (ROOT / "schemavalidator").glob("*.py"):
            assert read("schemavalidator/" + module.name) == module.read_bytes()
        return {"file": artifact.name, "sha256":sha256(artifact.read_bytes()).hexdigest(),
                "expression":msg["License-Expression"],"license_text_sha256":hashes,
                "schema_sha256":sha256(schema).hexdigest(),"members":sorted(names)}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O; verification requires assertions")
    if sys.argv[1:] == ["--installed"]:
        print(json.dumps(verify_installed(), indent=2))
        sys.exit(0)
    directory = Path(sys.argv[1])
    wheel, = directory.glob("*.whl")
    sdist, = directory.glob("*.tar.gz")
    print(json.dumps([verify(wheel),verify(sdist)],indent=2))
