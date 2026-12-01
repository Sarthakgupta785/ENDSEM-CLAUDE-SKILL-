# SRM Exam Strategist (a Claude skill)

Give it your question papers and notes. It studies the paper pattern, finds the common topics in each unit, and makes a **unit-wise PDF answer book** with answer structures, full answers and diagrams.

Works for any SRMIST subject, CLA or End Semester. Written answers only, no MCQs.

## Download

**[Download srm-exam-strategist.zip](https://github.com/Sarthakgupta785/ENDSEM-CLAUDE-SKILL-/raw/main/srm-exam-strategist.zip)** (direct download, don't unzip it)

Use this zip, not the green **Code > Download ZIP** button: that one downloads the whole repo and won't install as a skill.

The [srm-exam-strategist](srm-exam-strategist) folder holds the same files, for reading.

## What the PDF contains

- Paper pattern and time plan
- Common topics, with how many papers asked each one
- Answer structure with estimated marks
- Full answers, keywords and common mistakes
- Shorter backup answers for topics asked once
- Diagrams you can copy by hand
- Clickable contents and links

## Install (one time)

Works on the Free plan too (usage limits apply). Use a laptop.

1. **[Download the zip](https://github.com/Sarthakgupta785/ENDSEM-CLAUDE-SKILL-/raw/main/srm-exam-strategist.zip)**. Don't unzip it.
2. Log in to [claude.ai](https://claude.ai). In **Settings > Capabilities**, turn on **Code execution and file creation** (it may be called **Create and edit files**).
3. Open **[Customize > Skills](https://claude.ai/customize/skills)**. Click **+**, then **Create skill**, then **Upload a skill**, and choose the zip.
4. Make sure the skill is switched on.

On a Team or Enterprise account, an owner may need to enable skills first. Steps follow Anthropic's [help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## Collect these first

One subject at a time:

- **Previous papers:** at least 2; 4 or 5 is better. The course code must match yours.
- **Syllabus**, so the units and topics are correct
- **Notes or PPTs** for every unit
- Clear scans or photos. Blurry pages can't be read.

## How to use

1. Start a **new chat** for each subject.
2. Upload the files.
3. Paste this and fill in the brackets:

```text
Use srm-exam-strategist. My subject is [NAME], course code [CODE], regulation [2021].
Exam: [End Sem / CLA-1 / CLA-2, units __].
Study the paper pattern, find the common topics unit-wise, and make the answer book PDF
with answer structures, full answers and diagrams.
Use only papers with my course code. Ask me if anything is confusing.
```

4. Answer its question, if it asks one.
5. It shows the pattern and common topics, then makes the PDF. Long subjects can take time. If it stops midway, type `continue`.
6. Download the PDF.

## Commands

| Command | What it does |
|---|---|
| `answer book` | Make or remake the PDF |
| `explain <topic> <marks>` | Full answer, e.g. `explain deadlock 8` |
| `unit 3 questions` | Important questions of a unit |
| `notes unit 2` | 1-page revision notes |
| `compare <A> vs <B>` | Difference table |
| `grade` | Send your written answer; get marks and what's missing |
| `mock` | Timed written test |
| `viva` | Oral questions, one by one |
| `new paper` | Add a paper and update the topics |
| `switch <subject>` | Change subject |
| `plan` | Timetable (give exam date and hours) |
| `crash` | Last-minute plan |
| `progress` | What's done and what's left |

## Important

- It studies past papers. **It can't guarantee any question.**
- Check the course code on every paper. Similar names can be different courses.
- AI can make mistakes. Check answers against your notes, mainly numericals and anything marked "Notes incomplete" or "Assumption".
- Mark splits are estimates unless you upload a marking scheme.
- Don't upload anything private, and don't forward papers or notes that say sharing is not allowed.
- No PDF? Type `give me the HTML file`, open it in Chrome, then Print > Save as PDF.

Unofficial student tool. Not affiliated with SRMIST or Anthropic.
