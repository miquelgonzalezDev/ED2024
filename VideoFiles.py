import cfg
import os

class VideoFiles:
    __slots__ = ["__ROOT", "__nouFiles", "__vellFiles"]

    def __init__(self):
        # Lista ACTUALIZADA de archivos MP4
        self.__nouFiles = []
        # Lista ANTIGUA de archivos MP4
        self.__vellFiles = []

    def reload_fs(self, path: str) -> None:
        # Actualiza la lista de archivos MP4
        self.__vellFiles = []  # Limpia la lista ANTIGUA de archivos

        # La lista que antes era ACTUALIZADA pasa a ser UNA LISTA ANTIGUA
        for archivo in self.__nouFiles:
            self.__vellFiles.append(archivo)

        # Se vacía la lista ACTUALIZADA
        self.__nouFiles = []

        path = os.path.realpath(path)
        # Recorre todos los contenidos de los subdirectorios del ROOT
        for actualRoot, directories, files in os.walk(path):
            # Recorre los archivos del directorio correspondiente
            for archivo in files:
                # Comprueba si el archivo es formato mp3 y lo añade a la lista
                if archivo[-4:] == ".mp4":
                    # Encuentra la ruta del archivo relativa al subdirectorio del ROOT
                    file = os.path.join(actualRoot, archivo)
                    self.__nouFiles.append(file)

    def files_added(self) -> list:
        # Retorna una lista con los archivos añadidos en la última
        # actualización de la lista
        addedFiles = []
        # Comprueba si los archivos de la lista Actualizada están en la ANTIGUA
        for nouFile in self.__nouFiles:
            if nouFile not in self.__vellFiles:
                addedFiles.append(nouFile)

        return addedFiles

    def files_removed(self) -> list:
        # Retorna una lista con los archivos eliminados en la última
        # actualización de la lista
        removedFiles = []
        # Comprueba si los archivos de la lista ANTIGUA están en la ACTUALIZADA
        for vellFile in self.__vellFiles:
            if vellFile not in self.__nouFiles:
                removedFiles.append(vellFile)

        return removedFiles
    
    def __repr__(self):
        return f"VideoFiles({self.__nouFiles})"  # Representing list of new files

    def __str__(self) -> str:
        return str(self.__nouFiles)

    def __len__(self) -> int:
        return len(self.__nouFiles)
    
    def __iter__(self):
        # Make VideoFiles iterable (iterating over new files)
        return iter(self.__nouFiles)

    def newFiles(self) -> iter:
        # Permite iterar sobre los archivos de la lista Actualizada
        return iter(self.__nouFiles.__iter__())

    def oldFiles(self) -> iter:
        # Permite iterar sobre los archivos de la lista Antigua
        return iter(self.__vellFiles.__iter__())

