# Benchmarks

The initial eight-case suite evaluates rubric coverage for strict stack work, accessibility, integration boundaries, mutation testing, lazy adapter selection, unknown stacks, regression recovery and blocker honesty.

## Run and score

```sh
uv run python scripts/run_benchmarks.py --list
cp benchmarks/results.template.json /tmp/gauntletqa-results.json
# Add one result per attempted case; set each check to true, false, or null.
uv run python scripts/run_benchmarks.py --results /tmp/gauntletqa-results.json
```

The scorer is deterministic. A case passes only when every check is `true`; missing or `null` checks are incomplete, not successful. The report separates case pass rate and evidence completeness. Keep rubric checks hidden from the evaluated agent. The benchmark implementation is currently under review in [PR #1](https://github.com/aliasfoxkde/GauntletQA/pull/1); after it lands, run the command from the repository root.

## Initial hill-climb baseline

| Run | Case pass | Evidence complete | Finding |
|---|---:|---:|---|
| Baseline v0.1 | 7/8 (87.5%) | 33/33 (100%) | Regression guidance did not explicitly require observing the focused test fail before the fix. |
| Improved v0.2 | 8/8 (100%) | 33/33 (100%) | Added a reproduce-red-fix-green step and an honest exception for bugs that cannot be reproduced. |

These are **single-reviewer audits of written skill guidance**, not execution scores from an AI agent completing the tasks. There are no isolated repository fixtures yet; the scores only measure whether the skill explicitly covers rubric items. Raw inputs and generated reports are part of [PR #1](https://github.com/aliasfoxkde/GauntletQA/pull/1).

## Repeatable protocol and limitations

Record subject commit, prompt, fixture, model/agent and version, available tools, time limit and evaluator. Start each case in a clean identical fixture, retain transcripts and artifacts, and have a reviewer score each criterion from evidence. Preserve failures, omissions and results with the report. Compare runs only when these conditions and the rubric stay fixed.

This first version is an evaluation scaffold. Add executable fixture repositories, blinded prompts and independent evaluators over time. Track disagreement, false positives, completion time and regressions before setting thresholds. Do not gate releases on this unvalidated score.
