# GauntletQA capability benchmarks

The starter suite checks the skill across representative tasks: strict stack checks, web accessibility, service integration, mutation testing, lazy adapter selection, unknown stacks, regression proof, and honest reporting of blocked integrations.

## Run and score

```sh
uv run python scripts/run_benchmarks.py --list
cp benchmarks/results.template.json /tmp/gauntletqa-results.json
# Fill run_id and case rows; score each check true, false, or null.
uv run python scripts/run_benchmarks.py --results /tmp/gauntletqa-results.json
```

Each check is an observable rubric item. `true` means evidence supports it, `false` means evidence contradicts it, and `null` or a missing check means it was not assessed. A case passes only when every required check is true. The report separates **case pass rate** from **evidence completeness**, so missing evidence cannot look like a pass.

The scorer is deterministic; reviewers inspect task output and enter rubric outcomes. These starter cases do not claim a model-quality score. Results are comparable only when prompt, repository fixture, agent/model version, tool access, time budget, and evaluator rubric are held constant. Preserve these details with each result.

## Initial protocol

1. Record the commit, agent/model and version, prompt, environment, available tools, time limit, and evaluator.
2. Start from the same clean fixture for each case. Keep expected checks hidden from the evaluated agent.
3. Run each case independently; retain transcripts, command output, patches, and accessibility or mutation artifacts.
4. Have a reviewer score every check from evidence. Use null when evidence is missing or ambiguous and explain the reason in run notes.
5. Save raw result JSON with the report. Include failures and incomplete evidence alongside aggregate scores.
6. Change cases with versioned edits. Retain prior definitions and scores for comparison.

## Refinement plan

The first suite is intentionally small and rubric-based. Add repository fixtures and executable validators incrementally. Each case should test one capability and define observable evidence. Add scorer contract coverage when changing the result schema. Track evaluator disagreement, false positives, completion time, and regression rate before setting thresholds. Do not gate releases on an unvalidated score.

Sources: [`benchmarks/cases.json`](../benchmarks/cases.json), [`scripts/run_benchmarks.py`](../scripts/run_benchmarks.py), [`benchmarks/results.template.json`](../benchmarks/results.template.json).

## Initial hill-climb baseline

The baseline reviewer audit scored **7/8 cases (87.5%)**, with 33/33 rubric checks assessed. It found that bug-fix guidance did not explicitly require observing the regression test fail before applying the fix. The skill now requires reproduction, a failing focused test, the fix, a passing result, and a nearby failure check; it also states how to report a bug that cannot be reproduced.

The same reviewer audit then scored **8/8 cases (100%)**, with 33/33 checks assessed. This measures written-guidance coverage only, not an agent's execution performance. Both inputs and generated reports are retained under [`benchmarks/runs/`](../benchmarks/runs/). The reviewer and fixture limitations are recorded in each input file.
