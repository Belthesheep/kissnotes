# kissnotes

A minimalist transparent notepad with bright green text that floats over your desktop. Keep It Simple, Stupid.

![kissnotes in action](screenshot.png)

## Features

- **Translucent background** - makes it a bit less obtrusive
- **Bright green terminal-style text** - high visibility, easy to read
- **Frameless window** - drag using the small green handle in the top-left corner
- **Always on top** - stays visible over other windows
- **Timestamp saves** - automatically names notes as `note_YYYYMMDD_HHMMSS.txt`
- **Keyboard shortcuts** - no mouse required
- **Cross-platform** - works on Windows and Linux

## Installation

### Option 1: Standalone Executable (Recommended)

1. Download the latest release from the [Releases](https://github.com/belthesheep/kissnotes/releases) page
2. Extract the `.exe` file
3. Run `kissnotes.exe`

That's it! All dependencies are bundled in the executable, hence the unacceptably large size. Such is python for beginners.

### Option 2: Run from Source

**Requirements:**
- Python 3.6+
- PyQt5

```bash
# Clone the repo
git clone https://github.com/belthesheep/kissnotes.git
cd kissnotes

# Install dependencies
pip install PyQt5

# Run
python notepad.py
```

### Keyboard Shortcuts

- `Ctrl+S` - Save note with timestamp name
- `Ctrl+C` - Copy selected text
- `Ctrl+X` - Cut selected text
- `Ctrl+V` - Paste
- `Ctrl+Q` - Quit

### Moving the Window

Click and drag the small green box in the top-left corner to move the window around your screen.

## Customization

Edit `notepad.py` to customize:

- **Text color**: Change `color: #00ff00;` in the stylesheet
- **Background opacity**: Adjust `rgba(10, 10, 10, 90)` (last number is opacity: 0-255)
- **Font size**: Modify `font-size: 16pt;`
- **Window size**: Change `self.setGeometry(100, 100, 500, 400)`

## Why kissnotes?

Because often all you need is to write something down quick.

## Contributing

Fork it all you want, I'm far too dumb and lazy to really deal with direct contributions, especially when it's almost perfect to me and I'm clearly biased.

## License

GPL v3 - See [LICENSE](LICENSE) file for details.

This project uses PyQt5, which is also licensed under GPL v3.