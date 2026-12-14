from enum import IntEnum
from typing import Callable


class WasherStatus(IntEnum):
    ERROR_UNSPUN = -5
    ERROR_UNWASHED = -4
    ERROR_UNLOADED = -3
    ERROR_OVERLOAD = -2
    ERROR_BAD_STATE = -1
    IDLE = 0
    LOADED = 1
    WASHING = 2
    SPINNING = 3


type on_status_changed = Callable[[Washer], None]


class WashException(Exception):

    def __init__(self, washer, message: str = "Errore durante il lavaggio") -> None:
        super().__init__(message)
        self.washer = washer


class Washer:

    def __init__(
        self, name: str, max: int = 10, status_callback: on_status_changed | None = None
    ):
        self._name = name
        self._max = max
        self._callback = status_callback
        self._change_status(WasherStatus.IDLE)

    def _change_status(self, status: WasherStatus):
        self._status = status
        if self._callback is not None:
            self._callback(self)

    def load(self, kg: int):
        if self._status == WasherStatus.IDLE:
            if kg > self._max:
                self._status = WasherStatus.ERROR_OVERLOAD
                raise WashException(self)
            else:
                self._change_status(WasherStatus.LOADED)
                self._kg = kg

    def wash(self):
        if self._status == WasherStatus.LOADED:
            self._change_status(WasherStatus.WASHING)
        else:
            self._status = WasherStatus.ERROR_UNLOADED
            raise WashException(self)

    def spinning(self):
        if self._status == WasherStatus.WASHING:
            self._change_status(WasherStatus.SPINNING)
        else:
            self._status = WasherStatus.ERROR_UNWASHED
            raise WashException(self)

    def stop(self):
        if self._status == WasherStatus.SPINNING:
            self._change_status(WasherStatus.IDLE)
        else:
            self._status = WasherStatus.ERROR_UNSPUN
            raise WashException(self)
