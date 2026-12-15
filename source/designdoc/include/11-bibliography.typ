#import "../../../vendormod/gui-typst/source/designdoc/components/bibliography.typ": references

// Definition
#let bib_hide = false
// gui-typst resolves this path from its own folder and falls two levels short of the project root
#let bib_data = "../../source/designdoc/include/11-bibliography.yml"

#show: references.with(
  hide: bib_hide,
  data: bib_data,
)
