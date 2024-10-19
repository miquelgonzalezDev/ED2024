import cfg

class VideoID:
    def __init__(self):
        self.uuid_map = {}

    def generate_uuid(self, file_path: str) -> str:
        """Genera un identificador único a partir del nombre del archivo."""
        canonical_path = cfg.get_canonical_pathfile(file_path)
        uuid = cfg.get_uuid(canonical_path)
        self.uuid_map[canonical_path] = uuid
        return uuid

    def get_uuid(self, file_path: str) -> str:
        """Retorna el UUID d'un path."""
        canonical_path = cfg.get_canonical_pathfile(file_path)
        return self.uuid_map.get(canonical_path, "")

    def remove_uuid(self, uuid: str) -> bool:
        """Elimina el UUID d'un path."""
        for path, stored_uuid in list(self.uuid_map.items()):
            if stored_uuid == uuid:
                del self.uuid_map[path]
                return True
        return False
    @property
    def uuids(self):
        return self.uuid_map

    def __str__(self):
        return str(self.uuid_map)
    def __iter__(self):
        return iter(self.uuid_map)
    def __len__(self):
        return len(self.uuid_map)