"""讀取設定檔與測試資料"""
import configparser
import json
from pathlib import Path

import yaml

ROOT_DIR = Path(__file__).resolve().parents[1]


def read_config(path: Path = ROOT_DIR / "config" / "config.ini") -> configparser.ConfigParser:
    parser = configparser.ConfigParser()
    parser.read(path, encoding="utf-8")
    return parser


def read_json(path: Path) -> dict:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def read_yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}
