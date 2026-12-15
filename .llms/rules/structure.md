# Structure Exceptions

This repository is an exception to the project structure documentation.

- The folders in `source/` are templates for types of documents, such as `designdoc`.
  - A new type of document gets its own folder, named after the type.
  - They are not modules, so they do not carry the project name.
- The folder `vendormod/gui-typst` is never committed to this repository.
  - `.gitignore` ignores it, and `python run.py setup` downloads it.
  - A project created from this template adds it as a submodule.
