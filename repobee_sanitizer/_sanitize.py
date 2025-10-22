"""File sanitization module.

.. module:: _sanitize_file
    :synopsis: Module for file sanitization functionality.
"""

from repobee_sanitizer import _syntax
from repobee_sanitizer._syntax import Markers

import re
from typing import List, Iterable, Optional


def sanitize_text(lines: List[str], strip: bool = False) -> Optional[str]:
    """A function to directly sanitize given content. Text must be syntax
    checked first.

    Args:
        Content to be sanitized
    """
    if _syntax.contained_marker(lines[0]) == Markers.SHRED:
        return None
    sanitized_string = _sanitize(lines, strip)
    return "\n".join(sanitized_string)


def _sanitize(lines: List[str], strip: bool = False) -> Iterable[str]:
    keep = True
    prefix_length = 0
    for line in lines:
        marker = _syntax.contained_marker(line)
        if keep and not marker:
            yield line[prefix_length:]
