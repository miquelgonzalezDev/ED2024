import vlc
import time


class VideoPlayer:
    def __init__(self, video_data):
        self.video_data = video_data  # Assumes video_data is an instance of VideoData
    
    def __repr__(self):
        return f"VideoPlayer(video_data={repr(self.video_data)})"

    def print_video(self, uuid: str):
        if not uuid:
            return

        if uuid not in self.video_data.data:
            print(f"Error: UUID '{uuid}' does not exist.")
            return

        metadata = self.video_data.data[uuid]["metadata"]
        if not metadata:
            print(f"No metadata available for UUID '{uuid}'.")
            return

        print("Video Metadata:")
        for field, value in metadata.items():
            print(f"{field.capitalize()}: {value}")
        return metadata

    def play_file(self, file: str):
        """Play the video file asynchronously."""
        if not file or not isinstance(file, str):
            print("Error: Invalid file path.")
            return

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

    def play_video(self, uuid: str, mode: int):
        if uuid not in self.video_data.data:
            print(f"Error: UUID '{uuid}' does not exist.")
            return

        file = self.video_data.data[uuid]["file"]
        if not file:
            print(f"Error: No file associated with UUID '{uuid}'.")
            return

        if mode == 0:
            return self.print_video(uuid)
        elif mode == 1:
            self.print_video(uuid)
            return self.play_file(file)
        elif mode == 2:
            return self.play_file(file)
        else:
            print(f"Error: Invalid mode '{mode}'.")
            return None