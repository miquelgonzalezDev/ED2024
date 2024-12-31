# VideoData.py
import os
from tinytag import TinyTag
import math
from collections import deque

from GrafHash import GrafHash
from ElementData import ElementData
import cfg


class VideoData:
    __slots__ = ["__graph"]

    def __init__(self):
        self.__graph = GrafHash()

    def add_video(self, uuid: str, file: str):
        if not uuid or not file:
            return None
        if not isinstance(file, str):
            return None
        file = os.path.join(cfg.get_root(), file)
        element = ElementData(filename=file)
        self.__graph.insert_vertex(uuid, element)

    def remove_video(self, uuid: str):
        if uuid in self.__graph:
            del self.__graph[uuid]

    def load_metadata(self, uuid: str):
        if uuid in self.__graph:
            file = self.__graph[uuid].fileName
            file = os.path.join(cfg.get_root(), file)
            metadata = TinyTag.get(file)

            if metadata:
                try:
                    element = self.__graph[uuid]
                    element.duration = int(math.ceil(metadata.duration)) if metadata.duration else element.duration
                    element.title = metadata.title if metadata.title else "None"
                    element.album = metadata.album if metadata.album else "None"
                    element.artist = metadata.artist if metadata.artist else "None"
                    element.composer = metadata.composer if metadata.composer else "None"
                    element.genre = metadata.genre if metadata.genre else "None"
                    element.date = metadata.year if metadata.year else "None"
                    element.comment = metadata.comment if metadata.comment else "None"
                    element.fileName = metadata.file_name
                except Exception as e:
                    print(f"Error loading metadata for UUID {uuid}: {e}")
            else:
                self.remove_video(uuid)

    def get_metadata(self, uuid: str):
        if uuid not in self.__graph:
            print(f"Warning: UUID {uuid} not found in the graph.")
            return None
        return self.__graph.get(uuid)

    def get_field(self, uuid: str, field: str):
        element = self.get_metadata(uuid)
        if element:
            if hasattr(element, field):
                return getattr(element, field, None)
            else:
                print(f"Warning: Field {field} not found in ElementData.")
                return None
        return None

    def get_filename(self, uuid: str) -> str:
        print(f"Getting filename for UUID {uuid}")
        if uuid in self.__graph:
            file = self.__graph[uuid].fileName
            return os.path.join(cfg.get_root(), file)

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

    def read_playlist(self, obj_playlist):
        for i in range(len(obj_playlist) - 1):
            n1 = obj_playlist[i]
            n2 = obj_playlist[i + 1]
            if n1 in self.__graph and n2 in self.__graph:
                if n2 in self.__graph.edges_out(n1):
                    self.__graph.insert_edge(n1, n2, self.__graph.edges_out(n1)[n2] + 1)
                else:
                    self.__graph.insert_edge(n1, n2, 1)

    def get_video_rank(self, uuid: str) -> int:
        if uuid not in self.__graph:
            return 0
        rank = 0
        for neighbor, weight in self.__graph.edges_out(uuid).items():
            rank += weight
        for neighbor, weight in self.__graph.edges_in(uuid).items():
            rank += weight
        return rank

    def get_next_videos(self, uuid: str):
        if uuid not in self.__graph:
            return iter([])
        return iter(self.__graph.edges_out(uuid).items())

    def get_previous_videos(self, uuid: str):
        if uuid not in self.__graph:
            return iter([])
        return iter(self.__graph.edges_in(uuid).items())

    def get_video_distance(self, uuid1: str, uuid2: str) -> (int, int):
        if uuid1 not in self.__graph or uuid2 not in self.__graph:
            return (0, 0)

        from collections import deque

        queue = deque([(uuid1, 0, 0)])  # (current_node, total_edges, total_weight)
        visited = set()

        while queue:
            current_node, total_edges, total_weight = queue.popleft()
            print(f"Visiting node: {current_node}, Total edges: {total_edges}, Total weight: {total_weight}")

            if current_node == uuid2:
                return (total_edges, total_weight)

            if current_node not in visited:
                visited.add(current_node)
                for neighbor, weight in self.__graph.edges_out(current_node).items():
                    if neighbor not in visited:
                        print(f"Adding neighbor: {neighbor}, Edge weight: {weight}")
                        queue.append((neighbor, total_edges + 1, total_weight + weight))

        return (0, 0)  # No path exists
    def __len__(self):
        return len(self.__graph)

    def __iter__(self):
        for vertex in self.__graph:
            yield self.__graph[vertex].fileName

    def __repr__(self):
        return f"VideoData(graph={repr(self.__graph)})"

    def __str__(self):
        video_files = [self.__graph[vertex].fileName for vertex in self.__graph]
        return f"VideoData with {len(self.__graph)} videos: {video_files}"