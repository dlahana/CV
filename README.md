# CV

Resume source files and job-specific versions for Dean Lahana.

## Layout

```
base/resume.yaml              master resume (everything, untailored)
base/resume.pdf               built PDF of the master
applications/_template/       starter folder for a new application
applications/<company>-<role>/
    job_description.md        the posting + tailoring notes + status
    resume.yaml               tailored copy of the master
    *.pdf                     built PDF (name set by output_name)
build.py                      YAML -> PDF renderer (ReportLab)
```

## Usage

```bash
pip install -r requirements.txt
python build.py base/resume.yaml      # one file
python build.py --all                 # every resume.yaml in the repo
```

Text fields accept inline markup: `<b>`, `<i>`, `<sub>`, `<super>`, `<a href="...">`.
Section types: `experience`, `skills`, `dated_list`, `publications`, `bullets`, `text`.
A top-level `summary:` adds a summary block under the header, and `output_name:` sets the PDF file name.

## Workflow for a new job

1. `cp -r applications/_template applications/acme-research-scientist`
2. Paste the posting into `job_description.md`.
3. `cp base/resume.yaml applications/acme-research-scientist/resume.yaml` and tailor it:
   reorder sections, rewrite bullets to mirror the posting, cut what doesn't fit.
4. Build, check the PDF, commit.

Improvements that apply to every version go back into `base/resume.yaml`.
