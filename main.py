# -*- coding: utf-8 -*-
"""
main.py : ** ONLY-INFO ** Aquí teniu els comentaris del main.py
"""

"""
    Test validació de la part II del projecte
    =============================================

    Llista de comprovació inicial (MANUAL!):
     - Tots els arxius `*.py` inclouen import cfg

    Llista de requisits de les classes:
     - VideoPlayer: constructor rep un objecte
        VideoData --> VideoPlayer(video_data)
     - PlayList: constructor rep dos objectes
        VideoID, VideoPlayer -->
                  PlayList(video_id,video_player)
     - SearchMetadata: constructor rep un objecte
        VideoData --> SearchMetadata(video_data)
     - VideoData: afegir get_filename(uuid) que
        retorna el string del filename guardat
     - VideoData: cal implementer el mètode
        per a obtenir la longitut: __len()__
     - VideoID: cal implementer el mètode
        per a obtenir la longitut: __len()__
     - PlayList: cal implementer el mètode
        per a obtenir la longitut: __len()__
     - Totes les classes de les que es farà test
        han d'implementar el mètode __str__()

    Llista d'arxius necessaris pels tests:
       * VideoFiles.py
       * VideoID.py
       * GrafHash.py
       * ElementData.py
       * VideoData.py
       * VideoPlayer.py
       * PlayList.py
       * SearchMetadata.py
"""

from VideoFiles import VideoFiles
from VideoID import VideoID
from VideoData import VideoData
from VideoPlayer import VideoPlayer
from PlayList import PlayList
from SearchMetadata import SearchMetadata
import cfg
from time import sleep

