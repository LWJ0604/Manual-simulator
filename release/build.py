"""Assemble the allowlisted NDL v2.4.0 archives without invoking any software in either ZIP."""
import hashlib
import json
from pathlib import Path
import struct
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

release = Path(__file__).resolve().parent
manifest = json.loads((release / 'manifest.json').read_bytes())


def stream(archive, info):
    """Read just the compressed data. Old ZIP file metadata and names are discarded."""
    fp = archive.fp
    fp.seek(info.header_offset)
    head = fp.read(30)
    assert head[:4] == b'PK\x03\x04' and not info.flag_bits & 1
    name_length, extra_length = struct.unpack_from('<HH', head, 26)
    fp.seek(name_length + extra_length, 1)
    data = fp.read(info.compress_size)
    assert len(data) == info.compress_size
    return data


def assemble(target, entries, sources):
    # Copy already verified DEFLATE streams so a change of zlib version won't change the release hash.
    with ZipFile(target, 'w') as out:
        for name, source, key in entries:
            assert name.isascii() and '..' not in name and not name.startswith('/')
            assert name not in out.NameToInfo
            archive = sources[source]
            item = archive.getinfo(key)
            assert item.compress_type == ZIP_DEFLATED
            info = ZipInfo(name, (2026, 12, 18, 0, 0, 0))
            info.create_system = 0
            info.external_attr = 32
            info.compress_type = ZIP_DEFLATED
            info.CRC, info.file_size, info.compress_size = item.CRC, item.file_size, item.compress_size
            info.header_offset = out.fp.tell()
            out.fp.write(info.FileHeader())
            out.fp.write(stream(archive, item))
            out.filelist.append(info)
            out.NameToInfo[name] = info
        out.start_dir = out.fp.tell()
    with ZipFile(target) as archive:
        assert archive.testzip() is None
    with open(target, 'rb') as f:
        print(target, len(entries), hashlib.file_digest(f, 'sha256').hexdigest())


with open('updated.zip', 'wb') as package:
    for part in sorted((release / 'updates').glob('part-*')):
        package.write(part.read_bytes())
with open('updated.zip', 'rb') as package:
    assert hashlib.file_digest(package, 'sha256').hexdigest() == '06d84422b73656839e39fae02db067592b5b406214a11b129e6a658930882c53'
with ZipFile('previous.zip') as previous, ZipFile('updated.zip') as updated:
    for target, entries in manifest.items():
        assert Path(target).name == target and target.endswith('-v2.4.0.zip')
        assemble(target, entries, {'previous': previous, 'updated': updated})
