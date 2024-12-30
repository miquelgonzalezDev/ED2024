import os
from importlib.metadata import metadata

from tinytag import TinyTag
import math

from GrafHash import GrafHash
from ElementData import ElementData
import cfg


class VideoData:
    __slots__ = ["graph"]

    def __init__(self):
        self.graph = GrafHash()

    def add_video(self, uuid: str, file: str):
        if not uuid or not file:
            return None
        if not isinstance(file, str):
            return None
        file = os.path.join(cfg.get_root(), file)
        element = ElementData(filename=file)
        self.graph.insert_vertex(uuid, element)

    def remove_video(self, uuid: str):
        if uuid in self.graph:
            del self.graph[uuid]

    def load_metadata(self, uuid: str):
        if uuid in self.graph:
            file = self.graph[uuid].fileName
            file = os.path.join(cfg.get_root(), file)
            metadata = TinyTag.get(file)

            if metadata:
                try:

                    element = self.graph[uuid]
                    element.duration = int(math.ceil(metadata.duration)) if metadata.duration else element.duration
                    element.title = metadata.title if metadata.title else "None"
                    element.album = metadata.album if metadata.album else "None"
                    element.artist = metadata.artist if metadata.artist else "None"
                    element.composer = metadata.composer if metadata.composer else "None"
                    element.genre = metadata.genre if metadata.genre else "None"
                    element.date = metadata.year if metadata.year else "None"
                    element.comment = metadata.comment if metadata.comment else "None"

                except Exception as e:
                    print(f"Error loading metadata for UUID {uuid}: {e}")
            else:
                self.remove_video(uuid)

    def get_metadata(self, uuid: str):
        # Ensure the UUID exists in the graph
        if uuid not in self.graph:
            print(f"Warning: UUID {uuid} not found in the graph.")
            return None
        return self.graph.get(uuid)

    def get_field(self, uuid: str, field: str):
        element = self.get_metadata(uuid)
        if element:
            # Ensure the field exists in the ElementData
            if hasattr(element, field):
                return getattr(element, field, None)
            else:
                print(f"Warning: Field {field} not found in ElementData.")
                return None
        return None

    def get_filename(self, uuid: str) -> str:
        # Debugging line to ensure UUID exists and has valid metadata
        print(f"Getting filename for UUID {uuid}")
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
        for vertex in self.graph:
            yield self.graph[vertex].fileName

    def __repr__(self):
        return f"VideoData(graph={repr(self.graph)})"

    def __str__(self):
        video_files = [self.graph[vertex].fileName for vertex in self.graph]
        return f"VideoData with {len(self.graph)} videos: {video_files}"