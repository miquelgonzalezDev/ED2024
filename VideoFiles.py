import cfg
import os

class VideoFiles:
    def __init__(self):
        self.current_files = set()
        self.previous_files = set()

    def reload_fs(self, path: str):
        """Recarga la lista de archivos MP4 desde el sistema de archivos."""
        self.previous_files = self.current_files.copy()
        self.current_files = set()
        for root, _, files in os.walk(path):
            for file in files:
                if file.lower().endswith('.mp4'):
                    relative_path = cfg.get_canonical_pathfile(os.path.join(root, file))
                    self.current_files.add(relative_path)

    def files_added(self) -> list:
        """Retorna una lista de archivos que se han añadido desde la última recarga."""
        return list(self.current_files - self.previous_files)

    def files_removed(self) -> list:
        """Retorna una lista de archivos que se han eliminado desde la última recarga."""
        return list(self.previous_files - self.current_files)

    def __str__(self):
        return str(self.current_files)
    def __iter__(self):
        return iter(self.current_files)
    def __len__(self):
        return len(self.current_files)