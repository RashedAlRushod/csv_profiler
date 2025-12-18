class ColumnProfile:
    def __init__(self, name: str, inferred_type: str, total: int, missing: int, unique: int):
        self.name = name
        self.inferred_type = inferred_type
        self.total = total
        self.missing = missing
        self.unique = unique

    @property 
    def missing_percentage(self) -> float:
        if self.total == 0:
            return 0.0
        return (self.missing / self.total)

#test the class and property
x = ColumnProfile("ahmed", "idk", 105, 25, 80)
print(x.missing_percentage)











