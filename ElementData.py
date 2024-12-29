class ElementData:
    __slots__ = "__fileName", "__title", "__artist", "__album", "__composer", "__genre", "__date", "__comment", "__duration"

    def __init__(self, title="", artist="", album="", composer="", genre="", date="", comment="", duration="", filename=""):
        if not filename:
            raise ValueError("Filename is required")
        self.__fileName = filename
        self.__title = title
        self.__artist = artist
        self.__album = album
        self.__composer = composer
        self.__genre = genre
        self.__date = date
        self.__comment = comment
        self.__duration = duration
    def items(self):
        return {
            "title": self.title,
            "artist": self.artist,
            "album": self.album,
            "composer": self.composer,
            "genre": self.genre,
            "date": self.date,
            "comment": self.comment,
            "duration": self.duration,
            "filename": self.fileName
        }.items()
    def __hash__(self):
        return hash(self.__fileName)

    def __eq__(self, other):
        if not isinstance(other, ElementData):
            return NotImplemented
        return self.__fileName == other.__fileName

    def __ne__(self, other):
        return not self.__eq__(other)

    def __iter__(self):
        return iter((self.__title, self.__artist, self.__album, self.__composer,
                     self.__genre, self.__date, self.__comment, self.__duration, self.__fileName))

    def __lt__(self, other):
        if not isinstance(other, ElementData):
            return NotImplemented
        return self.__fileName < other.__fileName

    def __repr__(self):
        return f"ElementData(filename={self.__fileName}, title={self.__title}, artist={self.__artist}, album={self.__album})"

    @property
    def fileName(self) -> str:
        return self.__fileName

    @fileName.setter
    def fileName(self, new_filename: str):
        raise ValueError("Cannot change the filename after it has been set")

    @property
    def title(self) -> str:
        return self.__title

    @title.setter
    def title(self, newTitle: str):
        self.__title = newTitle

    @property
    def artist(self) -> str:
        return self.__artist

    @artist.setter
    def artist(self, newArtist: str):
        self.__artist = newArtist

    @property
    def album(self) -> str:
        return self.__album

    @album.setter
    def album(self, newAlbum: str):
        self.__album = newAlbum

    @property
    def composer(self) -> str:
        return self.__composer

    @composer.setter
    def composer(self, newComposer: str):
        self.__composer = newComposer

    @property
    def genre(self) -> str:
        return self.__genre

    @genre.setter
    def genre(self, newGenre: str):
        self.__genre = newGenre

    @property
    def date(self) -> str:
        return self.__date

    @date.setter
    def date(self, newDate: str):
        self.__date = newDate

    @property
    def comment(self) -> str:
        return self.__comment

    @comment.setter
    def comment(self, newComment: str):
        self.__comment = newComment

    @property
    def duration(self) -> int:
        return self.__duration

    @duration.setter
    def duration(self, newDuration: int):
        self.__duration = newDuration