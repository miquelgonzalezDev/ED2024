import os
import cfg
from VideoID import VideoID
from VideoPlayer import VideoPlayer

class PlayList:
    def __init__(self, video_id: VideoID, video_player: VideoPlayer):
        self.video_id = video_id
        self.video_player = video_player
        self.videos = []  # List of UUIDs

    def load_file(self, file: str):
        """Load an M3U file and populate the playlist with valid video UUIDs."""
        if not file:
            return

        if not os.path.exists(file):
            raise FileNotFoundError(f"The file '{file}' does not exist.")

        try:
            with open(file, "r", encoding="utf-8") as f:
                new_videos = []
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and line.endswith(".mp4"):
                        # Paths in M3U files are relative to ROOT_DIR
                        full_path = os.path.join(cfg.get_root(), line)
                        canonical_path = cfg.get_canonical_pathfile(full_path)
                        # Get the UUID of the file
                        uuid = self.video_id.get_uuid(canonical_path)
                        if uuid:
                            new_videos.append(uuid)
                # Replace current playlist with new videos
                self.videos = new_videos
        except Exception as e:
            print(f"Unexpected error: {e}")

    def play(self, mode=0):
        """Play all videos in the playlist."""
        if not self.videos:
            print("The playlist is empty. No videos to play.")
            return

        for uuid in self.videos:
            self.video_player.play_video(uuid, mode)

    def add_video_at_end(self, uuid: str):
        """Add a video to the end of the playlist."""
        if uuid not in self.videos:
            self.videos.append(uuid)
        else:
            return

    def remove_first_video(self):
        """Remove the first video in the playlist."""
        if self.videos:
            self.videos.pop(0)
        else:
            print("The playlist is empty. No video to remove.")
            return None

    def remove_last_video(self):
        """Remove the last video in the playlist."""
        if self.videos:
            self.videos.pop()
        else:
            print("The playlist is empty. No video to remove.")
            return None

    def __len__(self):
        return len(self.videos)

    def __str__(self):
        return f"PlayList with {len(self.videos)} videos: {self.videos}"
    
    def __repr__(self):
        return f"PlayList({self.videos})"  # Representing list of video UUIDs