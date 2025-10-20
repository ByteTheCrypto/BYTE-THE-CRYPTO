import sys
try:
    import xbmc
    import xbmcaddon
    import xbmcgui
except Exception:
    # Not running inside Kodi; exit cleanly for tests/linting
    sys.exit(0)

addon = xbmcaddon.Addon()
addon_id = addon.getAddonInfo('id')
addon_name = addon.getAddonInfo('name')
message = f"Hello from {addon_name}! This is running from {addon_id}."

dialog = xbmcgui.Dialog()
dialog.ok("Hello World Addon", message)

sys.exit(0)