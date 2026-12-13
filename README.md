# document-md-converter

# PPTX to Markdown Combiner

A lightweight Python script that converts all PowerPoint (`.pptx`) presentations in the current directory into a single consolidated Markdown file (`combined_presentations.md`) using `markitdown`.

## How It Works

1. Finds all `.pptx` files in the current working directory and sorts them alphabetically.
2. Initializes `MarkItDown()` and converts each presentation into Markdown text.
3. Appends each converted presentation under a `# <filename.pptx>` heading separated by `---`.
4. Writes the combined output to `combined_presentations.md` using UTF-8 encoding.

## Prerequisites

* Python 3.10+
* `markitdown`

Install the required package:

```bash
pip install markitdown
