from .region import Region


class Province:
    def __init__(self, id: int, region: Region, name: str, acronym: str) -> None:
        self._id = id
        self._region = region
        self._name = name
        self._acronym = acronym

    @property
    def id(self) -> int:
        return self._id

    @property
    def region(self) -> Region:
        return self._region

    @property
    def name(self) -> str:
        return self._name

    @property
    def acronym(self) -> str:
        return self._acronym

    @id.setter
    def id(self, id: int):
        self._id = id

    @region.setter
    def region(self, region: Region):
        self._region = region

    @name.setter
    def name(self, name: str):
        self._name = name

    @acronym.setter
    def acronym(self, acronym: str):
        self._acronym = acronym
