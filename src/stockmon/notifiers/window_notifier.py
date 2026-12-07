from abc import ABC, abstractmethod
import pandas as pd
from stockmon.notifiers.base import Notifier
from desktop_notifier import DesktopNotifierSync, Urgency, Icon
from pathlib import Path

notifier = DesktopNotifierSync(
    app_name="stockmon.",
    app_icon=Icon(path=(Path(__file__).parent.parent / "assets" / "mascot.png").resolve())
)

class WindowNotifier(Notifier):
    def notify (self, text : str, title : str = None, urgency : int = 2) -> None:
        urgency = max(0,min(2,urgency))
        notifier.send(
            title=title or "Stockmon",
            message=text,
            urgency=[Urgency.Low, Urgency.Normal, Urgency.Critical][urgency]
        )

    def is_avaliable(self):
        return True