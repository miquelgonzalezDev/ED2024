import os
from tinytag import TinyTag
import math

class VideoData:
    REQUIRED_FIELDS = [
        "duration",
        "title",
        "album",
        "artist",
        "composer",
        "genre",
        "date",
        "comment",
    ]

    def __init__(self):
        self.data = {}
    @property
    def videos_metadata(self):
        return self.data
    def add_video(self, uuid: str, file: str):
        if not uuid or not file:
            return

        self.data[uuid] = {
            "file": file,
            "metadata": {field: None for field in self.REQUIRED_FIELDS},
        }

    def remove_video(self, uuid: str):
        if uuid in self.data:
            del self.data[uuid]

    def load_metadata(self, uuid: str):
        """Load metadata from the MP4 file."""
        if uuid in self.data:
            file = self.data[uuid]["file"]
            if os.path.exists(file):
                try:
                    tag = TinyTag.get(file)
                    metadata = {
                        "duration": int(math.ceil(tag.duration)) if tag.duration else None,
                        "title": tag.title if tag.title else None,
                        "album": tag.album if tag.album else None,
                        "artist": tag.artist if tag.artist else None,
                        "composer": tag.composer if hasattr(tag, 'composer') and tag.composer else None,
                        "genre": tag.genre if tag.genre else None,
                        "date": tag.year if tag.year else None,
                        "comment": tag.comment if tag.comment else None,
                    }
                    self.data[uuid]["metadata"] = metadata
                except Exception as e:
                    print(f"Error loading metadata for UUID {uuid}: {e}")


    def get_metadata(self, uuid: str):
        if uuid in self.data:
            return self.data.get(uuid, {}).get("metadata")
        else:
            return None

    def get_field(self, uuid: str, field: str):
        return self.get_metadata(uuid).get(field) if self.get_metadata(uuid) else None

    def get_filename(self, uuid: str) -> str:
        if uuid in self.data:

            return self.data.get(uuid, {}).get("file")
        else:
            return None

    def get_duration(self, uuid: str) -> int:
        return self.get_field(uuid, "duration")

    def get_title(self, uuid: str) -> str:
        return self.get_field(uuid, "title")

    def get_album(self, uuid: str) -> str:
        return self.get_field(uuid, "album")

    def get_artist(self, uuid: str) -> str:
        return self.get_field(uuid, "artist")

    def get_composer(self, uuid: str) -> str:
        return self.get_field(uuid, "composer")

    def get_genre(self, uuid: str) -> str:
        return self.get_field(uuid, "genre")

    def get_date(self, uuid: str) -> str:
        return self.get_field(uuid, "date")

    def get_comment(self, uuid: str) -> str:
        return self.get_field(uuid, "comment")

    def __len__(self):
        return len(self.data)


    def __iter__(self):
        return iter(self.data)
