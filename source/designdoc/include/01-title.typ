#import "../include/00-metadata.typ": *
#import "../../../vendormod/gui-typst/source/designdoc/components/cover.typ": cover

#show: cover.with(
  title: title,
  auth: (auth),
  uuid: uuid,
  version: version,
  caption: caption,
  abstract: abstract,
)
