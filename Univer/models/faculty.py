class Faculty:
    def __init__(self, name: str, research_area: str):
        self.name = name
        self.research_area = research_area

    def __str__(self):
        return f"{self.name} ({self.research_area})"
