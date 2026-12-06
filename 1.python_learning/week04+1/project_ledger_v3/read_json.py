import json
from pathlib import Path


def read_tags(path):
    """从 UTF-8 编码的 JSON 文件读取标签列表，并把列表返回给调用者。
    文件不存在时，返回空列表。已有文件都可以假定是合法的 JSON 列表。"""
    try:
        ret_list = json.loads(Path(path).read_text(encoding="utf-8"))
        return ret_list
    except FileNotFoundError:
        return []