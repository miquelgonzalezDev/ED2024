import cfg
import uuid

class VideoID:
    __slots__ = ['__fileUUID']

    def __init__(self):
        self.__fileUUID = {}
    
    def __repr__(self):
        return f"VideoID({self.__fileUUID})"  # Representing file UUIDs

    def __len__(self) -> int:
        return len(self.__fileUUID)

    def __str__(self) -> str:
        return str(self.__fileUUID)

    def __iter__(self):
        return iter(self.__fileUUID)

    def generate_uuid(self, file: str) -> str:
        canonical_path = cfg.get_canonical_pathfile(file)
        file_uuid = uuid.uuid5(uuid.NAMESPACE_URL, canonical_path)
        if str(file_uuid) in self.__fileUUID.values():
            print("ERROR: UUID ya existente")
            return None
        self.__fileUUID[canonical_path] = str(file_uuid)
        return str(file_uuid)

    def get_uuid(self, file: str) -> str:
        return self.__fileUUID.get(cfg.get_canonical_pathfile(file), None)

    def remove_uuid(self, uuid_str: str):
        for file, uuid2 in list(self.__fileUUID.items()):
            if uuid2 == uuid_str:
                del self.__fileUUID[file]
                break