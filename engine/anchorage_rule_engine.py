class AnchorageRuleEngine:
    def __init__(self, repo, config):
        self.repo = repo
        self.config = config

    def empty_purpose(self):
        return {k: "" for k in self.config.PURPOSE_KEYS}

    def find_by_location(self, vessel_type, loc_from, loc_to):
        """
        Find anchorage purpose by exact location match.
        ONLY return result if at least one location is an actual anchorage.
        """
        df = self.repo.anchorage_purpose
        matches = df[
            (df["Vessel_Type"] == vessel_type) &
            (df["Location_From"] == loc_from) &
            (df["Location_To"] == loc_to)
        ]

        result = self.empty_purpose()
        
        # Check if locations are anchorages
        from_is_anch = self.repo.is_location_anchorage(loc_from)
        to_is_anch = self.repo.is_location_anchorage(loc_to)
        
        
        # CRITICAL: Only accept if at least one location is an anchorage
        if not (from_is_anch or to_is_anch):
            return result  # Return empty if neither is anchorage
        
        for _, row in matches.iterrows():
            p = row["Anchorage_Purpose"]
            if p in result:
                result[p] = "Y"
        
        return result

    def find_by_loa(self, vessel_type, loa):
        df = self.repo.by_loa_type
        df = df[df["Vessel_Type"].astype(str).str.strip() == vessel_type.strip()]

        result = self.empty_purpose()
        if df.empty:
            return result

        df = df.copy()
        df["Diff"] = abs(df["LOA"].astype(float) - float(loa))
        row = df.loc[df["Diff"].idxmin()]

        p = row["Anchorage_Purpose"]
        if p in result:
            result[p] = "Y"

        return result

    def resolve_purpose(
        self,
        vessel_type,
        loa,
        loc_from,
        loc_to,
        prev_movement_id,
        curr_movement_id,
        prev_purpose
    ):
        
        # SAME movement → continuity
        if curr_movement_id == prev_movement_id:
            
            purpose = self.find_by_location(vessel_type, loc_from, loc_to)

            if not any(purpose.values()):
                if self.repo.is_anchorage(loc_from, loc_to):
                    purpose = self.find_by_loa(vessel_type, loa)
                    
            if any(purpose.values()):
                result = purpose
            elif self.repo.is_anchorage(loc_from, loc_to):
                result = prev_purpose
            else:
                result = self.empty_purpose()
            
            return result
        
        purpose = self.find_by_location(vessel_type, loc_from, loc_to)

        # If no match from location, try LOA-based (only if actual anchorage)
        if not any(purpose.values()):
            if self.repo.is_anchorage(loc_from, loc_to):
                purpose = self.find_by_loa(vessel_type, loa)

        return purpose