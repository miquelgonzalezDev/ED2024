# PlayList.py
import os
import cfg
from VideoID import VideoID
from VideoPlayer import VideoPlayer

class PlayList:
    __slots__ = ["__video_id", "__video_player", "__videos"]

    def __init__(self, obj_video_id: VideoID = None, obj_video_player: VideoPlayer = None):
        if not isinstance(obj_video_id, VideoID) or not isinstance(obj_video_player, VideoPlayer):
            raise NotImplementedError("Invalid arguments: obj_video_id must be VideoID and obj_video_player must be VideoPlayer")
        self.__video_id = obj_video_id
        self.__video_player = obj_video_player
        self.__videos = []

    def load_file(self, file: str):
        if not file.endswith('.m3u'):
            return
        try:
            self.__videos = []
            with open(file, 'r', encoding='utf-8', errors='ignore') as f:
                change = False
                for line in f:
                    line = line.strip()
                    videoname = line
                    print(videoname)
                    if line.endswith(".mp4"):
                        uuid = self.__video_id.get_uuid(videoname)
                        if uuid:
                            if uuid not in self.__videos:
                                self.__videos.append(uuid)
                                change = True
                if not change:
                    return
        except FileNotFoundError:
            raise FileNotFoundError(f"El fitxer {file} no es va trobar.")
        except Exception as e:
            print(f"Unexpected error reading M3U file: {e}")

    def play(self, mode=0):
        if not self.__videos:
            print("The playlist is empty. No videos to play.")
            return
        for uuid in self.__videos:
            self.__video_player.play_video(uuid, mode)

    def add_video_at_end(self, uuid: str):
        self.__videos.append(uuid)

    def remove_first_video(self):
        if self.__videos:
            self.__videos.pop(0)
        else:
            print("The playlist is empty. No video to remove.")

    def remove_last_video(self):
        if self.__videos:
            self.__videos.pop()
        else:
            print("The playlist is empty. No video to remove.")

    def read_list(self, p_llista: list):
        if not p_llista:
            return
        self.__videos = []
        for uuid in p_llista:
            if not isinstance(uuid, str):
                continue
            if uuid not in self.__videos:
                self.__videos.append(uuid)

    def __len__(self):
        return len(self.__videos)

    def __getitem__(self, index):
        return self.__videos[index]
    def __str__(self):
        return f"PlayList with {len(self.__videos)} videos: {self.__videos}"

    def __repr__(self):
        return f"PlayList({self.__videos})"

    def __iter__(self):
        return iter(self.__videos)