import os
from pathlib import Path
from typing import Type, TypeVar

from omegaconf import OmegaConf

T = TypeVar("T")


def load_env_file(env_file: Path) -> None:
    if not env_file.exists():
        return

    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def load_config(schema_cls: Type[T], config_file: Path) -> T:
    load_env_file(config_file.parents[1] / ".env")

    # 1. 创建 schema（用于校验）
    schema = OmegaConf.structured(schema_cls)

    # 2. 加载内容
    content = OmegaConf.load(config_file)

    # 3. 合并 + 校验
    conf = OmegaConf.merge(schema, content)

    # 4. 转为 dataclass 对象
    return OmegaConf.to_object(conf)
