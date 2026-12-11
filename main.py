import pathlib as pl

# Two halves, one space between them.
lead = "Tell my tabs I loved them."
trail = "And delete my browser history."
line = " ".join((lead, trail))

target = pl.Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(line + "\n")
