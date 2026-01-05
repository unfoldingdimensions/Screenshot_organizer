"""Core organization logic for screenshots."""
import os
import shutil
from pathlib import Path
from datetime import datetime
from typing import List, Tuple


def get_ordinal_suffix(day: int) -> str:
    """Get ordinal suffix for a day (1st, 2nd, 3rd, etc.)."""
    if 10 <= day % 100 <= 20:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
    return suffix


def format_month_folder(date: datetime) -> str:
    """Format month folder name: 'Jan 2026', 'Nov 2025'."""
    return date.strftime("%b %Y")


def format_day_folder(date: datetime) -> str:
    """Format day folder name: '5th Jan 26, Mon', '1st Jan 26, Wed'."""
    day = date.day
    ordinal = get_ordinal_suffix(day)
    month_abbr = date.strftime("%b")
    year_short = date.strftime("%y")
    weekday_abbr = date.strftime("%a")
    
    return f"{day}{ordinal} {month_abbr} {year_short}, {weekday_abbr}"


def get_file_creation_date(file_path: Path) -> datetime:
    """Get file creation date. Falls back to modification date if creation date unavailable."""
    try:
        # Try to get creation time (Windows)
        creation_time = os.path.getctime(file_path)
        return datetime.fromtimestamp(creation_time)
    except (OSError, AttributeError):
        # Fallback to modification time
        mod_time = os.path.getmtime(file_path)
        return datetime.fromtimestamp(mod_time)


def get_next_screenshot_number(day_folder: Path, extension: str) -> int:
    """Get the next sequential number for screenshot naming in a day folder."""
    if not day_folder.exists():
        return 1
    
    existing_files = list(day_folder.glob(f"Screenshot_*.{extension.lstrip('.')}"))
    if not existing_files:
        return 1
    
    # Extract numbers from existing files
    numbers = []
    for file in existing_files:
        try:
            # Extract number from filename like "Screenshot_001.png"
            name = file.stem
            if name.startswith("Screenshot_"):
                num_str = name.replace("Screenshot_", "")
                numbers.append(int(num_str))
        except ValueError:
            continue
    
    return max(numbers, default=0) + 1


def get_unique_filename(dest_file: Path) -> Path:
    """Get a unique filename if the destination file already exists."""
    if not dest_file.exists():
        return dest_file
    
    # File exists, add number suffix
    stem = dest_file.stem
    suffix = dest_file.suffix
    parent = dest_file.parent
    counter = 1
    
    while True:
        new_name = f"{stem}_{counter:03d}{suffix}"
        new_path = parent / new_name
        if not new_path.exists():
            return new_path
        counter += 1


def organize_screenshots(source_dir: Path, dest_dir: Path, image_extensions: set) -> Tuple[int, List[str]]:
    """
    Organize screenshots from source directory to destination directory.
    
    Returns:
        Tuple of (count of organized files, list of error messages)
    """
    if not source_dir.exists():
        return 0, [f"Source directory does not exist: {source_dir}"]
    
    organized_count = 0
    errors = []
    
    # Find all image files in source directory
    image_files = []
    for ext in image_extensions:
        image_files.extend(source_dir.glob(f"*{ext}"))
        image_files.extend(source_dir.glob(f"*{ext.upper()}"))
    
    if not image_files:
        return 0, []
    
    # Group files by their creation date
    files_by_date = {}
    for file_path in image_files:
        try:
            creation_date = get_file_creation_date(file_path)
            date_key = creation_date.date()
            
            if date_key not in files_by_date:
                files_by_date[date_key] = []
            files_by_date[date_key].append((file_path, creation_date))
        except Exception as e:
            errors.append(f"Error processing {file_path.name}: {str(e)}")
            continue
    
    # Organize files by date
    for date_key, file_list in files_by_date.items():
        # Create month folder
        # Use the first file's date to determine month folder name
        sample_date = file_list[0][1]
        month_folder_name = format_month_folder(sample_date)
        month_folder = dest_dir / month_folder_name
        month_folder.mkdir(parents=True, exist_ok=True)
        
        # All files in file_list have the same date, so same day
        # Use the first file's date for day folder name
        day_date = file_list[0][1]
        day_folder_name = format_day_folder(day_date)
        day_folder = month_folder / day_folder_name
        day_folder.mkdir(parents=True, exist_ok=True)
        
        # Sort files by creation time within the day
        file_list.sort(key=lambda x: x[1])
        
        # Move and rename files sequentially
        for file_path, creation_date in file_list:
                try:
                    extension = file_path.suffix.lower()
                    
                    # Get next sequential number for this day
                    next_num = get_next_screenshot_number(day_folder, extension)
                    
                    # Create new filename
                    new_filename = f"Screenshot_{next_num:03d}{extension}"
                    dest_file = day_folder / new_filename
                    
                    # Handle duplicates
                    dest_file = get_unique_filename(dest_file)
                    
                    # Move file
                    shutil.move(str(file_path), str(dest_file))
                    organized_count += 1
                    
                except Exception as e:
                    errors.append(f"Error moving {file_path.name}: {str(e)}")
                    continue
    
    return organized_count, errors

