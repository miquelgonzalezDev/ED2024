import os
import cfg
from VideoID import VideoID
from VideoPlayer import VideoPlayer

class PlayList:
    # __video_id: Gestiona los UUIDs
    # __video_player: Reproduce los videos
    # __videos: Almacena los UUIDs de los videos en la lista de reproducción
    __slots__ = ["__video_id", "__video_player", "__videos"]

    def __init__(self, obj_video_id: VideoID = None, obj_video_player: VideoPlayer = None):
        """
        Inicializa la clase PlayList, validando que los argumentos sean instancias de VideoID y VideoPlayer.

        :param obj_video_id: Objeto VideoID para gestionar los UUIDs.
        :param obj_video_player: Objeto VideoPlayer para reproducir los videos.
        """
        if not isinstance(obj_video_id, VideoID) or not isinstance(obj_video_player, VideoPlayer):
            raise NotImplementedError("Invalid arguments: obj_video_id must be VideoID and obj_video_player must be VideoPlayer")
        self.__video_id = obj_video_id
        self.__video_player = obj_video_player
        self.__videos = []  # Lista para almacenar los UUIDs de los videos

    def load_file(self, file: str):
        """
        Carga una lista de reproducción desde un archivo M3U.

        :param file: Ruta del archivo M3U que contiene los videos.
        """
        if not file.endswith('.m3u'):
            return  # Verifica que el archivo sea un archivo M3U
        try:
            self.__videos = []  # Reinicia la lista de videos
            with open(file, 'r', encoding='utf-8', errors='ignore') as f:
                change = False
                for line in f:
                    line = line.strip()  # Elimina espacios en blanco alrededor de cada línea
                    videoname = line
                    print(videoname)
                    if line.endswith(".mp4"):  # Verifica si el archivo es un video MP4
                        uuid = self.__video_id.get_uuid(videoname)  # Obtiene el UUID para el nombre del archivo
                        if uuid:
                            if uuid not in self.__videos:  # Si el UUID no está en la lista, lo añade
                                self.__videos.append(uuid)
                                change = True
                if not change:
                    return  # Si no se añadió ningún video, no hace nada
        except FileNotFoundError:
            raise FileNotFoundError(f"El fitxer {file} no es va trobar.")
        except Exception as e:
            print(f"Unexpected error reading M3U file: {e}")

    def play(self, mode=0):
        """
        Reproduce todos los videos en la lista de reproducción con el modo especificado.

        :param mode: El modo de reproducción (0: metadatos, 1: metadatos + reproducción, 2: solo reproducción).
        """
        if not self.__videos:
            print("The playlist is empty. No videos to play.")
            return
        for uuid in self.__videos:  # Reproduce todos los videos de la lista
            self.__video_player.play_video(uuid, mode)

    def add_video_at_end(self, uuid: str):
        """
        Añade un video al final de la lista de reproducción.

        :param uuid: El UUID del video a añadir.
        """
        self.__videos.append(uuid)

    def remove_first_video(self):
        """
        Elimina el primer video de la lista de reproducción.
        """
        if self.__videos:
            self.__videos.pop(0)  # Elimina el primer video
        else:
            print("The playlist is empty. No video to remove.")

    def remove_last_video(self):
        """
        Elimina el último video de la lista de reproducción.
        """
        if self.__videos:
            self.__videos.pop()  # Elimina el último video
        else:
            print("The playlist is empty. No video to remove.")

    def read_list(self, p_llista: list):
        """
        Lee una lista de UUIDs y la establece como la nueva lista de reproducción.

        :param p_llista: Lista de UUIDs a añadir a la lista de reproducción.
        """
        if not p_llista:
            return  # Si la lista está vacía, no hace nada
        self.__videos = []  # Reinicia la lista
        for uuid in p_llista:
            if not isinstance(uuid, str):
                continue  # Si el UUID no es una cadena, lo ignora
            if uuid not in self.__videos:
                self.__videos.append(uuid)

    def __len__(self):
        """
        Devuelve el número de videos en la lista de reproducción.

        :return: El número de videos en la lista.
        """
        return len(self.__videos)

    def __getitem__(self, index):
        """
        Permite acceder a un video por su índice en la lista de reproducción.

        :param index: El índice del video en la lista.
        :return: El UUID del video en la posición indicada.
        """
        return self.__videos[index]

    def __str__(self):
        """
        Devuelve una representación en cadena de la lista de reproducción.
        """
        return f"PlayList with {len(self.__videos)} videos: {self.__videos}"

    def __repr__(self):
        """
        Devuelve una representación en cadena más detallada del objeto PlayList.
        """
        return f"PlayList({self.__videos})"

    def __iter__(self):
        """
        Permite iterar sobre los videos en la lista de reproducción.

        :return: Un iterador sobre los UUIDs de los videos.
        """
        return iter(self.__videos)
