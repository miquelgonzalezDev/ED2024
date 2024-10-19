import cfg
import os
import VideoFiles

def testVideoFiles():
    vf = VideoFiles.VideoFiles()
    vf.reload_fs(cfg.ROOT_DIR)
    print("Current files: ", vf.current_files)
    print("Previous files: ", vf.previous_files)
    print("Files added: ", vf.files_added())
    print("Files removed: ", vf.files_removed())
testVideoFiles()