def main():
    # Instanciación de las clases
    video_files = VideoFiles()
    video_id = VideoID()
    video_data = VideoData()
    video_player = VideoPlayer(video_data)
    playlist = PlayList(video_id, video_player)
    search_metadata = SearchMetadata(video_data)

    # 1. Escanear directorio
    print("Escaneando el directorio raíz...")
    root_dir = cfg.get_root()
    video_files.reload_fs(root_dir)
    print("Archivos detectados:", len(video_files))

    # 2. Generar UUIDs y añadir vídeos a VideoData
    print("\nGenerando UUIDs y añadiendo vídeos a VideoData...")

    for file in video_files.newFiles():
        uuid = video_id.generate_uuid(file)
        print(uuid, "uuid")
        print(video_id.get_uuid(file), "get_uuid")
        print(f"Archivo: {file} -> UUID: {uuid}")
        video_data.add_video(uuid, file)

    # 3. Cargar metadatos
    print("\nCargando metadatos...")

    for uuid in video_data._VideoData__graph.keys():
        try:
            video_data.load_metadata(uuid)
            print(f"Metadatos cargados para UUID: {uuid}")
        except Exception as e:
            print(f"Error cargando metadatos para UUID {uuid}: {e}")

    # 4. Mostrar información de los vídeos
    print("\nInformación de los vídeos:")
    for uuid in video_data._VideoData__graph.keys():
        print(f"- UUID: {uuid}")
        print(f"  Título: {video_data.get_title(uuid)}")
        print(f"  Duración: {video_data.get_duration(uuid)} segundos")
        print(f"  Archivo: {video_data.get_filename(uuid)}")
        print()
    print("\nUUIDs en el grafo:")
    for uuid in video_data._VideoData__graph.keys():
        print(uuid)

    # 5. Pruebas de VideoPlayer
    print("\nPruebas de VideoPlayer:")
    """
    if video_data._VideoData__graph:
        first_uuid = next(iter(video_data._VideoData__graph.keys()))
        print(f"Imprimiendo metadatos del primer vídeo (UUID: {first_uuid})...")
        video_player.print_video(first_uuid)

        print("\nReproduciendo el primer vídeo en modo 0 (solo metadatos)...")
        video_player.play_video(first_uuid, mode=0)

        print("\nReproduciendo el primer vídeo en modo 1 (metadatos y reproducción)...")
        video_player.play_video(first_uuid, mode=1)

        print("\nReproduciendo el primer vídeo en modo 2 (solo reproducción)...")
        video_player.play_video(first_uuid, mode=2)
    """
    # 6. Pruebas de PlayList
    print("\nPruebas de PlayList:")
    print("\nPruebas de carga de archivo M3U en PlayList:")

    # Generate M3U file based on detected video files
    m3u_file_path = "sample_playlist.m3u"
    with open(m3u_file_path, "w", encoding="utf-8") as f:
        f.write("#EXTM3U\n")
        for file in video_files.newFiles():
            if file.endswith(".mp4"):
                f.write(f"{file}\n")

    playlist.load_file(m3u_file_path)
    print(f"PlayList después de cargar el archivo M3U contiene {len(playlist)} videos.")
    print(playlist)
    if video_data._VideoData__graph:
        first_uuid = next(iter(video_data._VideoData__graph.keys()))
        playlist.add_video_at_end(first_uuid)
        print(f"PlayList contiene {len(playlist)} videos.")
        #playlist.play()

    # Pruebas de read_list
    print("\nPruebas de read_list:")
    uuid_list = [uuid for uuid in video_data._VideoData__graph.keys()]
    playlist.read_list(uuid_list)
    print(f"PlayList después de read_list contiene {len(playlist)} videos.")
    print(playlist)

    # Pruebas de read_playlist
    print("\nPruebas de read_playlist:")
    video_data.read_playlist(playlist)
    print("Grafo después de read_playlist:")
    for uuid in video_data._VideoData__graph.keys():
        print(f"UUID: {uuid}, Edges: {video_data._VideoData__graph.edges_out(uuid)}")

    # 7. Pruebas de SearchMetadata
    print("\nPruebas de SearchMetadata:")
    if video_data._VideoData__graph:
        #use a random uuid for the testing
        import random
        first_uuid = random.choice(list(video_data._VideoData__graph.keys()))  # Use a random UUID for the testing

        title = video_data.get_title(first_uuid)
        album = video_data.get_album(first_uuid)
        artist = video_data.get_artist(first_uuid)
        composer = video_data.get_composer(first_uuid)
        genre = video_data.get_genre(first_uuid)
        date = video_data.get_date(first_uuid)
        comment = video_data.get_comment(first_uuid)
        duration = video_data.get_duration(first_uuid)
        filename = video_data.get_filename(first_uuid)


        results_title = search_metadata.title(title)
        results_album = search_metadata.album(album)
        results_artist = search_metadata.artist(artist)
        results_composer = search_metadata.composer(composer)
        results_genre = search_metadata.genre(genre)
        results_date = search_metadata.date(date)
        results_comment = search_metadata.comment(comment)
        results_duration = search_metadata.duration(duration, duration)
        print(f"Resultados de búsqueda por título: {results_title}")
        print(f"Resultados de búsqueda por álbum: {results_album}")
        print(f"Resultados de búsqueda por artista: {results_artist}")
        print(f"Resultados de búsqueda por compositor: {results_composer}")
        print(f"Resultados de búsqueda por género: {results_genre}")
        print(f"Resultados de búsqueda por fecha: {results_date}")
        print(f"Resultados de búsqueda por comentario: {results_comment}")
        print(f"Resultados de búsqueda por duración: {results_duration}")
        print(f"Resultados de búsqueda por archivo: {filename}")

        # 8. Pruebas de dijkstraAvanzado y get_video_distance
        print("\nPruebas de dijkstraAvanzado y get_video_distance:")

        if video_data._VideoData__graph:
            import random
            uuid_list = list(video_data._VideoData__graph.keys())
            if len(uuid_list) > 1:
                uuid1 = random.choice(uuid_list)
                uuid2 = random.choice([uuid for uuid in uuid_list if uuid != uuid1])

                # Prueba de dijkstraAvanzado
                try:
                    distance, predecessor = video_data._VideoData__graph.dijkstraAvanzado(uuid1, uuid2)
                    print(f"Distancia de {uuid1} a {uuid2} usando dijkstraAvanzado: {distance}")
                    print(f"Predecesores: {predecessor}")
                except Exception as e:
                    print(f"Error en dijkstraAvanzado entre {uuid1} y {uuid2}: {e}")

                # Prueba de get_video_distance
                try:
                    num_edges, total_weight = video_data.get_video_distance(uuid1, uuid2)
                    print(
                        f"Distancia de {uuid1} a {uuid2} usando get_video_distance: {num_edges} aristas, {total_weight} peso total")
                except Exception as e:
                    print(f"Error en get_video_distance entre {uuid1} y {uuid2}: {e}")

                # Prueba de camiMesCurt
                try:
                    shortest_path = video_data._VideoData__graph.camiMesCurt(uuid1, uuid2)
                    print(f"Camí més curt de {uuid1} a {uuid2} usando camiMesCurt: {shortest_path}")
                except Exception as e:
                    print(f"Error en camiMesCurt entre {uuid1} y {uuid2}: {e}")

if __name__ == "__main__":
    main()