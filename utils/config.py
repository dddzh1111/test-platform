from pathlib import Path

import yaml


ROOT_DIR = Path(__file__).resolve().parents[1]
CONFIG_FILE = ROOT_DIR / 'config' / 'config.yaml'


def load_config():
    with CONFIG_FILE.open('r', encoding='utf-8') as f:
        return yaml.safe_load(f)
