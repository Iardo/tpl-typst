#import "../../../vendormod/gui-typst/source/designdoc/components/table-of-figures.typ": table-of-figures

// Definition
#let tof_hide = false

#show: table-of-figures.with( 
  hide: tof_hide,
)
