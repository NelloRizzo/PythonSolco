class Company:

    def __init__(
        self,
        name: str,
        iva: str | None,
        cf: str | None,
        address: str,
        city: str,
        city_id: int,
    ) -> None:
        self._name = name
        self._iva = iva
        self._cf = cf
        self._address = address
        self._city = city
        self._city_id = city_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def iva(self) -> str:
        return self._iva or ""

    @property
    def cf(self) -> str:
        return self._cf or ""

    @property
    def city_name(self) -> str:
        return self._city

    @property
    def city_id(self) -> int:
        return self._city_id

    @property
    def address(self) -> str:
        return self._address
