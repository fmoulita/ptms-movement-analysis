class PTMSFormatter:
    HEADERS = [
        "Vessel_ID","Type","LOA","Beam","GT","Draft","Height",
        "Movement_ID","Location_From","Location_To",
        "TB","TS","WO","WB","CC","RP","CO","LU","IC","UR",
        "Start_Time","End_Time"
    ]

    COLUMN_WIDTHS = [
        11,5,7,8,11,5,13,12,15,9,
        5,5,5,5,5,5,5,5,5,5,
        31,30
    ]

    def format_line(self, data):
        line = ""
        for i, item in enumerate(data):
            line += str(item).ljust(self.COLUMN_WIDTHS[i])
        return line.rstrip()

    def header_line(self):
        return self.format_line(self.HEADERS)
