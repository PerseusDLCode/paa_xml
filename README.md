# xml
Copies of the original XML metadata for Perseus Art and Archaeology.

`original/` is the authoritative copy: the XML files exactly as exported, with their DTDs.

A second copy of the 22 XML files used to sit at the top level of this repository ("original xml files with entities resolved"). It was removed because it was damaged: `&ccedil;` had become U+1DD7 (combining cedilla) instead of U+00E7 in 469 places, 270 entity references were left unresolved (so four files were not well-formed XML), and whitespace had been altered. It contained no deliberate corrections, and nothing we could find read it. If an entity-resolved version is needed, generate it from `original/`. For details see `docs/paa_xml_toplevel_2026-12-09.org` in the [paa_graph_kb](https://github.com/PerseusDLCode/paa_graph_kb) repository.


## Artifact ids

`artifact_ids.csv` is the register of ids for the 5,859 artifact records in `original/*Artifact.xml`. Images and texts have always had Perseus archive numbers (`Perseus:image:1990.01.2216`); artifacts were identified only by type and name. Each now has a number in the same style, `Perseus:artifact:2026.01.NNNN`. For these records NNNN is the record's position in the files, taken in file-name order; the `old_id` column has the same number in its earlier form (`aa_4361` is `2026.01.4361`).

1. Ids are opaque: the number says nothing about the record, whatever its origin.
2. Ids are never changed and never reused, even if a record is withdrawn.
3. A new record takes the next number. Software reads ids from the register and never generates them.

To add a record, append a row with the next number and an empty `old_id`. `python3 tools/check_artifact_ids.py --base origin/main` fails if an id is malformed, duplicated, changed or removed; it also runs on every pull request.



## License and credit

The data in this repository is available under the [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/) licence (CC BY-SA 4.0); the full text is in [`LICENSE`](LICENSE).

Reuse must credit the [Perseus Digital Library](http://www.perseus.tufts.edu/) in a standard bibliographic format, including a link to http://www.perseus.tufts.edu/. Each record reused should be individually identified and linked to this repository, https://github.com/PerseusDLCode/paa_xml, either in its citation or in an accompanying source list. All corrections must be offered to the Perseus Digital Library, for example as an issue or pull request here.

To identify a record, give an image its archive number (`Perseus:image:1990.01.2216`) and an artifact its type and name, or its artifact number (`Perseus:artifact:2026.01.NNNN`) where it has one.

The licence covers the records and image descriptions here, not the images themselves, whose photo credits are in the data.

Some records quote published catalogues (in `essay_text`: Caskey and Beazley, Moon, Buitron-Oliver, Shapiro, Williams). The rights in that quoted text are a separate question.

The code in tools/ is under the MIT License; see tools/LICENSE.
