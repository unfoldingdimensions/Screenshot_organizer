# Screenshot Organizer

A Python application that automatically organizes screenshots into a clean folder structure, runs on the first startup of each day, and displays a GUI notification showing the number of screenshots organized.

## Features

- **Automatic Organization**: Organizes screenshots by creation date into a structured folder hierarchy
- **Smart Folder Structure**: 
  - Month folders: `Jan 2026`, `Nov 2025`
  - Day folders: `5th Jan 26, Mon`, `1st Jan 26, Wed`
- **Sequential Naming**: Files are renamed as `Screenshot_001.png`, `Screenshot_002.jpg`, etc.
- **First Run Detection**: Only runs once per day on the first startup
- **GUI Notification**: Shows a popup with the number of screenshots organized
- **Error Handling**: Continues processing even if individual files fail

## Folder Structure

```
Pictures/
└── OrganizedScreenshots/
    ├── Jan 2026/
    │   ├── 5th Jan 26, Mon/
    │   │   ├── Screenshot_001.png
    │   │   ├── Screenshot_002.jpg
    │   │   └── ...
    │   ├── 1st Jan 26, Wed/
    │   └── ...
    └── Nov 2025/
        └── ...
```

## Requirements

- Python 3.6 or higher
- Windows operating system
- All dependencies are built-in Python modules (no external packages required)

## Installation

1. Download or clone this repository to your desired location
2. Ensure Python is installed and accessible from the command line

## Setup

### 1. Configure Autorun (Recommended)

**Important**: Task Scheduler requires Administrator privileges. You have two options:

**Option A: Using the batch file (Easiest)**
1. Right-click on `setup_as_admin.bat`
2. Select "Run as Administrator"
3. Follow the prompts

**Option B: Using PowerShell/Command Prompt**
1. Right-click on PowerShell or Command Prompt
2. Select "Run as Administrator"
3. Navigate to the project directory:
   ```bash
   cd "E:\New Personal Projects\Screenshot_organizer"
   ```
4. Run the setup script:
   ```bash
   python setup_autorun.py
   ```

This will create a Windows Task Scheduler entry that runs the organizer on user logon. The script checks if it has already run today, so it will only process screenshots once per day.

### 2. Manual Run

You can also run the organizer manually:

```bash
python screenshot_organizer.py
```

## Configuration

Edit `config.py` to customize:

- **Source Directory**: Default is `C:\Users\[Username]\Pictures\Screenshots`
- **Destination Directory**: Default is `C:\Users\[Username]\Pictures\OrganizedScreenshots`
- **Image Extensions**: Supported formats (default: .png, .jpg, .jpeg, .gif, .bmp, .webp, .tiff, .tif)

## How It Works

1. **First Run Detection**: The script checks a timestamp file to see if it has already run today
2. **File Scanning**: Scans the source directory for image files
3. **Date Extraction**: Reads the creation date of each file
4. **Folder Creation**: Creates the appropriate month and day folders if they don't exist
5. **File Organization**: Moves and renames files sequentially within each day folder
6. **Summary Display**: Shows a GUI popup with the number of screenshots organized

## Removing Autorun

To remove the autorun functionality:

```bash
python setup_autorun.py remove
```

## File Naming

- Files are renamed sequentially: `Screenshot_001.png`, `Screenshot_002.jpg`, etc.
- If a filename already exists, a number suffix is added: `Screenshot_001_001.png`
- Files are organized by their creation date (falls back to modification date if unavailable)

## Troubleshooting

### "Access is denied" error when setting up autorun
- **Solution**: Run the setup script as Administrator
  - Right-click PowerShell/Command Prompt → "Run as Administrator"
  - Or use the provided `setup_as_admin.bat` file (right-click → "Run as Administrator")

### Script doesn't run on startup
- Check that the Task Scheduler entry was created successfully
- Verify the Python path in the task is correct
- Check Windows Event Viewer for errors
- Ensure the Task Scheduler service is running

### Files not being organized
- Verify the source directory path in `config.py` is correct
- Check that files have valid creation dates
- Ensure you have write permissions to the destination directory

### GUI doesn't appear
- The GUI only appears if files were organized or errors occurred
- If no screenshots are found, the script exits silently

## License

This project is provided as-is for personal use.

