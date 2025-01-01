import vlc
import time
from VideoData import VideoData

class VideoPlayer:
    __slots__ = ["__video_data"]

    def __init__(self, video_data: VideoData = None):
        """
        Inicializa la clase VideoPlayer, asegurándose de que el parámetro video_data sea una instancia de VideoData.
        
        :param video_data: El objeto VideoData que se utilizará para gestionar los metadatos de los videos.
        """
        if not isinstance(video_data, VideoData):
            raise NotImplementedError("Invalid argument: video_data must be VideoData")
        self.__video_data = video_data

    def __repr__(self):
        """
        Devuelve una representación en cadena del objeto VideoPlayer.
        """
        return f"VideoPlayer(video_data={repr(self.__video_data)})"

    def print_video(self, uuid: str):
        """
        Imprime los metadatos de un video dado su UUID.

        :param uuid: El UUID del video a imprimir.
        """
        if not uuid:
            print("Error: UUID is empty.")
            return
        if uuid not in self.__video_data._VideoData__graph:
            print(f"Error: UUID '{uuid}' does not exist.")
            return
        metadata = self.__video_data.get_metadata(uuid)  # Obtiene los metadatos del video
        print(metadata)
        if not metadata:
            print(f"No metadata available for UUID '{uuid}'.")
            return
        print("Video Metadata:")
        # Lista de propiedades de los metadatos que se imprimen
        properties = ['fileName', 'title', 'artist', 'album', 'composer', 'genre', 'date', 'duration', 'comment']
        for prop in properties:
            if hasattr(metadata, prop):  # Verifica si el metadato existe
                value = getattr(metadata, prop)  # Obtiene el valor del metadato
                print(f"{prop.capitalize()}: {value}")
        return metadata

    def play_file(self, file: str):
        """
        Reproduce un archivo de video utilizando VLC MediaPlayer.

        :param file: La ruta al archivo de video que se va a reproducir.
        :return: True si la reproducción fue exitosa, False si hubo un error.
        """
        if not file or not isinstance(file, str):
            print("Error: Invalid file path.")
            return False
        try:
            player = vlc.MediaPlayer(file)  # Crea un objeto MediaPlayer para reproducir el archivo
            player.play()  # Inicia la reproducción
            time.sleep(1)  # Espera un poco para asegurarse de que el video comience a reproducirse
            while player.is_playing():  # Mantiene la reproducción hasta que termine
                time.sleep(1)
            player.stop()  # Detiene el reproductor una vez que el video ha terminado
            return True
        except Exception as e:
            print(f"Error playing file '{file}': {e}")
            return False

    def play_video(self, uuid: str, mode: int):
        """
        Reproduce un video dado su UUID y el modo de reproducción.

        :param uuid: El UUID del video a reproducir.
        :param mode: El modo de reproducción (0: metadatos, 1: metadatos y reproducción, 2: solo reproducción).
        """
        if uuid not in self.__video_data._VideoData__graph:
            print(f"Error: UUID '{uuid}' does not exist.")
            return
        file = self.__video_data.get_filename(uuid)  # Obtiene el nombre del archivo asociado al UUID
        if not file:
            print(f"Error: No file associated with UUID '{uuid}'.")
            return
        if mode == 0:
            return self.play_all_videos()  # Si el modo es 0, reproduce todos los videos
        elif mode == 1:
            self.print_video(uuid)  # Imprime los metadatos antes de reproducir
            return self.play_file(file)  # Reproduce el archivo
        elif mode == 2:
            return self.play_file(file)  # Solo reproduce el archivo
        else:
            print(f"Error: Invalid mode '{mode}'.")
            return None

    def play_all_videos(self):
        """
        Reproduce todos los videos almacenados en VideoData.

        :return: True si la reproducción de todos los videos fue exitosa.
        """
        if not self.__video_data._VideoData__graph:
            print("No videos to play.")
            return
        for uuid in self.__video_data._VideoData__graph:
            file = self.__video_data.get_filename(uuid)  # Obtiene el nombre del archivo de cada video
            if file:
                print(f"Playing video: {uuid}")
                self.play_file(file)  # Reproduce el video
            else:
                print(f"Error: No file associated with UUID '{uuid}'.")
        return True
