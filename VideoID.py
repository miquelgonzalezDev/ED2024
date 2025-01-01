import cfg
import uuid

class VideoID:
    __slots__ = ['__fileUUID']

    def __init__(self):
        # Inicializamos el diccionario __fileUUID para almacenar los UUIDs de los archivos
        self.__fileUUID = {}
    
    def __repr__(self):
        # Representación en cadena del objeto VideoID (devuelve los UUIDs almacenados)
        return f"VideoID({self.__fileUUID})"

    def __len__(self) -> int:
        # Retorna la cantidad de UUIDs almacenados
        return len(self.__fileUUID)

    def __str__(self) -> str:
        # Retorna la representación en cadena del diccionario __fileUUID
        return str(self.__fileUUID)

    def __iter__(self):
        # Permite iterar sobre los UUIDs almacenados (iteración sobre el diccionario)
        return iter(self.__fileUUID)

    def generate_uuid(self, file: str) -> str:
        """
        Genera un UUID único para un archivo basado en su ruta canónica.
        Si el UUID ya existe, retorna None.
        """
        canonical_path = cfg.get_canonical_pathfile(file)  # Obtenemos la ruta canónica del archivo
        file_uuid = uuid.uuid5(uuid.NAMESPACE_URL, canonical_path)  # Generamos el UUID basado en la ruta canónica
        
        # Comprobamos si el UUID ya existe en el diccionario
        if str(file_uuid) in self.__fileUUID.values():
            print("ERROR: UUID ya existente")  # Imprimimos un error si el UUID ya existe
            return None  # Retornamos None si el UUID ya está presente
        
        # Almacenamos el UUID en el diccionario con la ruta canónica como clave
        self.__fileUUID[canonical_path] = str(file_uuid)
        return str(file_uuid)  # Retornamos el UUID generado como cadena

    def get_uuid(self, file: str) -> str:
        """
        Obtiene el UUID de un archivo basado en su ruta canónica.
        Retorna None si el archivo no tiene un UUID asignado.
        """
        return self.__fileUUID.get(cfg.get_canonical_pathfile(file), None)  # Buscamos el UUID en el diccionario

    def remove_uuid(self, uuid_str: str):
        """
        Elimina un UUID dado de la lista de UUIDs.
        Si el UUID no se encuentra, no hace nada.
        """
        for file, uuid2 in list(self.__fileUUID.items()):
            if uuid2 == uuid_str:
                del self.__fileUUID[file]  # Eliminamos la clave (archivo) asociada al UUID
                break  # Terminamos el bucle después de encontrar y eliminar el UUID
