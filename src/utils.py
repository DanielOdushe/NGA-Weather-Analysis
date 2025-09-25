"""src/utils.py

Small utility helpers used across notebooks and modules.
"""
import os
from pathlib import Path


def ensure_dir(path: str):
    Path(path).mkdir(parents=True, exist_ok=True)


def read_lines(path: str):
    with open(path, 'r') as f:
        return f.readlines()
