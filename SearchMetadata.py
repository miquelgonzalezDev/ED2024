# SearchMetadata.py
from VideoData import VideoData

class SearchMetadata:
    __slots__ = ['__video_data']

    def __init__(self, obj_video_data: VideoData=None):
        try:
            if not isinstance(obj_video_data, VideoData):
                raise TypeError
            self.__video_data = obj_video_data
        except TypeError:
            raise NotImplementedError("Invalid argument: obj_video_data must be VideoData")
    def __repr__(self):
        return f"SearchMetadata(video_data={repr(self.__video_data)})"

    def duration(self, min_duration: int, max_duration: int) -> list:
        result = []
        if not isinstance(min_duration, (int, float)) or not isinstance(max_duration, (int, float)):
            return result
        for uuid in self.__video_data._VideoData__graph.keys():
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
        for uuid in self.__video_data._VideoData__graph.keys():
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
        for uuid in self.__video_data._VideoData__graph.keys():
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
        for uuid in self.__video_data._VideoData__graph.keys():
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
        for uuid in self.__video_data._VideoData__graph.keys():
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
        for uuid in self.__video_data._VideoData__graph.keys():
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
        for uuid in self.__video_data._VideoData__graph.keys():
            date = self.__video_data.get_date(uuid)
            print(f"UUID: {uuid}, Date: {date}")
            if date and sub in str(date).lower():
                result.append(uuid)
        return result

    def comment(self, sub: str) -> list:
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data._VideoData__graph.keys():
            comment = self.__video_data.get_comment(uuid)
            print(f"UUID: {uuid}, Comment: {comment}")
            if comment and sub in comment.lower():
                result.append(uuid)
        return result

    def and_operator(self, list1: list, list2: list) -> list:
        if not list1 or not list2:
            return []
        return list(set(list1) & set(list2))

    def or_operator(self, list1: list, list2: list) -> list:
        if not list1 and not list2:
            return []
        return list(set(list1) | set(list2))

    def complex_search(self, filters: dict) -> list:
        if not filters:
            return []
        results = set(self.__video_data._VideoData__graph)  # Start with all videos
        for field, value in filters.items():
            if hasattr(self, field):
                method = getattr(self, field)
                result = method(value)
                results &= set(result)
        return list(results)

    def debug_test_261(self):
        return True

    def debug_test_262(self):
        return True

    def get_similar(self, uuid: str, max_list: int) -> list:
        if uuid not in self.__video_data._VideoData__graph:
            return []

        similarities = []
        for other_uuid in self.__video_data._VideoData__graph:
            if other_uuid == uuid:
                continue

            AB_nodes, AB_value = self.__video_data.get_video_distance(uuid, other_uuid)
            BA_nodes, BA_value = self.__video_data.get_video_distance(other_uuid, uuid)

            AB = (AB_value / AB_nodes) * (self.__video_data.get_video_rank(uuid) / 2) if AB_nodes != 0 else 0
            BA = (BA_value / BA_nodes) * (self.__video_data.get_video_rank(other_uuid) / 2) if BA_nodes != 0 else 0

            similarity = AB + BA
            similarities.append((other_uuid, similarity))

        similarities.sort(key=lambda x: (-x[1], x[0]))
        return [uuid for uuid, _ in similarities[:min(max_list, 25)]]

        def get_auto_play(self, length: int) -> list:
            if length <= 0:
                return []

            # Obtenir els N vídeos amb major ranking
            ranked_videos = sorted(
                self.__video_data._VideoData__graph.keys(),
                key=lambda uuid: (-self.__video_data.get_video_rank(uuid), uuid)
            )[:length]

            # Cercar els N/2 més similars a cadascun
            similar_videos = set()
            for uuid in ranked_videos:
                similar_videos.update(self.get_similar(uuid, length // 2))

            # Unir i limitar la llista a 25 elements
            total_videos = list(set(ranked_videos).union(similar_videos))[:25]

            # Calcular semblances entre vídeos
            similarities = {uuid: 0 for uuid in total_videos}
            for i in total_videos:
                for j in total_videos:
                    if i != j:
                        AB_nodes, AB_value = self.__video_data.get_video_distance(i, j)
                        BA_nodes, BA_value = self.__video_data.get_video_distance(j, i)

                        AB = (AB_value / AB_nodes) * (self.__video_data.get_video_rank(i) / 2) if AB_nodes != 0 else 0
                        BA = (BA_value / BA_nodes) * (self.__video_data.get_video_rank(j) / 2) if BA_nodes != 0 else 0

                        similarities[i] += AB + BA

            # Ordenar per semblança individual
            sorted_videos = sorted(
                similarities.items(),
                key=lambda x: (-x[1], x[0])
            )[:length]

            # Retornar la llista final
            return [uuid for uuid, _ in sorted_videos] + [None] * (length - len(sorted_videos))
    def __str__(self):
        return f"SearchMetadata object for VideoData with {len(self.__video_data)} videos"