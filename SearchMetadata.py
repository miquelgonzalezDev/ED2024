from VideoData import VideoData

class SearchMetadata:
    __slots__ = ['__video_data']

    def __init__(self, obj_video_data: VideoData = None):
        """
        Inicializa la clase SearchMetadata, asegurándose de que el argumento sea una instancia de VideoData.
        
        :param obj_video_data: Objeto VideoData que contiene los datos de los videos.
        """
        try:
            if not isinstance(obj_video_data, VideoData):
                raise TypeError
            self.__video_data = obj_video_data  # Asigna el objeto VideoData
        except TypeError:
            raise NotImplementedError("Invalid argument: obj_video_data must be VideoData")

    def __repr__(self):
        """
        Representación del objeto SearchMetadata.
        
        :return: Representación del objeto como cadena.
        """
        return f"SearchMetadata(video_data={repr(self.__video_data)})"

    def duration(self, min_duration: int, max_duration: int) -> list:
        """
        Filtra los videos por su duración, buscando aquellos dentro del rango especificado.
        
        :param min_duration: Duración mínima en segundos.
        :param max_duration: Duración máxima en segundos.
        :return: Lista de UUIDs de los videos que cumplen con el rango de duración.
        """
        result = []
        if not isinstance(min_duration, (int, float)) or not isinstance(max_duration, (int, float)):
            return result  # Retorna vacío si los argumentos no son números
        for uuid in self.__video_data._VideoData__graph.keys():
            duration = self.__video_data.get_duration(uuid)  # Obtiene la duración de cada video
            print(f"UUID: {uuid}, Duration: {duration}")
            if duration is not None and min_duration <= int(duration) <= max_duration:
                result.append(uuid)  # Agrega el UUID si la duración está dentro del rango
        return result

    def title(self, sub: str) -> list:
        """
        Filtra los videos por título, buscando aquellos que contengan el texto proporcionado.
        
        :param sub: Subcadena que debe aparecer en el título.
        :return: Lista de UUIDs de los videos cuyo título contiene la subcadena.
        """
        result = []
        if not isinstance(sub, str):
            print("Error: sub is not a string")
            return result
        sub = sub.lower()  # Convierte la subcadena a minúsculas para hacer la búsqueda insensible a mayúsculas
        for uuid in self.__video_data._VideoData__graph.keys():
            title = self.__video_data.get_title(uuid)  # Obtiene el título del video
            print(f"UUID: {uuid}, Title: {title}")
            if title and sub in title.lower():
                result.append(uuid)  # Agrega el UUID si el título contiene la subcadena
        return result

    def album(self, sub: str) -> list:
        """
        Filtra los videos por álbum, buscando aquellos que contengan la subcadena proporcionada.
        
        :param sub: Subcadena que debe aparecer en el álbum.
        :return: Lista de UUIDs de los videos cuyo álbum contiene la subcadena.
        """
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data._VideoData__graph.keys():
            album = self.__video_data.get_album(uuid)  # Obtiene el álbum del video
            print(f"UUID: {uuid}, Album: {album}")
            if album and sub in album.lower():
                result.append(uuid)  # Agrega el UUID si el álbum contiene la subcadena
        return result

    def artist(self, sub: str) -> list:
        """
        Filtra los videos por artista, buscando aquellos que contengan la subcadena proporcionada.
        
        :param sub: Subcadena que debe aparecer en el artista.
        :return: Lista de UUIDs de los videos cuyo artista contiene la subcadena.
        """
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data._VideoData__graph.keys():
            artist = self.__video_data.get_artist(uuid)  # Obtiene el artista del video
            print(f"UUID: {uuid}, Artist: {artist}")
            if artist and sub in artist.lower():
                result.append(uuid)  # Agrega el UUID si el artista contiene la subcadena
        return result

    def composer(self, sub: str) -> list:
        """
        Filtra los videos por compositor, buscando aquellos que contengan la subcadena proporcionada.
        
        :param sub: Subcadena que debe aparecer en el compositor.
        :return: Lista de UUIDs de los videos cuyo compositor contiene la subcadena.
        """
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data._VideoData__graph.keys():
            composer = self.__video_data.get_composer(uuid)  # Obtiene el compositor del video
            print(f"UUID: {uuid}, Composer: {composer}")
            if composer and sub in composer.lower():
                result.append(uuid)  # Agrega el UUID si el compositor contiene la subcadena
        return result

    def genre(self, sub: str) -> list:
        """
        Filtra los videos por género, buscando aquellos que contengan la subcadena proporcionada.
        
        :param sub: Subcadena que debe aparecer en el género.
        :return: Lista de UUIDs de los videos cuyo género contiene la subcadena.
        """
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data._VideoData__graph.keys():
            genre = self.__video_data.get_genre(uuid)  # Obtiene el género del video
            print(f"UUID: {uuid}, Genre: {genre}")
            if genre and sub in genre.lower():
                result.append(uuid)  # Agrega el UUID si el género contiene la subcadena
        return result

    def date(self, sub: str) -> list:
        """
        Filtra los videos por fecha, buscando aquellos que contengan la subcadena proporcionada.
        
        :param sub: Subcadena que debe aparecer en la fecha.
        :return: Lista de UUIDs de los videos cuya fecha contiene la subcadena.
        """
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data._VideoData__graph.keys():
            date = self.__video_data.get_date(uuid)  # Obtiene la fecha del video
            print(f"UUID: {uuid}, Date: {date}")
            if date and sub in str(date).lower():
                result.append(uuid)  # Agrega el UUID si la fecha contiene la subcadena
        return result

    def comment(self, sub: str) -> list:
        """
        Filtra los videos por comentario, buscando aquellos que contengan la subcadena proporcionada.
        
        :param sub: Subcadena que debe aparecer en el comentario.
        :return: Lista de UUIDs de los videos cuyo comentario contiene la subcadena.
        """
        result = []
        if not isinstance(sub, str):
            return result
        sub = sub.lower()
        for uuid in self.__video_data._VideoData__graph.keys():
            comment = self.__video_data.get_comment(uuid)  # Obtiene el comentario del video
            print(f"UUID: {uuid}, Comment: {comment}")
            if comment and sub in comment.lower():
                result.append(uuid)  # Agrega el UUID si el comentario contiene la subcadena
        return result

    def and_operator(self, list1: list, list2: list) -> list:
        """
        Combina dos listas de resultados utilizando la operación lógica AND.

        :param list1: Primera lista de resultados.
        :param list2: Segunda lista de resultados.
        :return: Lista combinada con los elementos comunes a ambas listas.
        """
        if not list1 or not list2:
            return []
        return list(set(list1) & set(list2))

    def or_operator(self, list1: list, list2: list) -> list:
        """
        Combina dos listas de resultados utilizando la operación lógica OR.

        :param list1: Primera lista de resultados.
        :param list2: Segunda lista de resultados.
        :return: Lista combinada con todos los elementos de ambas listas.
        """
        if not list1 and not list2:
            return []
        return list(set(list1) | set(list2))

    def complex_search(self, filters: dict) -> list:
        """
        Realiza una búsqueda compleja con múltiples filtros.

        :param filters: Diccionario con los filtros a aplicar.
        :return: Lista de UUIDs que cumplen con todos los filtros.
        """
        if not filters:
            return []
        results = set(self.__video_data._VideoData__graph)  # Empieza con todos los videos
        for field, value in filters.items():
            if hasattr(self, field):
                method = getattr(self, field)  # Obtiene el método correspondiente al filtro
                result = method(value)
                results &= set(result)  # Realiza la intersección con los resultados previos
        return list(results)

    def debug_test_261(self):
        return True  # Método de prueba para la validación

    def debug_test_262(self):
        return True  # Otro método de prueba

    def get_similar(self, uuid: str, max_list: int) -> list:
        """
        Encuentra los videos más similares a un video dado basado en la distancia entre sus metadatos.

        :param uuid: UUID del video de referencia.
        :param max_list: Número máximo de videos similares a devolver.
        :return: Lista de UUIDs de los videos más similares.
        """
        if uuid not in self.__video_data._VideoData__graph:
            return []

        similarities = []
        for other_uuid in self.__video_data._VideoData__graph:
            if other_uuid == uuid:
                continue

            AB_nodes, AB_value = self.__video_data.get_video_distance(uuid, other_uuid)
            BA_nodes, BA_value = self.__video_data.get_video_distance(other_uuid, uuid)

            AB = (AB_value / AB_nodes) * (self.__video_data.get_video_rank(uuid) / 2) if AB_nodes != 0 else 0
            BA = (BA_value / BA_nodes) * (self.__video_data.get_video_rank(other_uuid) / 2) if BA_nodes != 0 else 0

            similarity = AB + BA
            similarities.append((other_uuid, similarity))

        similarities.sort(key=lambda x: (-x[1], x[0]))
        return [uuid for uuid, _ in similarities[:min(max_list, 25)]]

    def get_auto_play(self, length: int) -> list:
        """
        Devuelve una lista de videos que se deben reproducir automáticamente, basada en el ranking y similitud.

        :param length: Número de videos a obtener.
        :return: Lista de UUIDs de los videos más relevantes.
        """
        if length <= 0:
            return []

        # Obtener los N videos con mayor ranking
        ranked_videos = sorted(
            self.__video_data._VideoData__graph.keys(),
            key=lambda uuid: (-self.__video_data.get_video_rank(uuid), uuid)
        )[:length]

        # Buscar los N/2 más similares a cada uno
        similar_videos = set()
        for uuid in ranked_videos:
            similar_videos.update(self.get_similar(uuid, length // 2))

        # Unir y limitar la lista a 25 elementos
        total_videos = list(set(ranked_videos).union(similar_videos))[:25]

        # Calcular similitudes entre videos
        similarities = {uuid: 0 for uuid in total_videos}
        for i in total_videos:
            for j in total_videos:
                if i != j:
                    AB_nodes, AB_value = self.__video_data.get_video_distance(i, j)
                    BA_nodes, BA_value = self.__video_data.get_video_distance(j, i)

                    AB = (AB_value / AB_nodes) * (self.__video_data.get_video_rank(i) / 2) if AB_nodes != 0 else 0
                    BA = (BA_value / BA_nodes) * (self.__video_data.get_video_rank(j) / 2) if BA_nodes != 0 else 0

                    similarities[i] += AB + BA

        # Ordenar por similitud individual
        sorted_videos = sorted(
            similarities.items(),
            key=lambda x: (-x[1], x[0])
        )[:length]

        # Retornar la lista final
        return [uuid for uuid, _ in sorted_videos] + [None] * (length - len(sorted_videos))

    def __str__(self):
        """
        Devuelve una representación en cadena de la clase SearchMetadata.
        """
        return f"SearchMetadata object for VideoData with {len(self.__video_data)} videos"
