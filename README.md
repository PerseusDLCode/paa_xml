# xml
Copies of the original XML metadata for Perseus Art and Archaeology.

`original/` is the authoritative copy: the XML files exactly as exported, with their DTDs.

A second copy of the 22 XML files used to sit at the top level of this repository ("original xml files with entities resolved"). It was removed because it was damaged: `&ccedil;` had become U+1DD7 (combining cedilla) instead of U+00E7 in 469 places, 270 entity references were left unresolved (so four files were not well-formed XML), and whitespace had been altered. It contained no deliberate corrections, and nothing we could find read it. If an entity-resolved version is needed, generate it from `original/`. For details see `docs/paa_xml_toplevel_2026-12-09.org` in the [paa_graph_kb](https://github.com/PerseusDLCode/paa_graph_kb) repository.
