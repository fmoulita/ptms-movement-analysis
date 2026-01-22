import webview

def pick_raw_ptms_folder():
    """
    Opens a folder picker dialog and returns the selected folder path as string
    """
    folder = webview.windows[0].create_file_dialog(
        webview.FOLDER_DIALOG
    )
    
    if folder and len(folder) > 0:
        return str(folder[0])
    
    return None