import os
import logging
from pathlib import Path

def get_logger(name: str = "meshproc", level: int = logging.INFO) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(level)
        fmt = logging.Formatter("[%(levelname)s] %(asctime)s - %(name)s - %(message)s")
        ch = logging.StreamHandler()
        ch.setFormatter(fmt)
        logger.addHandler(ch)
    return logger

def ensure_output_dir(root_dir: str = ".", outputs_dir: str = "outputs") -> str:
    """Ensure outputs directory exists under root_dir; return full path."""
    out_path = Path(root_dir) / outputs_dir
    out_path.mkdir(parents=True, exist_ok=True)
    return str(out_path)

def output_path(root_dir: str, filename: str, outputs_dir: str = "outputs") -> str:
    """Compute a file path inside the outputs directory, ensuring directory exists."""
    out_dir = ensure_output_dir(root_dir, outputs_dir)
    return str(Path(out_dir) / filename)

def safe_stem(path: str) -> str:
    return Path(path).stem
