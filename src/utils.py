# src/utils.py
import re
from datetime import datetime
import os

def sanitize_filename(name: str) -> str:
    r"""清理文件名中的非法字符（Windows 不允许：<>:"/\|?*）"""
    return re.sub(r'[<>:"/\\|?*]', '_', name.strip())

def validate_date(date_str: str) -> bool:
    """验证日期格式是否为 YYYY-MM-DD"""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False

def build_folder_name(game: str, date: str) -> str | None:
    """构建文件夹名，若无效则返回 None"""
    if not game or not validate_date(date):
        return None
    clean_game = sanitize_filename(game)
    return f"{clean_game}_{date}"

def ensure_directory_exists(path: str):
    """确保目录存在，不存在则创建"""
    os.makedirs(path, exist_ok=True)