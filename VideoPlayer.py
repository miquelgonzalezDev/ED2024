# VideoPlayer.py
import vlc
import time
from VideoData import VideoData

class VideoPlayer:
    __slots__ = ["__video_data"]

    def __init__(self, video_data: VideoData = None):
        if not isinstance(video_data, VideoData):
            raise NotImplementedError("Invalid argument: video_data must be VideoData")
        self.__video_data = video_data

    def __repr__(self):
        return f"VideoPlayer(video_data={repr(self.__video_data)})"

    def print_video(self, uuid: str):
        if not uuid:
            print("Error: UUID is empty.")
            return
        if uuid not in self.__video_data._VideoData__graph:
            print(f"Error: UUID '{uuid}' does not exist.")
            return
        metadata = self.__video_data.get_metadata(uuid)
        print(metadata)
        if not metadata:
            print(f"No metadata available for UUID '{uuid}'.")
            return
        print("Video Metadata:")
        properties = ['fileName', 'title', 'artist', 'album', 'composer', 'genre', 'date', 'duration', 'comment']
        for prop in properties:
            if hasattr(metadata, prop):
                value = getattr(metadata, prop)
                print(f"{prop.capitalize()}: {value}")
        return metadata

    def play_file(self, file: str):
        if not file or not isinstance(file, str):
            print("Error: Invalid file path.")
            return False
        try:
            player = vlc.MediaPlayer(file)
            player.play()
            time.sleep(1)
            while player.is_playing():
                time.sleep(1)
            player.stop()
            return True
        except Exception as e:
            print(f"Error playing file '{file}': {e}")
            return

    def play_video(self, uuid: str, mode: int):
        if uuid not in self.__video_data._VideoData__graph:
            print(f"Error: UUID '{uuid}' does not exist.")
            return
        file = self.__video_data.get_filename(uuid)
        if not file:
            print(f"Error: No file associated with UUID '{uuid}'.")
            return
        if mode == 0:
            return self.play_all_videos()
        elif mode == 1:
            self.print_video(uuid)
            return self.play_file(file)
        elif mode == 2:
            return self.play_file(file)
        else:
            print(f"Error: Invalid mode '{mode}'.")
            return None

    def play_all_videos(self):
        if not self.__video_data._VideoData__graph:
            print("No videos to play.")
            return
        for uuid in self.__video_data._VideoData__graph:
            file = self.__video_data.get_filename(uuid)
            if file:
                print(f"Playing video: {uuid}")
                self.play_file(file)
            else:
                print(f"Error: No file associated with UUID '{uuid}'.")
        return True