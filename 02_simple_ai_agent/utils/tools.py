import os


def read_file(file_path: str) -> str:
    """读取指定路径的文件内容并返回"""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def list_files(directory_path: str) -> list[str]:
    """列出指定目录下的所有文件和文件夹名称"""
    return os.listdir(directory_path)


def rename_file(old_file_path: str, new_file_path: str) -> str:
    """将文件从旧路径重命名（或移动）到新路径，返回新路径"""
    os.rename(old_file_path, new_file_path)
    return new_file_path

tools = [read_file, list_files, rename_file]