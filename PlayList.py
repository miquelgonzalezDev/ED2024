import os
import cfg
from VideoID import VideoID
from VideoPlayer import VideoPlayer


class PlayList:
    __slots__ = ["__video_id", "__video_player", "__videos"]

    def __init__(self, obj_video_id: VideoID, obj_video_player: VideoPlayer):
        if not isinstance(obj_video_id, VideoID) or not isinstance(obj_video_player, VideoPlayer):
            raise NotImplementedError(
                "Invalid arguments: obj_video_id must be VideoID and obj_video_player must be VideoPlayer")
        self.__video_id = obj_video_id
        self.__video_player = obj_video_player
        self.__videos = []

    def load_file(self, file: str):
        """Load an M3U file and populate the playlist with valid video UUIDs."""
        if not file:
            print("No file path provided.")
            return

        if not os.path.exists(file):
            raise FileNotFoundError(f"The file '{file}' does not exist.")
        if not file.endswith('.m3u'):
            return
        try:
            with open(file, "r", encoding="utf-8",errors="ignore") as f:
                new_videos = []
                for line in f:
                    line = line.strip()

                    # Validate if the file ends with ".mp4" and exists
                    if not line.startswith("#"):
                        if line.endswith(".mp4"):
                            VideoName = line
                            print(VideoName, "VideoName")
                            # Get the UUID for the file if it exists in the collection

                            uuid = self.__video_id.get_uuid(VideoName)
                            print(uuid, "uuid")
                            if uuid:
                                if uuid not in self.__videos:
                                    if uuid not in new_videos:# Only add if the UUID is not already in the playlist
                                        new_videos.append(uuid)
                                if uuid in self.__videos:
                                    print(f"Warning: Video with UUID '{uuid}' is already in the playlist. Skipping.")
                        else:
                            print(f"Warning: Invalid file '{line}' (not an MP4 file). Skipping.")

                # Append new videos to the existing playlist
                if new_videos:
                    print(new_videos, "new_videos")
                    self.__videos.extend(new_videos)
                    print(f"Added {len(new_videos)} new videos to the playlist.")
                else:
                    print("No valid videos found in the M3U file.")

        except Exception as e:
            print(f"Unexpected error reading M3U file: {e}")

    def play(self, mode=0):
        """Play all videos in the playlist."""
        if not self.__videos:
            print("The playlist is empty. No videos to play.")
            return

        for uuid in self.__videos:
            self.__video_player.play_video(uuid, mode)

    def add_video_at_end(self, uuid: str):
        """Add a video to the end of the playlist."""
        if uuid not in self.__videos:
            self.__videos.append(uuid)
        else:
            print(f"Video with UUID '{uuid}' is already in the playlist.")

    def remove_first_video(self):
        """Remove the first video in the playlist."""
        if self.__videos:
            self.__videos.pop(0)
        else:
            print("The playlist is empty. No video to remove.")

    def remove_last_video(self):
        """Remove the last video in the playlist."""
        if self.__videos:
            self.__videos.pop()
        else:
            print("The playlist is empty. No video to remove.")

    def __len__(self):
        return len(self.__videos)

    def __str__(self):
        return f"PlayList with {len(self.__videos)} videos: {self.__videos}"

    def __repr__(self):
        return f"PlayList({self.__videos})"  # Representing list of video UUIDs

    def __iter__(self):
        # Make PlayList iterable over the videos
        return iter(self.__videos)
