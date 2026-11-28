# Build customizations
# Change this file instead of sconstruct or manifest files, whenever possible.

from site_scons.site_tools.NVDATool.typings import AddonInfo, BrailleTables, SymbolDictionaries

# Since some strings in `addon_info` are translatable,
# we need to include them in the .po files.
# Gettext recognizes only strings given as parameters to the `_` function.
# To avoid initializing translations in this module we simply import a "fake" `_` function
# which returns whatever is given to it as an argument.
from site_scons.site_tools.NVDATool.utils import _


# Add-on information variables
addon_info = AddonInfo(
	# Add-on Name/identifier, internal for NVDA
	# Must be a valid folder name (no spaces recommended for the ID)
	addon_name="WindowStateAnnouncer",

	# Add-on summary/title, usually the user visible name of the add-on
	# Translators: Summary/title for this add-on
	addon_summary=_("Window State Announcer"),

	# Add-on description
	# Translators: Long description to be shown for this add-on on add-on information from add-on store
	addon_description=_("""Announces whether the active window is minimized, maximized, or normal,
or whether focus is on the desktop or the taskbar.
Press NVDA+Windows+Space to hear the state."""),

	# Version
	addon_version="0.2.0",

	# Brief changelog for this version
	# Translators: what's new content for the add-on version to be shown in the add-on store
	addon_changelog=_("""* Announces "Desktop" and "Taskbar" when focus is on them, instead of "Window is normal".
* The add-on's own translations now load correctly.
* Add-on and source URLs now point to the GitHub repository."""),

	# Author(s)
	addon_author="Sugumar S <ssugumar2001@gmail.com>, Adil Shaikh <ah.shaikh97@gmail.com>",

	# URL for the add-on documentation support
	addon_url="https://github.com/SSugumar2/Window-state-Announcer",

	# URL for the add-on repository where the source code can be found
	addon_sourceURL="https://github.com/SSugumar2/Window-state-Announcer",

	# Documentation file name
	addon_docFileName="readme.html",

	# Minimum NVDA version supported
	# MUST be a string
	addon_minimumNVDAVersion="2025.2.0",

	# Last NVDA version supported/tested
	# MUST be a string
	addon_lastTestedNVDAVersion="2025.3.0",

	# Add-on update channel
	addon_updateChannel=None,

	# Add-on license
	addon_license="GPL-2.0-or-later",

	# URL for the license document the add-on is licensed under
	addon_licenseURL="https://www.gnu.org/licenses/old-licenses/gpl-2.0.html",
)

# Define the python files that are the sources of your add-on.
# You can either list every file (using "/" as a path separator),
# or use glob expressions.
pythonSources: list[str] = ["addon/globalPlugins/windowsStateAnnouncer/*.py"]

# Files that contain strings for translation. Usually your python sources
i18nSources: list[str] = pythonSources + ["buildVars.py"]

# Files that will be ignored when building the nvda-addon file
# Paths are relative to the addon directory, not to the root directory of your addon sources.
excludedFiles: list[str] = []

# Base language for the NVDA add-on
baseLanguage: str = "en"

# Markdown extensions for add-on documentation
markdownExtensions: list[str] = []

# Custom braille translation tables
brailleTables: BrailleTables = {}

# Custom speech symbol dictionaries
symbolDictionaries: SymbolDictionaries = {}
