from pathlib import Path

for name in ["freeze-study", "audit-fills", "report-holdout"]:
    text = Path(name, "SKILL.md").read_text()
    assert text.startswith("---\nname: " + name + "\ndescription: Use when ")
    assert "## Stop" in text and "## Output" in text
