"""Build an ffprobe argument vector for an explicitly authorized local file.
No subprocess execution, network or camera discovery.
"""
from pathlib import Path
def probe_arguments(path, *, approved_root, authorize):
    if not callable(authorize) or authorize("svr","media.probe") is not True:
        raise PermissionError("Media capability not approved")
    root = Path(approved_root).resolve(strict=True)
    media = Path(path).resolve(strict=True)
    if not media.is_file() or not media.is_relative_to(root):
        raise ValueError("File outside approved root")
    return ["ffprobe","-v","error","-protocol_whitelist","file","-show_format",
            "-show_streams","-of","json","-i",str(media)]
