import os

def ensure_dir(path: str):
    """
    Create directory if it does not exist.
    Safe to call multiple times.
    """
    os.makedirs(path, exist_ok=True)
