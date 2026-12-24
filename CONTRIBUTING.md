# Contributing

This repository keeps the inventory of the review article *World models as training simulators for surgical robots* up to date. New work is read against the fixed criteria of the article (the six requirements, their 19 items, and the seven roles) and added with its date.

## Suggesting a system, simulator, or dataset

Open an issue with the template **Suggest a paper**, or a pull request. Please give

- the citable source (paper, preprint, or technical report) with a DOI or arXiv identifier, and a link to code, weights, or data if they are released;
- the table it belongs to: surgical world models (`tables/table2_surgical_world_models.tex`), physics-based simulators (`tables/table1_physics_simulators.tex`), or datasets (`tables/table3_datasets.tex`);
- for a world model, the input it is conditioned on and, if the source reports one, the role in which it was used (see the role table of `README.md`).

## How a row is added

1. The full text of the source is read; an abstract alone is not enough.
2. Its row is written in the table, and its requirement items are recorded in `tables/requirement_items.csv` with the value, a short detail, and the page or section of the version read, following the rules of `tables/requirement_items.md`.
3. Its reference is added to `references/references.bib`, and `python3 scripts/build_paper_list.py` rebuilds the lists of `README.md` (`--check` reports whether they are current).
4. The addition is recorded in `CHANGELOG.md` with its date, including the counts of items that change.

Numbers are entered as the source reports them. Corrections to an existing row need the page of the source that supports them.

## What stays fixed

The requirements, the items, the recording rules, and the roles are those of the article. A proposal to change them is welcome as an issue, but it is discussed separately and is not made in the course of adding a row.
