from services.file_picker import pick_raw_ptms_folder
from app.controller import run_preprocess

class PTMSApi:
    
    def select_raw_ptms(self):
        try:
            print("Method called!")
            folder_path = pick_raw_ptms_folder()
            
            if folder_path:
                print(f"Folder selected: {folder_path}")
                result = run_preprocess(folder_path)
                
                return f"Successfully processed: {folder_path}"
            
            return "No folder selected"
            
        except Exception as e:
            print(f"Error in select_raw_ptms: {e}")
            import traceback
            traceback.print_exc()
            return f"Error: {str(e)}"