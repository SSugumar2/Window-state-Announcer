# -*- coding: UTF-8 -*-
# Window State Announcer - NVDA global plugin
# Copyright (C) Sugumar S, Adil Shaikh
# This file is covered by the GNU General Public License, version 2 or later.
# See the file COPYING.txt for more details.

import ctypes
from ctypes import wintypes

import addonHandler
import api
import globalPluginHandler
import ui
from logHandler import log
from scriptHandler import script

# Load this add-on's own translations, so _() uses them instead of NVDA's.
addonHandler.initTranslation()

# Windows API constants
GA_ROOT = 2
CLASS_NAME_BUFFER_SIZE = 256

# Window classes of the Windows shell.
# Desktop: "Progman" normally; "WorkerW" after Windows+D or when a wallpaper slideshow is active.
DESKTOP_CLASSES = frozenset({"Progman", "WorkerW"})
# Taskbar: primary monitor and additional monitors.
TASKBAR_CLASSES = frozenset({"Shell_TrayWnd", "Shell_SecondaryTrayWnd"})

# Set up user32 function signatures
user32 = ctypes.windll.user32
user32.GetAncestor.argtypes = [wintypes.HWND, wintypes.UINT]
user32.GetAncestor.restype = wintypes.HWND
user32.GetForegroundWindow.argtypes = []
user32.GetForegroundWindow.restype = wintypes.HWND
user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetClassNameW.restype = ctypes.c_int
user32.IsZoomed.argtypes = [wintypes.HWND]
user32.IsZoomed.restype = wintypes.BOOL
user32.IsIconic.argtypes = [wintypes.HWND]
user32.IsIconic.restype = wintypes.BOOL


def _getForegroundRootWindow() -> int | None:
	"""Return the handle of the top-level foreground window, or None if there is none."""
	obj = api.getForegroundObject()
	hwnd = getattr(obj, "windowHandle", None) if obj else None
	if not hwnd:
		# Fall back to asking Windows directly.
		hwnd = user32.GetForegroundWindow()
	if not hwnd:
		return None
	rootHwnd = user32.GetAncestor(hwnd, GA_ROOT)
	return rootHwnd or hwnd


def _getClassName(hwnd: int) -> str:
	buffer = ctypes.create_unicode_buffer(CLASS_NAME_BUFFER_SIZE)
	if user32.GetClassNameW(hwnd, buffer, CLASS_NAME_BUFFER_SIZE) == 0:
		return ""
	return buffer.value


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
	# Translators: The category name in the Input Gestures dialog.
	scriptCategory = _("Window State Announcer")

	@script(
		# Translators: Description of the command in the Input Gestures dialog.
		description=_(
			"Announces whether the active window is minimized, maximized, or normal, "
			"or whether focus is on the desktop or the taskbar.",
		),
		gesture="kb:NVDA+windows+space",
		speakOnDemand=True,
	)
	def script_announceWindowState(self, gesture):
		hwnd = _getForegroundRootWindow()
		if not hwnd:
			# Translators: Reported when there is no foreground window.
			ui.message(_("No window detected"))
			return

		className = _getClassName(hwnd)
		log.debug(f"WindowStateAnnouncer: foreground root window class {className!r}")

		if className in DESKTOP_CLASSES:
			# Translators: Reported when focus is on the Windows desktop.
			ui.message(_("Desktop"))
		elif className in TASKBAR_CLASSES:
			# Translators: Reported when focus is on the Windows taskbar.
			ui.message(_("Taskbar"))
		elif user32.IsZoomed(hwnd):
			# Translators: Reported when the active window is maximized.
			ui.message(_("Window is maximized"))
		elif user32.IsIconic(hwnd):
			# Translators: Reported when the active window is minimized.
			ui.message(_("Window is minimized"))
		else:
			# Translators: Reported when the active window is neither maximized nor minimized.
			ui.message(_("Window is normal"))
