from pathlib import Path
from models.ptms_row import PTMSRow

class AppConfig:
    """Configuration for PTMS Movement Analysis"""
    
    PURPOSE_KEYS = ["TB", "TS", "WO", "WB", "CC", "RP", "CO", "LU", "IC", "UR"]
    
    # Data files
    DATA_FILES = {
        'anchorage_purpose': 'AnchoragePurpose.txt',
        'anchorage_by_loa': 'AnchorageByLoaType.txt',
        'anchorage_list': 'AnchorageList.txt'
    }
    
    def __init__(self):
        # Get project root (2 levels up from this file)
        self.project_root = Path(__file__).parent.parent.resolve()
        
        # Directory paths
        self.data_dir = self.project_root / "data"
        self.save_dir = self.project_root / "save"
        
        # Input folder (will be set when user selects)
        self.raw_folder = None
        
        # Ensure directories exist
        self.save_dir.mkdir(exist_ok=True)
    
    def set_raw_folder(self, folder_path):
        """Set the raw input folder path"""
        self.raw_folder = Path(folder_path)
        if not self.raw_folder.exists():
            raise FileNotFoundError(f"Raw folder not found: {folder_path}")
        return self
    
    def get_data_file(self, file_key):
        """Get path to data file by key"""
        filename = self.DATA_FILES.get(file_key, file_key)
        return str(self.data_dir / filename)
    
    def get_save_path(self, filename):
        """Get path for output file"""
        return str(self.save_dir / filename)
    
    def get_raw_files(self, pattern="Mvmts*.txt"):
        """Get list of raw files matching pattern"""
        if not self.raw_folder:
            raise ValueError("Raw folder not set")
        return list(self.raw_folder.glob(pattern))
    
    def __repr__(self):
        return f"AppConfig(project={self.project_root}, raw={self.raw_folder})"