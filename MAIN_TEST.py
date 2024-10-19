import cfg
import os
import VideoFiles

def testVideoFiles():
    vf = VideoFiles.VideoFiles()
    # Primera recarga
    vf.reload_fs(cfg.ROOT_DIR)
    print("Current files (1st load): ", vf.current_files)
    print("Previous files (1st load): ", vf.previous_files)
    print("Files added (1st load): ", vf.files_added())
    print("Files removed (1st load): ", vf.files_removed())

    # Simula la adición o eliminación de archivos antes de la segunda carga
    vf.reload_fs(cfg.ROOT_DIR)
    print("Current files (2nd load): ", vf.current_files)
    print("Previous files (2nd load): ", vf.previous_files)
    print("Files added (2nd load): ", vf.files_added())
    print("Files removed (2nd load): ", vf.files_removed())

testVideoFiles()
