# TPL-Typst

Rules for how anything in this project is written.
These apply always, to every file, comment, docstring, and skill, and are loaded here so they are never missed.

## Project

Typst template for design documents, the components come from `gui-typst`.

- `python run.py init` turns a copy of the template into a new project, only once.
- `python run.py setup` fetches or updates `vendormod/gui-typst` and creates the links.
- `python run.py build` compiles to `build/`, it also raises the patch version, `-dip` keeps it.
- `CHANGELOG.md` lists the changes of each version, update it together with `version`.
- `assets/` holds the fonts, images and code themes.
- `scripts/` holds the scripts, each one inside a group folder and registered in `run.py`.
- `source/designdoc/` holds the document, `main.typ` is its entry point.
- `vendormod/` is downloaded code, do not edit it.
- `version` is the only place with the version numbers, one line per document with its name first, see `.llms/rules/version.md`.

## Environment file

The file `.llms/env.md` stores global variables the project uses internally.
They are not necessarily defined anywhere else, like a shell or a `.env` file.
Skills read them to get context about the project, so keep the file up to date.

## Reference skills

These hold the project's own rules and data.
They are not loaded up front, read the one that covers the area a task touches, before starting on it.

No skills defined yet.
Once a project adds skills under `.llms/skills/`, list each one here as a row with its path and what it covers.

| Skill | What it covers  |
| ----- | --------------- |
|       |                 |
