import os

class VideoFiles:

    def __init__(self):
        self.current_files = []
        self.previous_files = []

    def reload_fs(self, root_dir: str) -> None:
        """Recarga la lista de archivos MP4 desde el sistema de archivos."""
        self.previous_files = self.current_files[:]
        self.current_files = []

        root_dir = os.path.realpath(root_dir)
        for path, __, files in os.walk(root_dir):
            for file in files:
                if file.lower().endswith(".mp4"):
                    self.current_files.append(os.path.join(path, file))

    def files_added(self) -> list:
        """Retorna una lista de archivos que se han añadido desde la última recarga."""
        return [file for file in self.current_files if file not in self.previous_files]

    def files_removed(self) -> list:
        """Retorna una lista de archivos que se han eliminado desde la última recarga."""
        return [file for file in self.previous_files if file not in self.current_files]

    def current_files_iter(self) -> iter:
        return iter(self.current_files)

    def previous_files_iter(self) -> iter:
        return iter(self.previous_files)

    def __str__(self) -> str:
        return str(self.current_files)

    def __len__(self) -> int:
        return len(self.current_files)
