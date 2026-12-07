# Kaleidoscope Converter

`scheme2html.py` turns a [Kaleidoscope](https://en.wikipedia.org/wiki/Kaleidoscope_(software))
colour scheme for the classic Mac OS into a web page built from **HTML, CSS and
PNG images only, with no JavaScript**. It needs Python 3 and nothing else.

![Titanium 7, converted](screenshots/titanium7.png)

## Use it on a Mac

Open Terminal in the folder that holds the script, then run:

```bash
python3 scheme2html.py ~/Downloads/Titanium.sit --open
```

This writes `Titanium 7/index.html` (plus `style.css` and an `img/` folder)
next to the archive and opens the page in your browser. Options:

- `-o FOLDER` puts the page somewhere else.
- `--open` opens the page when it is done.
- You can pass several schemes at once. An archive that holds several schemes
  gives one page for each.

If macOS asks to install the command line developer tools the first time you
type `python3`, let it: that installs Python.

Input it reads:

- StuffIt archives (`.sit`), classic and 5.x. These compression methods are
  supported: 0 (stored), 13 and 15 (Arsenic). That covers every one of the
  4,000+ scheme archives this was tested on.
- BinHex (`.hqx`) and MacBinary (`.bin`), also when they hold a `.sit` file.
- AppleDouble files (`._name`) and bare resource forks.
- A scheme file sitting on a Mac disk: its resource fork is read directly.

## What the page shows

The top half is a desktop that works like the real thing:

- **Desktop and menus:** the desktop pattern, and a menu bar whose menus open
  on hover. Menus are drawn with the scheme's title, item, selection, divider
  and shadow pictures, plus its application-menu grabber.
- **Windows:** document, dialog, alert, movable modal and alert, utility,
  side-floating utility, utility without a title, popup, and the collapsed
  versions. The frames are built from the scheme's `wnd#` layout recipe: fixed
  pieces stay put, tiled and stretched pieces grow, the title sits in its slot,
  and widget pictures for absent boxes drop out.
- **Window behaviour:** the window you click becomes the active one and every
  other window, with its controls, switches to the inactive pictures. Close,
  zoom and collapse boxes show their pressed pictures while you hold them down,
  and grow boxes are drawn too.
- **Buttons and checkboxes:** push buttons with the default ring; bevel buttons
  in three sizes (off, on, mixed, pressed, disabled); and checkboxes and radio
  buttons (checked, mixed, traditional, pressed, disabled). These really toggle.
- **Popups and steppers:** popup menu buttons that open a working popup menu,
  arrow-only popups, and little arrows that press.
- **Scroll bars:** real scroll bars drawn with the scheme in normal,
  double-arrow and small sizes. The arrows, track and thumb all work in Safari
  and Chrome.
- **Sliders and progress:** sliders in all six directions, with tick marks,
  that slide. Progress bars, including an animated barber pole.
- **Tabs and lists:** large and small tabs that switch panes. A Finder list
  view with its header, sort column, list colours, divider lines and disclosure
  triangles that open (animated), plus placards.
- **Other parts:** dialog and alert backgrounds, alert icons, the icon-view and
  desktop-name backgrounds, and the scheme's custom cursor.
- **Appearance window:** pick any of the scheme's highlight, progress bar or
  scroll thumb colours and the page changes, using pure CSS.
- **About window:** the about box picture, credits, version and the scheme's
  sounds.

Below the desktop is the full parts list:

- every window kind, both active and inactive;
- every stretchable part shown stretched;
- every `cicn`, `ppat`, `PICT`, icon and cursor in the scheme, with its ID and
  role (parts the page has no use for are marked in red);
- every colour table.

Some parts are drawn here even though the scheme engine in
[AsmOS](https://github.com/badcarbine/asmos) does not use them yet: sliders,
tabs, bevel buttons, popups, list views, sounds, cursors and the colour
choices.

## Notes

- The menus, window activation, tabs and toggles use CSS only (`:hover`,
  `:focus-within`, `:checked`, `:has()` and `<details>`), so a current
  browser is needed. Safari 15.4 and later is fine.
- The themed scroll bars use `::-webkit-scrollbar`, so they appear in Safari
  and Chrome. Firefox shows its own scroll bars.
- Text uses Charcoal or Chicago if they are installed, and falls back to
  Geneva or the system font.
- The window recipe follows the decoded Kaleidoscope 2.3.1 rules documented
  in [scriptoscope](https://github.com/khawkins98/scriptoscope).
