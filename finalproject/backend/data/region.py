class Region:
    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, region_name: str):
        self._name = region_name

    @property
    def id(self) -> int:
        return self._id

    @id.setter
    def id(self, id: int):
        self._id = id

    def __init__(self, id: int, region_name: str) -> None:
        self._name = region_name
        self._id = id
