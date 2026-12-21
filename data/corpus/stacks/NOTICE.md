# Stacks corpus sidecar · notice

The statements in `corpus.jsonl` and the tag index `tags.txt` are extracted
verbatim from the [Stacks Project](https://stacks.math.columbia.edu)
(github.com/stacks/stacks-project) at the upstream commit recorded in the
corpus meta line. That work is licensed under the GNU Free Documentation
License; the license text travels here as `COPYING-stacks`. Tags are the
Stacks Project's permanent identifiers; this directory adds only mappings.

Generated files: regenerate with `python3 -I scripts/build_stacks_corpus.py
<checkout>`; never edit by hand. Nothing in this directory is loaded by the
atlas app or bundled; corpus membership asserts nothing in the live graph,
and promotion goes through the crosswalk, register and claims pipeline with
named human review.
