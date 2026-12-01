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

### Build this for your own course

1. **Make a copy.** On this repository, choose **Code → Download ZIP** and unzip it. If you already use Git, cloning the repository works too.
2. **Add your course materials.** Inside the copied folder, make a folder named after your course, such as `MATH101`. Inside it, put your past-paper PDFs in `past-papers` and your lecture PDFs in `lecture-slides`.
3. **Open the copied repository folder in Codex or Claude Code.** Paste the prompt below and replace `MATH101` with your course code.

   > Build a revision tracker for MATH101 using the papers and slides in my MATH101 folder. Use the ELEC2441 HTML tracker as the template. Index every question from every paper, including optional questions and topics that appear only once. Keep the original question and subpart labels. Group questions that use the same solution method, summarize each task, and link to the question page and the slide that teaches the method. Flag unreadable pages and uncertain matches so I can review them. Include the Done checkboxes and progress counters. Save the new tracker as trackers/MATH101.html, add its guide and course index, and update the course list in the generator. Check the tracker against each paper and tell me about any gaps. Give me the file to open when you're done.

4. **Try it.** Open `trackers/MATH101.html` in your browser. Select your course folder under **Open your paper and slide PDFs**. Pick a question you know, follow its paper and slide links, tick **Done**, and reload to check that your progress was saved.

### How the ranking works

The Markdown guides put topics that appear in the most **different papers** first. If three questions on one paper use the same method, that adds three practice entries but only one paper to the topic’s ranking. Within a topic, recommended practice questions come first when available, then newer papers. The interactive trackers sort topics by **number of practice entries** and list the newest questions first. Both views describe the papers in your collection.

### Credits

Created by Srihari Pradeep. The original course-folder organization was inspired by [Jungheo Bryan’s year-2-s1 repository](https://github.com/jhbryan0817-del/year-2-s1). The public edition contains the study indexes and guide generator. Course PDFs stay in the reader’s local library.
