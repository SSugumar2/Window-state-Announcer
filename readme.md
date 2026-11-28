# Window State Announcer (NVDA Add-on)

* Authors: Sugumar S, Adil Shaikh
* Source code: [GitHub repository](https://github.com/SSugumar2/Window-state-Announcer)

This NVDA add-on provides a simple command to announce the current state of the active window.

When triggered, it reports one of the following:

- The window is maximized
- The window is minimized
- The window is in its normal state
- Focus is on the desktop
- Focus is on the taskbar

The add-on works as a global plugin and does not announce anything automatically.

## Usage

- Press **NVDA + Windows + Space**
- NVDA will announce the state of the currently active window

The announcement is on-demand and does not interrupt ongoing speech.
You can change the shortcut in NVDA's Input Gestures dialog, under the "Window State Announcer" category.

## Notes

- The add-on uses standard Windows APIs to determine window state.
- If no valid foreground window is detected, NVDA will announce that no window is available.
- No settings or configuration are required.

## Compatibility

- Requires NVDA 2025.2 or later.
- Tested as a global plugin only.

## Authors

- Sugumar S (primary author and maintainer) <ssugumar2001@gmail.com>
- Adil Shaikh <ah.shaikh97@gmail.com>

## License

This add-on is distributed under the GNU General Public License, version 2 or later.
See `COPYING.txt` for full license details.
