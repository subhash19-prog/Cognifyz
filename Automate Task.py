import shutil
from pathlib import Path

def organize_directory(directory_path: str):
    """
    Scans a directory and moves files into categorized subfolders 
    based on their file extensions.
    """
    base_dir = Path(directory_path)
    if not base_dir.exists() or not base_dir.is_dir():
        print(f"Error: The directory '{directory_path}' does not exist.")
        return
    categories = {
        "Images": ['.jpeg', '.jpg', '.png', '.gif', '.svg'],
        "Documents": ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.csv'],
        "Archives": ['.zip', '.tar', '.gz', '.rar'],
        "Media": ['.mp4', '.mp3', '.mkv', '.wav', '.mov'],
        "Code": ['.py', '.html', '.css', '.js', '.json']
    }
    extension_map = {
        ext: folder_name 
        for folder_name, extensions in categories.items() 
        for ext in extensions
    }

    print(f"--- Organizing '{base_dir.name}' ---")
    moved_count = 0
    for item in base_dir.iterdir():
        if item.is_file():
            file_extension = item.suffix.lower()
            target_folder_name = extension_map.get(file_extension, "Others")
            target_folder_path = base_dir / target_folder_name
            target_folder_path.mkdir(exist_ok=True)
            destination = target_folder_path / item.name
            
            try:
                if not destination.exists():
                    shutil.move(str(item), str(destination))
                    print(f"Moved: {item.name:30} -> {target_folder_name}/")
                    moved_count += 1
                else:
                    print(f"Skipped: {item.name:28} (File already exists in target)")
            except PermissionError:
                print(f"Error: Permission denied to move '{item.name}'. Is it open in another program?")

    print(f"\nDone! Successfully sorted {moved_count} files.")
if __name__ == "__main__":
    
    target_path = input("Enter the absolute path of the folder to organize: ")
    organize_directory(target_path)