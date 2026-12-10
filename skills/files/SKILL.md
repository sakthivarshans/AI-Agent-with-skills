---
name: files
description: Read, write and list files inside the safe sandbox folder.
keywords: [file, files, read, write, save, folder, open, txt, document, sandbox, list files]
tools: [list_files, read_file, write_file]
---
# Files skill

## Tool guide
- `list_files()`: see what exists first when unsure of a filename.
- `read_file(filename)` / `write_file(filename, content)`.

## Rules
Only plain filenames (no folders, no `..`). Confirm to the user what you wrote.
