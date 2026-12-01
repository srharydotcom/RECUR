# Study Revisor

Which past question should I try next, and which lecture explains the step I missed?

Study Revisor is a question-first revision library built with Codex for three HKU engineering courses. Browse 262 indexed practice entries across 27 papers. Each guide groups questions by solution method and ranks the methods by the number of distinct papers in which they occur.

| Course | Papers | Practice entries |
| --- | ---: | ---: |
| [COMP2119 · Data structures and algorithms](guides/COMP2119.md) | 8 | 76 |
| [ELEC2346 · Circuit analysis](guides/ELEC2346.md) | 9 | 87 |
| [ELEC2441 · Computer organization](guides/ELEC2441.md) | 10 | 99 |

### Try a revision session

Open the circuit analysis guide and find **DC Thevenin and Norton equivalents**. Eight entries across seven papers exercise this method. Start with the December 2020 B5 problem. Check the Chapter 4 references if you get stuck finding the terminal equivalent, then try the December 2019 Q4 problem. The guide records where the supplied slides only partially cover an extension.

### Generate a personal guide

Use Python 3.9 or newer. The script uses the standard library.

~~~sh
python revisor.py ELEC2346 --topic Thevenin
python revisor.py ELEC2346 --topic Thevenin --library "/path/to/course-study-library" --output practice.md
~~~

Open the saved Markdown in a local viewer that supports file links. Supply PDFs under COURSE/past-papers and COURSE/lecture-slides using the filenames in the indexes. The generator links available files and identifies missing ones. The public guides give question identifiers and lecture references for readers using their own copies.

### How the ranking works

The indexes contain course-specific method labels and lecture mappings assembled during the original Codex-assisted revision work. The Python tool groups those annotations and counts distinct paper files per method. Two subparts of the same paper can increase the practice count while adding only one to the paper count. Within each group, curated priority entries appear first, followed by the most recent papers. Historical frequency describes this collection. Lecture references vary from a whole deck to an exact PDF page.

### Credits

Created by Srihari Pradeep. The original course-folder organization was inspired by [Jungheo Bryan’s year-2-s1 repository](https://github.com/jhbryan0817-del/year-2-s1). The public edition contains the study indexes and guide generator. Course PDFs stay in the reader’s local library.
