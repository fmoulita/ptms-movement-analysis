from engine.anchorage_repository import AnchorageRepository
from engine.ptms_processor import PTMSProcessor
from app.config import AppConfig

def run_preprocess(raw_folder_path):
    try:
        # Initialize config
        config = AppConfig()
        config.set_raw_folder(raw_folder_path)
        
        print("=" * 50)
        print("PTMS PREPROCESSING")
        print("=" * 50)
        print(f"Project Root: {config.project_root}")
        print(f"Data Dir:     {config.data_dir}")
        print(f"Raw Folder:   {config.raw_folder}")
        print(f"Save Dir:     {config.save_dir}")
        print("=" * 50)

        repo = AnchorageRepository(config)
        processor = PTMSProcessor(repo, config)
        
        processor.process_folder()
        
        print("✓ Processing complete!")
        return f"Successfully processed. Output: {config.save_dir}"

    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        raise