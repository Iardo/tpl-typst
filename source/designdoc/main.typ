#import "./include/00-metadata.typ": *
#import "../../vendormod/gui-typst/source/designdoc/constants/constants.typ": *
#import "../../vendormod/gui-typst/source/designdoc/utils/numbers.typ": *
#import "../../vendormod/gui-typst/source/designdoc/components/header.typ": *
#import "../../vendormod/gui-typst/source/designdoc/components/footer.typ": *
#import "../../vendormod/gui-typst/source/designdoc/theme/set-block.typ": *
#import "../../vendormod/gui-typst/source/designdoc/theme/set-figure.typ": *
#import "../../vendormod/gui-typst/source/designdoc/theme/set-heading.typ": *
#import "../../vendormod/gui-typst/source/designdoc/theme/set-link.typ": *
#import "../../vendormod/gui-typst/source/designdoc/theme/set-list.typ": *
#import "../../vendormod/gui-typst/source/designdoc/theme/set-outline.typ": *
#import "../../vendormod/gui-typst/source/designdoc/theme/set-paragraph.typ": *
#import "../../vendormod/gui-typst/source/designdoc/theme/set-references.typ": *
#import "../../vendormod/gui-typst/source/designdoc/theme/set-table.typ": *
#import "../../vendormod/gui-typst/source/designdoc/theme/set-text.typ": *

// Config
// ---------------
#show: set-block
#show: set-figure
#show: set-heading
#show: set-link
#show: set-list
#show: set-outline
#show: set-paragraph
#show: set-references
#show: set-table
#show: set-text
#show: set-text-raw

// Document
// ----
#set document(
  title: [#title],
  author: auth,
  date: datetime.today(),
)

// Kept here, set-page from gui-typst cannot see the title and version of this document
// Page
// ----
#set page(
  numbering: number-page,
  margin: (x: 2cm, y: 2.5cm),
  header: context {
    if counter(page).get().first() > 1 [
      #show: header_el.with(
        title: title,
        version: version,
      )
    ]
  },
  footer: context {
    show: footer_el.with()
  }
)

// Overrides the theme that comes with gui-typst
#set raw(theme: "/assets/themes/eiffel.tmtheme")


// Content
// ---------------
#include "./include/00-metadata.typ"
#include "./include/01-title.typ"
// #include "./include/02-table-of-contents.typ"
#init_page_numbering()
// #include "./include/03-introduction.typ"
// #include "./include/04-architecture.typ"
// #include "./include/05-design.typ"
// #include "./include/06-dependencies.typ"
// #include "./include/07-appendix.typ"
// #include "./include/08-glossary.typ"
// #include "./include/09-table-of-figures.typ"
// #include "./include/10-table-of-tables.typ"
// #include "./include/11-bibliography.typ"
