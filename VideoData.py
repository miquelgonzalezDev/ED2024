import os
from tinytag import TinyTag
import math

from GrafHash import GrafHash
from ElementData import ElementData

class VideoData:
    def __init__(self):
        self.graph = GrafHash()

    def add_video(self, uuid: str, file: str):
        if not uuid or not file:
            return
        element = ElementData(filename=file)
        self.graph.insert_vertex(uuid, element)

    def remove_video(self, uuid: str):
        if uuid in self.graph:
            del self.graph[uuid]
    
    def load_metadata(self, uuid: str):
        if uuid in self.graph:
            file = self.graph[uuid].fileName
            if os.path.exists(file):
                try:
                    tag = TinyTag.get(file)
                    element = ElementData(
                        title=tag.title if tag.title else "",
                        artist=tag.artist if tag.artist else "",
                        album=tag.album if tag.album else "",
                        composer=tag.composer if hasattr(tag, 'composer') and tag.composer else "",
                        genre=tag.genre if tag.genre else "",
                        date=tag.year if tag.year else "",
                        comment=tag.comment if tag.comment else "",
                        duration=int(math.ceil(tag.duration)) if tag.duration else 0,
                        filename=file
                    )
                    self.graph.insert_vertex(uuid, element)
                except Exception as e:
                    print(f"Error loading metadata for UUID {uuid}: {e}")

    def get_metadata(self, uuid: str):
        return self.graph.get(uuid)

    def get_field(self, uuid: str, field: str):
        element = self.get_metadata(uuid)
        if element:
            return getattr(element, field, None)
        return None

    def get_filename(self, uuid: str) -> str:
        return self.get_field(uuid, "fileName")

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
        return len(self.graph)
    
    def __iter__(self):
        # The iterator now returns the file paths of the videos
        for vertex in self.graph:
            yield self.graph[vertex].fileName
    
    def __repr__(self):
        return f"VideoData(graph={repr(self.graph)})"