import vlc
import time
from VideoData import VideoData



class VideoPlayer:
    def __init__(self, video_data):
        self.video_data = video_data
    def play_file(self, file: str):
        """Play the video file asynchronously."""
        if not file or not isinstance(file, str):
            print("Error: Invalid file path.")
            return False

        try:
            player = vlc.MediaPlayer(file)
            player.play()
            time.sleep(1)  # Allow player to initialize
            while player.is_playing():
                time.sleep(1)  # Wait until the video finishes playing
            player.stop()
            return True
        except Exception as e:
            print(f"Error playing file '{file}': {e}")
            return
    def print_video(self, uuid):
        metadata = self.video_data.get_metadata(uuid)
        if metadata is not None:
            for key, value in metadata.items():
                print(f"{key}: {value}")
        else:
            print(f"No metadata found for UUID: {uuid}")

    def play_video(self, uuid, mode=0):
        metadata = self.video_data.get_metadata(uuid)
        if metadata is None:
            print(f"No metadata found for UUID: {uuid}")
            return
        file = metadata.fileName
        if mode == 0:
            self.print_video(uuid)
        elif mode == 1:
            self.print_video(uuid)
            self.play_file(file)
        elif mode == 2:
            self.play_file(file)

    def play_all_videos(self):
        for uuid in self.video_data.graph.keys():
            metadata = self.video_data.get_metadata(uuid)
            if metadata is not None:
                file = metadata.fileName
                print(f"Playing video file: {file}")
                self.play_file(file)
            else:
                print(f"No metadata found for UUID: {uuid}")