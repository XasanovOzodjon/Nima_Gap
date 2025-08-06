from . import errors
from .users import menu_keys, start, help, settings
from . import groups
from . import channels

def register_handlers(dp):
    start.register_handlers(dp)
    help.register_handlers(dp)
    menu_keys.register_handlers(dp)
    settings.register_handlers(dp)
