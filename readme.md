# TPL-Typst

Collection of templates for Typst.

## Requirements

- [Git](https://git-scm.com/downloads)
- [Python 3](https://www.python.org/downloads/)
- [Typst 0.15.1](https://github.com/typst/typst/releases)

## Setup

1. Clone the template, and do not work inside the clone.
2. Move all files, except `.git`, to the root of your new project, and delete the clone.
3. Fill in the project, it runs only once.
4. Check the holder in `LICENSE`.
5. Fetch `gui-typst` and create the links.

```sh
git clone git@github.com:Iardo/tpl-typst.git
python run.py init <name> "<description>"
python run.py setup
```

## Usage

```sh
python run.py build    # compile the documents to build/, -dip keeps the patch version
python run.py setup    # fetch or update gui-typst and create the LLM links
```

---

## Documentation

- Guides and terms are in [docs/](docs/), reports go as in [SECURITY.md](SECURITY.md).
- The document is described in [source/designdoc/readme.md](source/designdoc/readme.md).
- The template is its own example, start at [source/designdoc/main.typ](source/designdoc/main.typ).

## Modules

| Module | Description |
| ------ | ----------- |
| [designdoc](source/designdoc/readme.md) | Template for design documents. |

## Version

- Current number of each document in [version](version), one line per document.
- Changes in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE)

Third party components keep their own licenses, see [licenses/](licenses/).
