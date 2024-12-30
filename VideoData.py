import os
from tinytag import TinyTag
import math

from GrafHash import GrafHash
from ElementData import ElementData


class VideoData:
    __slots__ = ["graph"]

    def __init__(self):
        self.graph = GrafHash()

    def add_video(self, uuid: str, file: str):
        if not uuid or not file:
            return None
        #check if the file exists

        self.graph.insert_vertex(uuid, ElementData(filename=file))


    def remove_video(self, uuid: str):
        if uuid in self.graph:
            del self.graph[uuid]

    def load_metadata(self, uuid: str):
        if uuid in self.graph:
            file = self.graph[uuid].fileName
            if os.path.exists(file):
                try:
                    tag = TinyTag.get(file)
                    element = self.graph[uuid]
                    element.title = tag.title if tag.title else element.title
                    element.artist = tag.artist if tag.artist else element.artist
                    element.album = tag.album if tag.album else element.album
                    element.composer = tag.composer if hasattr(tag, 'composer') and tag.composer else element.composer
                    element.genre = tag.genre if tag.genre else element.genre
                    element.date = tag.year if tag.year else element.date
                    element.comment = tag.comment if tag.comment else element.comment
                    element.duration = int(math.ceil(tag.duration)) if tag.duration else element.duration
                    element.fileName = file
                except Exception as e:
                    print(f"Error loading metadata for UUID {uuid}: {e}")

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