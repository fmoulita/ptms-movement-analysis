from dataclasses import dataclass, field
from typing import ClassVar

@dataclass
class PTMSRow:
    """Represents a single PTMS movement record with fixed-width formatting"""
    
    # Column width mapping (must match exact order)
    COLUMN_SPEC: ClassVar[list] = [
        ('vessel_id', 11),
        ('type', 5),
        ('loa', 7),
        ('beam', 8),
        ('gt', 11),
        ('draft', 5),
        ('height', 13),
        ('movement_id', 12),
        ('location_from', 15),
        ('location_to', 9),
        ('tb', 5),
        ('ts', 5),
        ('wo', 5),
        ('wb', 5),
        ('cc', 5),
        ('rp', 5),
        ('co', 5),
        ('lu', 5),
        ('ic', 5),
        ('ur', 5),
        ('start_time', 31),
        ('end_time', 30),
    ]
    
    vessel_id: str = ""
    type: str = ""
    loa: str = ""
    beam: str = ""
    gt: str = ""
    draft: str = ""
    height: str = ""
    movement_id: str = ""
    location_from: str = ""
    location_to: str = ""
    tb: str = ""
    ts: str = ""
    wo: str = ""
    wb: str = ""
    cc: str = ""
    rp: str = ""
    co: str = ""
    lu: str = ""
    ic: str = ""
    ur: str = ""
    start_time: str = ""
    end_time: str = ""
    
    @classmethod
    def get_column_widths(cls) -> list:
        """Get list of column widths"""
        return [width for _, width in cls.COLUMN_SPEC]
    
    @classmethod
    def get_column_names(cls) -> list:
        """Get list of column names"""
        return [name for name, _ in cls.COLUMN_SPEC]
    
    @classmethod
    def get_header_names(cls) -> list:
        """Get display names for headers"""
        return [
            "Vessel_ID", "Type", "LOA", "Beam", "GT", "Draft", "Height",
            "Movement_ID", "Location_From", "Location_To",
            "TB", "TS", "WO", "WB", "CC", "RP", "CO", "LU", "IC", "UR",
            "Start_Time", "End_Time"
        ]
    
    @classmethod
    def from_fixed_width_line(cls, line: str):
        """Parse a fixed-width format line into PTMSRow"""
        values = []
        pos = 0
        
        for field_name, width in cls.COLUMN_SPEC:
            if pos + width <= len(line):
                value = line[pos:pos + width].strip()
            else:
                value = line[pos:].strip() if pos < len(line) else ""
            values.append(value)
            pos += width
        
        # Create instance with parsed values
        return cls(**dict(zip(cls.get_column_names(), values)))
    
    def normalize_loa(self):
        """Remove .0 from LOA if present"""
        if self.loa.endswith(".0"):
            self.loa = self.loa[:-2]
    
    def set_purpose(self, purpose_dict: dict):
        """Set anchorage purpose flags from dictionary"""
        self.tb = purpose_dict.get("TB", self.tb)
        self.ts = purpose_dict.get("TS", self.ts)
        self.wo = purpose_dict.get("WO", self.wo)
        self.wb = purpose_dict.get("WB", self.wb)
        self.cc = purpose_dict.get("CC", self.cc)
        self.rp = purpose_dict.get("RP", self.rp)
        self.co = purpose_dict.get("CO", self.co)
        self.lu = purpose_dict.get("LU", self.lu)
        self.ic = purpose_dict.get("IC", self.ic)
        self.ur = purpose_dict.get("UR", self.ur)
    
    def get_purpose_dict(self) -> dict:
        """Get current purpose flags as dictionary"""
        return {
            "TB": self.tb,
            "TS": self.ts,
            "WO": self.wo,
            "WB": self.wb,
            "CC": self.cc,
            "RP": self.rp,
            "CO": self.co,
            "LU": self.lu,
            "IC": self.ic,
            "UR": self.ur
        }
    
    def to_list(self) -> list:
        """Convert to list in exact column order"""
        return [getattr(self, name) for name, _ in self.COLUMN_SPEC]
    
    def to_fixed_width_line(self) -> str:
        """Format row as fixed-width string with exact spacing"""
        line = ""
        for (field_name, width) in self.COLUMN_SPEC:
            value = getattr(self, field_name)
            line += str(value).ljust(width)
        return line.rstrip()
    
    @classmethod
    def header_line(cls) -> str:
        """Generate header line with proper fixed-width formatting"""
        line = ""
        for header, (_, width) in zip(cls.get_header_names(), cls.COLUMN_SPEC):
            line += header.ljust(width)
        return line.rstrip()
    
    def __repr__(self):
        return f"PTMSRow(vessel={self.vessel_id}, movement={self.movement_id}, {self.location_from}→{self.location_to})"