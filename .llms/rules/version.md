# Version File

Rules for the `version` file of this repository.

- Each document in `source/` has its own version, so the file holds one line per document.
- The file has no bare number, a line is always `<document> <version>`.
- The line starts with the name of the document folder, then one space, then `MAJOR.MINOR.PATCH`.
- A new document adds its own line, and keeps its name as the folder name.
- Update the line of a document together with its entry in `CHANGELOG.md`.
  - Example: `designdoc 0.0.892`
