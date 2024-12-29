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
        print(f"Archivo: {file} -> UUID: {uuid}")
        video_data.add_video(uuid, file)

    # 3. Cargar metadatos
    print("\nCargando metadatos...")

    for uuid in video_data.graph.keys():
        try:
            video_data.load_metadata(uuid)
            print(f"Metadatos cargados para UUID: {uuid}")
        except Exception as e:
            print(f"Error cargando metadatos para UUID {uuid}: {e}")

    # 4. Mostrar información de los vídeos
    print("\nInformación de los vídeos:")
    for uuid in video_data.graph.keys():
        print(f"- UUID: {uuid}")
        print(f"  Título: {video_data.get_title(uuid)}")
        print(f"  Duración: {video_data.get_duration(uuid)} segundos")
        print(f"  Archivo: {video_data.get_filename(uuid)}")
        print()
    print("\nUUIDs en el grafo:")
    for uuid in video_data.graph.keys():
        print(uuid)
    # 5. Pruebas de VideoPlayer
    print("\nPruebas de VideoPlayer:")

    if video_data.graph:
        first_uuid = next(iter(video_data.graph.keys()))
        print(f"Imprimiendo metadatos del primer vídeo (UUID: {first_uuid})...")
        video_player.print_video(first_uuid)
        sleep(2)

        print("\nReproduciendo el primer vídeo en modo 0 (solo metadatos)...")
        sleep(2)
        video_player.play_video(first_uuid, mode=0)
        sleep(2)

        print("\nReproduciendo el primer vídeo en modo 1 (metadatos y reproducción)...")
        video_player.play_video(first_uuid, mode=1)
        sleep(2)

        print("\nReproduciendo el primer vídeo en modo 2 (solo reproducción)...")
        video_player.play_video(first_uuid, mode=2)
        sleep(2)

    # 6. Pruebas de PlayList
    print("\nPruebas de PlayList:")
    if video_data.graph:
        first_uuid = next(iter(video_data.graph.keys()))
        playlist.add_video(first_uuid)
        print(f"PlayList contiene {len(playlist)} videos.")
        playlist.play_all()

    # 7. Pruebas de SearchMetadata
    print("\nPruebas de SearchMetadata:")
    if video_data.graph:
        first_uuid = next(iter(video_data.graph.keys()))
        results = search_metadata.search_by_title(video_data.get_title(first_uuid))
        print(f"Resultados de búsqueda por título: {results}")

if __name__ == "__main__":
    main()