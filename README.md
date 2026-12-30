# quant-skills

Three agent skills for study design, fill audits and holdout reporting.

## Try it

Start with [freeze-study](freeze-study/SKILL.md) before opening data. Use [audit-fills](audit-fills/SKILL.md) on simulated trades, then [report-holdout](report-holdout/SKILL.md) on an approved report.

Copy the selected folder into your agent’s skills directory or paste its instructions into a research session. Try: “Freeze a study comparing two entry delays. I have not chosen a cost model.” The agent should request assumptions, not run a backtest. The test checks file structure, not model behavior.

## Verify

From the repository root with Python 3.11+, run `python test.py`. Examples are synthetic. Research preview, not trading advice.

[Terminal Gravity](https://github.com/tgv-trading)
