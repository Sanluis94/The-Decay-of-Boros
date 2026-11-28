"""Small, optional local checkpoint for the highest unlocked chapter."""
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile


def default_path():
    if os.name == 'nt' and os.environ.get('LOCALAPPDATA'):
        root = Path(os.environ['LOCALAPPDATA'])
    else:
        root = Path(os.environ.get('XDG_DATA_HOME') or Path.home() / '.local' / 'share')
    return root / 'decay-of-boros' / 'progress.json'


def load_progress(path, last_level):
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
        level = data.get('highest_unlocked') if isinstance(data, dict) else None
        if type(level) is int and 0 <= level <= last_level:
            return level
    except (OSError, ValueError):
        pass
    return 0


def save_progress(path, level):
    temporary = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            json.dump({'highest_unlocked': level}, stream)
        temporary.replace(path)
        return True
    except OSError:
        return False
    finally:
        if temporary is not None:
            try:
                temporary.unlink(missing_ok=True)
            except OSError:
                pass
