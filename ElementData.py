class ElementData:
    __slots__ = ["__fileName", "__title", "__artist", "__album", "__composer", "__genre", "__date", "__comment",
                 "__duration"]

    def __init__(self, title="", artist="", album="", composer="", genre="", date="", comment="", duration="",
                 filename=""):
        # Ensure filename is provided during initialization
        if not filename:
            raise ValueError("Filename is required")
        self.__fileName = filename  # filename is set once in __init__ and cannot be modified
        self.__title = title
        self.__artist = artist
        self.__album = album
        self.__composer = composer
        self.__genre = genre
        self.__date = date
        self.__comment = comment
        self.__duration = duration

    def __repr__(self):
        return f"ElementData(filename={self.__fileName}, title={self.__title}, artist={self.__artist}, album={self.__album})"

    def __str__(self):
        return (f"ElementData(filename={self.__fileName}, "
                f"title={self.__title}, artist={self.__artist}, "
                f"album={self.__album}, composer={self.__composer}, "
                f"genre={self.__genre}, date={self.__date}, "
                f"comment={self.__comment}, duration={self.__duration})")

    def __eq__(self, other):
        # Ensure comparison works based on filename
        if not isinstance(other, ElementData):
            return False
        return self.__fileName == other.fileName

    def __ne__(self, other):
        return not self.__eq__(other)

    def __lt__(self, other):
        return self.__fileName < other.fileName

    def __hash__(self):
        # Hash should be based only on the filename, which is immutable
        return hash(self.__fileName)

    @property
    def fileName(self) -> str:
        return self.__fileName

    @fileName.setter
    def fileName(self, new_filename: str):
        # If trying to change the filename, raise a ValueError since it's immutable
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