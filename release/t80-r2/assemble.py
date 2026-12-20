"""Reproduce the verified R2 ZIP using unchanged firmware from this checkout."""
import io
import json
from pathlib import Path
import struct
import subprocess
import tempfile
import zipfile

root = Path(__file__).resolve().parent
extra = io.BytesIO(b''.join(p.read_bytes() for p in sorted(root.glob('delta.*'))))
with open('Ursus-T80-MD-MF-R2-test27.zip', 'wb') as out, tempfile.TemporaryDirectory() as work:
    for offset, size, path, method in json.loads((root / 'ranges.json').read_text()):
        out.write(extra.read(offset - out.tell()))
        if method == zipfile.ZIP_STORED:
            data = Path(path).read_bytes()
        else:
            tmp = Path(work) / 'segment.zip'
            subprocess.run(['zip', '-q', '-1', '-X', str(tmp), path], check=True)
            data = tmp.read_bytes()
            start = 30 + sum(struct.unpack_from('<HH', data, 26))
            with zipfile.ZipFile(tmp) as z:
                data = data[start:start + z.infolist()[0].compress_size]
            tmp.unlink()
        if len(data) != size:
            raise ValueError(f'Unexpected compressed size for {path}')
        out.write(data)
    out.write(extra.read())
