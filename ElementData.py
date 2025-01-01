class ElementData:
    __slots__ = ["__fileName", "__title", "__artist", "__album", "__composer", "__genre", "__date", "__comment",
                 "__duration"]

    def __init__(self, title="", artist="", album="", composer="", genre="", date="", comment="", duration="",
                 filename=""):
        """
        Inicializa los datos de un video (título, artista, álbum, etc.) y asegura que el nombre del archivo
        esté presente.
        """
        # Aseguramos que el nombre del archivo sea proporcionado
        if not filename:
            raise ValueError("Filename is required")  # Lanza una excepción si el nombre del archivo no está presente
        self.__fileName = filename  # Se asigna el nombre del archivo, y no se puede modificar después
        self.__title = title
        self.__artist = artist
        self.__album = album
        self.__composer = composer
        self.__genre = genre
        self.__date = date
        self.__comment = comment
        self.__duration = duration

    def __repr__(self):
        """
        Retorna una representación del objeto ElementData, mostrando la información básica del video.
        """
        return f"ElementData(filename={self.__fileName}, title={self.__title}, artist={self.__artist}, album={self.__album})"

    def __str__(self):
        """
        Retorna una cadena con todos los atributos del video, proporcionando una descripción detallada.
        """
        return (f"ElementData(filename={self.__fileName}, "
                f"title={self.__title}, artist={self.__artist}, "
                f"album={self.__album}, composer={self.__composer}, "
                f"genre={self.__genre}, date={self.__date}, "
                f"comment={self.__comment}, duration={self.__duration})")

    def __eq__(self, other):
        """
        Compara dos objetos ElementData, asegurando que la comparación se haga con base en el nombre del archivo.
        """
        if not isinstance(other, ElementData):
            return False
        return self.__fileName == other.fileName

    def __ne__(self, other):
        """
        Verifica si dos objetos ElementData son diferentes.
        """
        return not self.__eq__(other)

    def __lt__(self, other):
        """
        Compara dos objetos ElementData basándose en el nombre del archivo para ordenarlos.
        """
        return self.__fileName < other.fileName

    def __hash__(self):
        """
        Devuelve un valor de hash basado únicamente en el nombre del archivo, ya que es inmutable.
        """
        return hash(self.__fileName)

    @property
    def fileName(self) -> str:
        """
        Propiedad para obtener el nombre del archivo. Es solo de lectura.
        """
        return self.__fileName

    @fileName.setter
    def fileName(self, new_filename: str):
        """
        Intentar modificar el nombre del archivo generaría un error, ya que el nombre es inmutable después de la creación.
        """
        raise ValueError("Cannot change the filename after it has been set")

    @property
    def title(self) -> str:
        """
        Propiedad para obtener el título del video.
        """
        return self.__title

    @title.setter
    def title(self, newTitle: str):
        """
        Establece un nuevo título para el video.
        """
        self.__title = newTitle

    @property
    def artist(self) -> str:
        """
        Propiedad para obtener el artista del video.
        """
        return self.__artist

    @artist.setter
    def artist(self, newArtist: str):
        """
        Establece un nuevo artista para el video.
        """
        self.__artist = newArtist

    @property
    def album(self) -> str:
        """
        Propiedad para obtener el álbum del video.
        """
        return self.__album

    @album.setter
    def album(self, newAlbum: str):
        """
        Establece un nuevo álbum para el video.
        """
        self.__album = newAlbum

    @property
    def composer(self) -> str:
        """
        Propiedad para obtener el compositor del video.
        """
        return self.__composer

    @composer.setter
    def composer(self, newComposer: str):
        """
        Establece un nuevo compositor para el video.
        """
        self.__composer = newComposer

    @property
    def genre(self) -> str:
        """
        Propiedad para obtener el género del video.
        """
        return self.__genre

    @genre.setter
    def genre(self, newGenre: str):
        """
        Establece un nuevo género para el video.
        """
        self.__genre = newGenre

    @property
    def date(self) -> str:
        """
        Propiedad para obtener la fecha del video.
        """
        return self.__date

    @date.setter
    def date(self, newDate: str):
        """
        Establece una nueva fecha para el video.
        """
        self.__date = newDate

    @property
    def comment(self) -> str:
        """
        Propiedad para obtener el comentario del video.
        """
        return self.__comment

    @comment.setter
    def comment(self, newComment: str):
        """
        Establece un nuevo comentario para el video.
        """
        self.__comment = newComment

    @property
    def duration(self) -> int:
        """
        Propiedad para obtener la duración del video.
        """
        return self.__duration

    @duration.setter
    def duration(self, newDuration: int):
        """
        Establece una nueva duración para el video.
        """
        self.__duration = newDuration
