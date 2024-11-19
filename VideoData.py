# -*- coding: utf-8 -*-
"""
VideoData.py : ** REQUIRED ** El vostre codi de la classe VideoData.
"""
import os
from tinytag import TinyTag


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

    def add_video(self, uuid: str, file: str):
        """Add a video entry with its file path but without metadata."""
        self.data[uuid] = {
            "file": file,
            "metadata": {field: None for field in self.REQUIRED_FIELDS},
        }

    def remove_video(self, uuid: str):
        """Remove a video entry."""
        self.data.pop(uuid, None)  # Safely remove without raising an error

    def load_metadata(self, uuid: str):
        """Load metadata from the MP4 file."""
        if uuid not in self.data:
            return  # Gracefully handle missing UUID

        file = self.data[uuid]["file"]
        if not os.path.exists(file):
            # If file is missing, set metadata to None and return
            self.data[uuid]["metadata"] = {field: None for field in self.REQUIRED_FIELDS}
            return

        try:
            tag = TinyTag.get(file)
            metadata = {
                "duration": str(int(tag.duration)) if tag.duration else None,
                "title": tag.title if tag.title else None,
                "album": tag.album if tag.album else None,
                "artist": tag.artist if tag.artist else None,
                "composer": tag.composer if tag.composer else None,
                "genre": ",".join(tag.genre.split(";")) if tag.genre else None,
                "date": tag.year if tag.year else None,
                "comment": tag.comment if tag.comment else None,
            }
            self.data[uuid]["metadata"] = metadata
        except Exception:
            # In case of errors, set metadata to None
            self.data[uuid]["metadata"] = {field: None for field in self.REQUIRED_FIELDS}

    def get_metadata(self, uuid: str):
        """Get the metadata dictionary for a video."""
        return self.data.get(uuid, {}).get("metadata")

    def get_field(self, uuid: str, field: str):
        """Retrieve a specific metadata field."""
        return self.get_metadata(uuid).get(field) if self.get_metadata(uuid) else None

    def get_filename(self, uuid: str) -> str:
        """Retrieve the file path for a video."""
        return self.data.get(uuid, {}).get("file")

    # Convenience methods for specific metadata fields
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

    def __str__(self):
        return f"VideoData with {len(self.data)} videos."
