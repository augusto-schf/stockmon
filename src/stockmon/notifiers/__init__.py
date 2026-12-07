from stockmon.notifiers.base import Notifier
from stockmon.notifiers.window_notifier import WindowNotifier

def get_notifier () -> Notifier:
    return WindowNotifier()
