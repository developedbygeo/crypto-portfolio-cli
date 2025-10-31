import os
from dataclasses import dataclass
from pathlib import Path
from typing import Union, Optional


@dataclass
class PathResolver:
    base_directory: Optional[str] = None

    def __post_init__(self):
        if self.base_directory is None:
            project_root = self._find_project_root()
            self.base_directory = os.path.abspath(os.path.join(project_root, "src"))

        else:
            self.base_directory = os.path.abspath(self.base_directory)


    def _find_project_root(self) -> str:
        current = os.getcwd()

        markers = [".git", "requirements.txt", ".gitignore", ".venv"]

        path = Path(current)

        for parent in [path] + list(path.parents):
            if any((parent / marker).exists() for marker in markers):
                return str(parent)

        return current

    def resolve_path(self, relative_path: Union[str, Path]):
        path_str = str(relative_path)

        if os.path.isabs(path_str):
            return os.path.normpath(path_str)

        absolute_path = os.path.join(self.base_directory, path_str)
        return os.path.normpath(absolute_path)


    def resolve_and_validate(self, relative_path: Union[str, Path]):
        absolute_path = self.resolve_path(relative_path)

        if not os.path.exists(absolute_path):
            raise FileNotFoundError(f"{absolute_path} does not exist")

        return absolute_path

    def change_base_directory(self, new_base: Union[str, Path]):
        self.base_directory = os.path.abspath(str(new_base))





