# 🗂️ File Organizer Tool

![Python](https://img.shields.io/badge/Python-3.x-blue)
![License](https://img.shields.io/badge/License-MIT-green)

A simple Python script to automatically **organize your files by type**, handle duplicates safely, and keep your folders tidy.

---

## 🚀 Features

- **Organize by file type**:
  - **Images**: `.jpg`, `.jpeg`, `.png`
  - **Documents**: `.pdf`, `.docx`, `.txt`, `.xlsx`
  - **Videos**: `.mp4`, `.mkv`
  - **Others**: Everything else

- **Duplicate handling**:
  - Detect duplicates using **MD5 hashes**
  - Automatically move duplicates to a `DuplicateFile` folder instead of deleting

- **Dry-run mode**: Preview all changes without moving or deleting files

- **Safe moves**: Automatically handles filename collisions

- **Logging**: Actions are saved to `log.txt`

---

## 📦 Installation

1. Clone this repository:

```bash
git clone https://github.com/yourusername/file-organizer.git
cd file-organizer
```

2. Make sure Python 3.x is installed. No external libraries are required.

---

## ⚡ Usage

### Organize a folder

```bash
python organizer.py --path /path/to/your/folder
```

### Dry-run mode (preview changes)

```bash
python organizer.py --path /path/to/your/folder --dry-run
```

### Duplicate handling

- Duplicates will automatically be moved to `/DuplicateFile`.
- Prevents overwriting files with the same name.

---

## 📂 Example

### Before running:

```
/Downloads
    file1.pdf
    file2.pdf
    photo1.jpg
    movie1.mp4
```

### After running:

```
/Downloads
    /Documents
        file1.pdf
        file2.pdf
    /Images
        photo1.jpg
    /Videos
        movie1.mp4
    /DuplicateFile
        duplicate_file.pdf
```

---

## ⚠️ Notes

- **Non-recursive**: Only organizes files in the top-level folder.
- **Case-insensitive**: File type detection works regardless of capitalization.
- Efficient for large files (uses chunked hashing).
- Works on Windows, macOS, and Linux.

---

## 📊 How it works (Optional Diagram)

```
[Folder with files]
       │
       ├──> /Images
       │       └─ jpg/png/jpeg files
       ├──> /Documents
       │       └─ pdf/docx/txt/xlsx files
       ├──> /Videos
       │       └─ mp4/mkv files
       └──> /DuplicateFile
               └─ duplicate files
```

---

## 📝 License

MIT License. Free to use and modify.

```

```
