from engine.anchorage_rule_engine import AnchorageRuleEngine
from models.ptms_row import PTMSRow

class PTMSProcessor:
    def __init__(self, repo, config):
        self.repo = repo
        self.config = config
        self.rule_engine = AnchorageRuleEngine(repo, config)

    def process_folder(self):
        """Process all Mvmts*.txt files from raw folder"""
        files = self.config.get_raw_files("Mvmts*.txt")

        if not files:
            raise RuntimeError(f"No Mvmts*.txt files found in {self.config.raw_folder}")

        print(f"Found {len(files)} files to process")

        for file_path in files:
            filename = file_path.name
            print(f"Processing: {filename}")
            
            input_path = str(file_path)
            output_path = self.config.get_save_path(filename)
            
            self.process_file(input_path, output_path)
            print(f"  ✓ Saved to: {output_path}")

    def process_file(self, input_path, output_path):
        with open(input_path, "r", encoding='utf-8') as f:
            lines = f.readlines()

        output = [PTMSRow.header_line()]
        
        prev_purpose = {}
        prev_movement_id = ""

        print(f"  Reading {len(lines)} lines...")
        
        processed_count = 0
        skipped_count = 0

        for idx, line in enumerate(lines):
            if idx == 0 or line.strip() == "":
                skipped_count += 1
                continue
            
            try:
                row = PTMSRow.from_fixed_width_line(line)
                
                # Normalize LOA
                row.normalize_loa()
                
                # Resolve anchorage purpose
                purpose = self.rule_engine.resolve_purpose(
                    vessel_type=row.type,
                    loa=row.loa,
                    loc_from=row.location_from,
                    loc_to=row.location_to,
                    prev_movement_id=prev_movement_id,
                    curr_movement_id=row.movement_id,
                    prev_purpose=prev_purpose
                )

                # Set purpose in row
                row.set_purpose(purpose)
                
                # Update tracking variables
                prev_purpose = purpose
                prev_movement_id = row.movement_id
                
                # Format with exact fixed-width spacing
                output.append(row.to_fixed_width_line())
                
                processed_count += 1
                
            except Exception as e:
                print(f"  ✗ Error on line {idx}: {e}")
                skipped_count += 1
                continue

        print(f"  ✓ Processed: {processed_count} lines")
        print(f"  ⚠ Skipped: {skipped_count} lines")
        print(f"  Writing {len(output)} lines to output...")

        with open(output_path, "w", encoding='utf-8') as f:
            for line in output:
                f.write(line + "\n")