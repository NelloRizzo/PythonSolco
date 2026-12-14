from .province import Province


class City:
    def __init__(self, id: int, name: str, province: Province) -> None:
        self._id = id
        self._name = name
        self._province = province

    @property
    def id(self) -> int:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def province(self) -> Province:
        return self._province

    @id.setter
    def id(self, id: int):
        self._id = id

    @name.setter
    def name(self, name: str):
        self._name = name

    @province.setter
    def province(self, province: Province):
        self._province = province
        
    @property
    def city_and_province(self)->str:
        return f"{self._name} ({self._province.acronym})"
