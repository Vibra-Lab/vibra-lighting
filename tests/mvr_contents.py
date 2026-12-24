"""What an MVR package says, without what changes on every export.

Two exports of one workspace differ in the zip timestamps, the layer's random
uuid and the revision date of each GDTF; everything else is the rig.
"""

import io
import re
import zipfile

_VOLATILE = re.compile(rb'(<Layer [^>]*\buuid|<Revision [^>]*\bDate)="[^"]*"')


def mvr_contents(package: bytes) -> dict[str, bytes]:
    """Member path -> bytes, with the files inside each GDTF listed as `x.gdtf/member`."""
    contents: dict[str, bytes] = {}
    with zipfile.ZipFile(io.BytesIO(package)) as archive:
        for name in archive.namelist():
            data = archive.read(name)
            if name.endswith(".gdtf"):
                inner = mvr_contents(data)
                contents.update({f"{name}/{member}": body for member, body in inner.items()})
            elif name.endswith(".xml"):
                contents[name] = _VOLATILE.sub(rb'\1=""', data)
            else:
                contents[name] = data
    return contents
