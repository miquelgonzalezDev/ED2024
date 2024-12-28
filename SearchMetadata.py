import cfg
from VideoData import VideoData

class SearchMetadata:
    def __init__(self, video_data: VideoData):
        self.video_data = video_data
    
    def __repr__(self):
        return f"SearchMetadata(video_data={repr(self.video_data)})"

    def duration(self, min_duration: int, max_duration: int) -> list:
        result = []
        if not isinstance(min_duration, (int, float)) or not isinstance(max_duration, (int, float)):
            return result
        for uuid in self.video_data:
            duration = self.video_data.get_duration(uuid)
            if duration is not None and min_duration <= duration <= max_duration:
                result.append(uuid)
        return result

    def title(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.video_data:
            title = self.video_data.get_title(uuid)
            if title and sub in title.lower():
                result.append(uuid)
        return result

    def album(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.video_data:
            album = self.video_data.get_album(uuid)
            if album and sub in album.lower():
                result.append(uuid)
        return result

    def artist(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.video_data:
            artist = self.video_data.get_artist(uuid)
            if artist and sub in artist.lower():
                result.append(uuid)
        return result

    def composer(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.video_data:
            composer = self.video_data.get_composer(uuid)
            if composer and sub in composer.lower():
                result.append(uuid)
        return result

    def genre(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.video_data:
            genre = self.video_data.get_genre(uuid)
            if genre and sub in genre.lower():
                result.append(uuid)
        return result

    def date(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.video_data:
            date = self.video_data.get_date(uuid)
            if date and sub in str(date).lower():
                result.append(uuid)
        return result

    def comment(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.video_data:
            comment = self.video_data.get_comment(uuid)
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
        
        results = set(self.video_data)  # Start with all videos
        for field, value in filters.items():
            if hasattr(self, field):
                method = getattr(self, field)
                result = method(value)
                # Use intersection to filter results based on all applied filters
                results &= set(result)
        return list(results)
        
    def debug_test_261():
        return True
        
    def debug_test_262():
        return True
