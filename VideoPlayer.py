import cfg
import uuid
import eyed3


class VideoPlayer:

    def __init__(self, video_data=None, video_id = None):
        self.video_data = video_data
        self.video_id = video_id


    def print_video(self, uuid:str):
        title = self.video_data.get_title(uuid)
        genre = self.video_data.get_genre(uuid)
        duration = self.video_data.get_duration(uuid)
        artist = self.video_data.get_artist(uuid)
        composer = self.video_data.get_composer(uuid)
        date = self.video_data.get_date(uuid)
        album = self.video_data.get_album(uuid)
        comment = self.video_data.get_comment(uuid)

        print("Title:", title)
        print("Genre:", genre)
        print("Duration:", duration)
        print("Artist:", artist)
        print("Date:", date)
        print("Composer:", composer)
        print("Album:", album)
        print("Comment:", comment)

    def play_file(self, file:str):
        print("Loading file:", file)
        pass

    def play_video(self, uuid:str, mode:int):
        if mode == 0:
            self.print_video(uuid)
        elif mode == 1:
            file = self.video_data.metadata[uuid]["file"]
            self.play_file(file)
        elif mode == 2:
            video = self.video_data.metadata[uuid]["file"]
            print("Playing video:", video)


