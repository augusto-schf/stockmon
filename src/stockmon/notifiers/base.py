from abc import ABC, abstractmethod
import pandas as pd

class Notifier(ABC):
    @abstractmethod
    def notify(self, text : str, title : str = None, urgency : str = None) -> None: ...

    @abstractmethod
    def is_avaliable(self) -> bool: ...
