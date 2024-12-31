import cfg
from VideoData import VideoData

class SearchMetadata:
    __slots__ = ['__video_data']

    def __init__(self, obj_video_data: VideoData=None):
        if not isinstance(obj_video_data, VideoData):
            raise NotImplementedError("Invalid argument: obj_video_data must be VideoData")
        self.__video_data = obj_video_data

    def __repr__(self):
        return f"SearchMetadata(video_data={repr(self.__video_data)})"

    def duration(self, min_duration: int, max_duration: int) -> list:
        result = []
        if not isinstance(min_duration, (int, float)) or not isinstance(max_duration, (int, float)):
            return result
        for uuid in self.__video_data.graph.keys():
            duration = self.__video_data.get_duration(uuid)
            print(f"UUID: {uuid}, Duration: {duration}")
            if duration is not None and min_duration <= int(duration) <= max_duration:
                result.append(uuid)
        return result

    def title(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            print("Error: sub is not a string")
            return result
        sub = sub.lower()
        for uuid in self.__video_data.graph.keys():
            title = self.__video_data.get_title(uuid)
            print(f"UUID: {uuid}, Title: {title}")
            if title and sub in title.lower():
                result.append(uuid)
        return result

    def album(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data.graph.keys():
            album = self.__video_data.get_album(uuid)
            print(f"UUID: {uuid}, Album: {album}")
            if album and sub in album.lower():
                result.append(uuid)
        return result

    def artist(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data.graph.keys():
            artist = self.__video_data.get_artist(uuid)
            print(f"UUID: {uuid}, Artist: {artist}")
            if artist and sub in artist.lower():
                result.append(uuid)
        return result

    def composer(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data.graph.keys():
            composer = self.__video_data.get_composer(uuid)
            print(f"UUID: {uuid}, Composer: {composer}")
            if composer and sub in composer.lower():
                result.append(uuid)
        return result

    def genre(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data.graph.keys():
            genre = self.__video_data.get_genre(uuid)
            print(f"UUID: {uuid}, Genre: {genre}")
            if genre and sub in genre.lower():
                result.append(uuid)
        return result

    def date(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data.graph.keys():
            date = self.__video_data.get_date(uuid)
            print(f"UUID: {uuid}, Date: {date}")  # Agregar impresión de depuración
            if date and sub in str(date).lower():
                result.append(uuid)
        return result

    def comment(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data.graph.keys():
            comment = self.__video_data.get_comment(uuid)
            print(f"UUID: {uuid}, Comment: {comment}")  # Agregar impresión de depuración
            if comment and sub in comment.lower():
                result.append(uuid)
        return result

    def and_operator(self, list1: list, list2: list) -> list:
        """Return the intersection of two lists."""
        if not list1 or not list2:
            return []
        return list(set(list1) & set(list2))

    def or_operator(self, list1: list, list2: list) -> list:
        """Return the union of two lists."""
        if not list1 and not list2:
            return []
        return list(set(list1) | set(list2))

    def complex_search(self, filters: dict) -> list:
        """Search with multiple filters applied."""
        if not filters:
            return []

        results = set(self.__video_data)  # Start with all videos
        for field, value in filters.items():
            if hasattr(self, field):
                method = getattr(self, field)
                result = method(value)
                # Use intersection to filter results based on all applied filters
                results &= set(result)
        return list(results)

    def debug_test_261(self):
        return True  # This will enable additional debug information for Test 26.1

    def debug_test_262(self):
        return True  # This will enable additional debug information for Test 26.2

    def __str__(self):
        return f"SearchMetadata object for VideoData with {len(self.video_data)} videos"


