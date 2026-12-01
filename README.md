# Study Revisor

## Open a revision tracker

[Computer organization · ELEC2441](https://raw.githack.com/srharydotcom/study-revisor/main/trackers/ELEC2441.html) · [Circuit analysis · ELEC2346](https://raw.githack.com/srharydotcom/study-revisor/main/trackers/ELEC2346.html) · [Data structures and algorithms · COMP2119](https://raw.githack.com/srharydotcom/study-revisor/main/trackers/COMP2119.html)

Check **Done** beside a question to update the question and concept counters. Progress is saved in the browser on this device. To open a cited paper or slide, select your local course folder under **Open your paper and slide PDFs**. For offline use, download the repository and open any HTML file in [trackers](trackers/).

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

### Build a revisor for your own course

Start with two past papers and one lecture deck. Two papers give you a way to check whether the same method really recurs before indexing a whole course.

1. **Set up your folders.** Download or clone this repository. Keep your PDFs in a separate library, for example `my-library/MATH101/past-papers/` and `my-library/MATH101/lecture-slides/`. Use one file per paper and keep the filenames stable.
2. **Draft a question index.** You can write it yourself or use the prompt below with Codex. Give it access to the course folder and save the reviewed result as `data/MATH101.json` in the repository.

   > Read the two papers and the lecture deck in my MATH101 folder. Create a JSON array using the example below. Make one entry per independently solvable question or subpart. Summarize the task in your own words. Give questions the same method label when they require the same solution steps. Use the actual filenames and 1-based PDF viewer pages. For each lecture reference, find the page that explains the step. Leave lecture_references empty if you cannot verify a match. Flag unreadable pages or uncertain dates for my review.

   Example entry with illustrative filenames and page numbers:

   ```json
   [
     {
       "date": "2025-05-12",
       "file": "spring-2025.pdf",
       "question": "Q2(b)",
       "page": 3,
       "method": "Integration by parts",
       "task": "Evaluate a definite integral by choosing which factor to differentiate.",
       "lecture_references": ["lecture-slides/integration.pdf#page=12"]
     }
   ]
   ```

3. **Check a repeated method.** Open one question from each paper and write down the first solution step for both. For example, two integration questions might require substitution and integration by parts respectively. Give those different labels. Open the cited lecture page and check that a student could use it to perform the step. Use `[]` for a missing reference.
4. **Generate the guide.** In `revisor.py`, add `"MATH101"` to the `choices` list for the `course` argument. From the repository folder, run the command below with your library path. Open the generated guide in a local Markdown viewer and try one question link and one slide link.

   ```sh
   python revisor.py MATH101 --library "/path/to/my-library" --output MATH101-guide.md
   ```

To extend the guide, append entries from another paper to the same JSON array, reuse the method labels where appropriate, and rerun the command. Multiple questions from one paper count once toward that method’s paper total.

### How the ranking works

The indexes contain course-specific method labels and lecture mappings assembled during the original Codex-assisted revision work. The Python tool groups those annotations and counts distinct paper files per method. Two subparts of the same paper can increase the practice count while adding only one to the paper count. Within each group, curated priority entries appear first, followed by the most recent papers. Historical frequency describes this collection. Lecture references vary from a whole deck to an exact PDF page.

### Credits

Created by Srihari Pradeep. The original course-folder organization was inspired by [Jungheo Bryan’s year-2-s1 repository](https://github.com/jhbryan0817-del/year-2-s1). The public edition contains the study indexes and guide generator. Course PDFs stay in the reader’s local library.
