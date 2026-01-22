import pandas as pd

class AnchorageRepository:
    def __init__(self, config):
        self.config = config
        
        print(f"Loading anchorage data from: {config.data_dir}")
        
        self.anchorage_purpose = pd.read_csv(
            config.get_data_file("AnchoragePurpose.txt"), sep="\t"
        )

        self.by_loa_type = pd.read_csv(
            config.get_data_file("AnchorageByLoaType.txt"), sep="\t"
        )

        self.anchorage_list = pd.read_csv(
            config.get_data_file("AnchorageList.txt"), sep="\t"
        )

        self.anchorage_list = pd.read_csv(
            config.get_data_file('anchorage_list'), sep="\t"
        )
        
        self.anchorage_locations = set(self.anchorage_list["Location"].values)
        
        print(f"✓ Loaded {len(self.anchorage_list)} anchorages")

    def is_anchorage(self, loc_from, loc_to):
        locations = self.anchorage_list["Location"].values
        return loc_from in locations or loc_to in locations
    
    def is_location_anchorage(self, location):
        """Check if a specific location is an anchorage"""
        return location in self.anchorage_locations