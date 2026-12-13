import glob
from markitdown import MarkItDown

md = MarkItDown()
pptx_files = sorted(glob.glob("*.pptx"))

with open("combined_presentations.md", "w", encoding="utf-8") as out_file:
    for file in pptx_files:
        result = md.convert(file)
        out_file.write(f"# {file}\n\n")
        out_file.write(result.text_content)
        out_file.write("\n\n---\n\n")

print(f"Converted {len(pptx_files)} files into combined_presentations.md")
