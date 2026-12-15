# New Document Type

How to add another type of document next to `designdoc`.

1. Create `source/<type>/` named after the type, without the project name.
2. Add a `main.typ` as the entry point, and a `readme.md` that describes the type.
3. Put each section in `source/<type>/include/`, numbered in reading order.
4. Import the components from `vendormod/gui-typst`, never copy them.
5. Add a row to the modules table of `readme.md`.
6. Run `python run.py build` and check the result in `build/`.
