# {%name%}

{%description%}

## Requirements

- [Git](https://git-scm.com/downloads)
- [Python 3](https://www.python.org/downloads/)
- [Typst 0.15.1](https://github.com/typst/typst/releases)

## Setup

Fetch `gui-typst` and create the links for the LLM tools.

```sh
python run.py setup
```

## Usage

```sh
python run.py build    # compile the documents to build/, -dip keeps the patch version
python run.py setup    # fetch or update gui-typst and create the LLM links
```

---

## Documentation

- The document is described in [source/designdoc/readme.md](source/designdoc/readme.md).

## Modules

| Module | Description |
| ------ | ----------- |
| [designdoc](source/designdoc/readme.md) | Design document. |

## Version

- Current number of each document in [version](version), one line per document.
- Changes in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE)

Third party components keep their own licenses, see [licenses/](licenses/).
