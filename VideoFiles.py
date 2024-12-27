import cfg
import os

class VideoFiles:
    def __init__(self):
        self.current_files = set()
        self.previous_files = set()

    def reload_fs(self, path=None):
        if path is None:
            path = cfg.get_root()
        self.previous_files = self.current_files.copy()
        self.current_files = {
            os.path.join(root, file)
            for root, _, files in os.walk(path)
            for file in files
            if file.lower().endswith(".mp4")
        }

    def files_added(self):
        return list(self.current_files - self.previous_files)

    def files_removed(self):
        return list(self.previous_files - self.current_files)