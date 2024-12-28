import vlc
import time
from VideoData import VideoData

class VideoPlayer:
    def __init__(self, video_data: VideoData):
        try:
            self.video_data = video_data  # Assumes video_data is an instance of VideoData
        except Exception as e:
            self.video_data = None
            raise NotImplementedError(f"Error initializing VideoPlayer: {e}")
        
    def __repr__(self):
        return f"VideoPlayer(video_data={repr(self.video_data)})"

    def print_video(self, uuid: str):
        if not uuid:
            print("Error: UUID is empty.")
            return

        # Check if the video exists in the video_data
        if uuid not in self.video_data.graph:
            print(f"Error: UUID '{uuid}' does not exist.")
            return

        # Get metadata from the video_data
        metadata = self.video_data.get_metadata(uuid)
        if not metadata:
            print(f"No metadata available for UUID '{uuid}'.")
            return

        print("Video Metadata:")
        for field, value in metadata.__dict__.items():  # Print all properties of ElementData
            print(f"{field.capitalize()}: {value}")
        return metadata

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
    

    def play_video(self, uuid: str, mode: int):
        if uuid not in self.video_data.graph:
            print(f"Error: UUID '{uuid}' does not exist.")
            return

        file = self.video_data.get_filename(uuid)
        if not file:
            print(f"Error: No file associated with UUID '{uuid}'.")
            return

        # Handle the play modes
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
        """Plays all videos in the collection."""
        if not self.video_data.graph:
            print("No videos to play.")
            return

        for uuid in self.video_data.graph:
            file = self.video_data.get_filename(uuid)
            if file:
                print(f"Playing video: {uuid}")
                self.play_file(file)
            else:
                print(f"Error: No file associated with UUID '{uuid}'.")
        return True
