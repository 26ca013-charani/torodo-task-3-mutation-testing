# Task 3: Mutation Testing of a Refund Engine

> **For your certificate you only need the steps in START-HERE.md.** This file describes the full version. It is optional.

**Field:** Software Testing · **Level:** Applied · **Time:** about 16 hours

## The situation

Sahyatri Coaches (fictional) runs intercity sleeper and seater buses in South India and builds its own booking platform. When a seat is cancelled, a small Python package, the **refund engine**, works out how much money goes back to the passenger. It implements the company's refund policy, version 3.2.

The refund team is proud that its tests reach **100% line coverage**. Yet in November a rounding bug in refunds reached the main branch, and nobody's test noticed. The QA lead's view: coverage only tells you which lines ran, not whether any test would notice if those lines were wrong.

You will measure how strong the tests really are with **mutation testing**, then make them strong. The rule is strict: **you may not change the refund engine itself.** You only add tests, and you report what you find.

## What mutation testing is, in one minute

The tool `tools/mutate.py` makes many copies of the code, each with one small deliberate change (a **mutant**), for example `hours >= 72` turned into `hours > 72`, or `5000` turned into `5001`. It runs the test suite against each mutant.

- If at least one test fails, the mutant is **killed**. Good: your tests would notice that bug.
- If every test still passes, the mutant **survived**. Your tests would not notice that bug.
- **Mutation score** = killed ÷ all mutants.

Some mutants can never be killed because the change does not alter behaviour for any possible input. These are **equivalent mutants**. You must argue each one, not just claim it.

## What is in this kit

| Path | What it is |
| --- | --- |
| `REFUND-POLICY.md` | The policy, rules R1 to R12. **This is your source of truth.** Read it twice. |
| `worked_examples.csv` | 26 examples typed by the policy team. Columns: `example_id, rule, seats` (as `seat:fare_in_rupees:age`, separated by `;`), `booked_at, departure_at, cancelled_at` (IST), `cancelled_by, payment_mode, seats_cancelled`, then `expected_charge, expected_base_refund, expected_gst_refund, expected_fee_refund, expected_goodwill_credit, expected_total_refund` (rupees, summed over the cancelled seats), `expected_refund_to, expected_refund_days, expected_error, note`. |
| `starter/refund_engine/` | The code under test: `engine.py` (the public `quote_refund()` and data classes), `rules.py` (one function per rule), `money.py` (rounding helpers), `errors.py`, `__init__.py`. **Do not change any of these files.** |
| `starter/tests/test_engine.py` | The team's 17 existing tests. They pass and reach 100% line coverage. Keep them. |
| `tools/mutate.py` | The mutation tool (standard library only). `--list`, `--show M017`, `--only M017,M023`, `--out FILE`. Run `python tools/mutate.py -h`. |
| `tools/linecov.py` | Line coverage without installing anything. `--out FILE` saves the report. |
| `tools/fingerprint.py` | Prints a fingerprint of `refund_engine/`. On the unchanged code the combined fingerprint is **`88dd674036000414`**. |

You need Python 3.9 or newer. Nothing else is required. You may use `pytest` if you prefer (`python tools/mutate.py --cmd "python -m pytest -q -x"`), but plain `unittest` works out of the box.

## Rules for this task

1. **Do not change `refund_engine/`.** Your final fingerprint must be `88dd674036000414`.
2. **Do not delete or weaken the existing tests.** Put your tests in new files in `tests/` (for example `tests/test_policy.py`).
3. **Expected values come from the policy, worked out by you.** Never run the engine and paste its output into a test as the expected value. That makes tests that agree with the bugs.
4. If a test written from the policy fails on the engine, **do not fix the engine.** Decide whether the engine or the example is wrong, log it in `DEFECTS.md`, and mark the test with `@unittest.expectedFailure` and a comment naming the defect id (for example `# DEF-01`). The QA lead suspects the engine and the policy disagree somewhere.
5. If a worked example disagrees with the written rules, the rules win. Report the example as a documentation defect and test the rule.

## Steps

1. **Set up.** Create a public GitHub repository (for example `sahyatri-refund-mutation`). Copy the contents of `starter/` to the repository root, plus `tools/`, `REFUND-POLICY.md` and `worked_examples.csv`. From the repository root run:
   - `python -m unittest discover -s tests -t .` (17 tests pass)
   - `python tools/linecov.py --out reports/coverage_before.txt` (100%)
   - `python tools/fingerprint.py`
2. **Measure the starting point.** Run `python tools/mutate.py --out reports/mutation_before.csv`. Write down the score and the number of survivors.
3. **Read the survivors.** For each one, run `python tools/mutate.py --show <id>`. Ask: which rule does this line implement, and what input would make the original and the mutant give different answers?
4. **Design tests from the policy.** In `TEST-DESIGN.md`, make a table: rule id, the conditions worth testing (both sides of every boundary, exact rounding, and every place where two rules meet), the input you will use, the expected value worked out by hand, and the test name. Pay attention to the **order** in which rules apply.
5. **Check the worked examples** before you trust them: does base refund + GST refund + fee refund equal the total? Does each one follow the written rules?
6. **Write the tests.** Use exact values in paise (`assertEqual`, not "greater than"). Turn the worked examples into one data-driven test with `subTest`. For tricky values, show the arithmetic in a comment.
7. **Handle failures** using rule 4 above. Log each defect in `DEFECTS.md` with: id, rule, input, expected (from the policy), actual (from the engine), severity, and the test that shows it.
8. **Iterate.** Re-run `mutate.py` until your score is at least 85%. Use `--only <id>` to see which test kills a mutant.
9. **Explain every survivor** in `SURVIVORS.md`: id, the change, your verdict (`equivalent`, or `not worth killing` with a reason), and your reasoning. For an equivalent mutant, explain why no input can tell it apart from the original.
10. **Finish.** Save `reports/mutation_after.csv` and `reports/coverage_after.txt`, then write `TEST-STRENGTH-NOTE.md` (one page at most) for the refund team: score before and after, why 100% coverage still let bugs through, three survivors from the original suite and the new tests that killed them, the defects you found, and whether you recommend a mutation-score check in CI for this package.

## Deliverables

One public GitHub repository containing:

- `refund_engine/` (unchanged), `tools/`, `REFUND-POLICY.md`, `worked_examples.csv`
- `tests/` with the original `test_engine.py` and your new test files
- `reports/mutation_before.csv`, `reports/mutation_after.csv`, `reports/coverage_before.txt`, `reports/coverage_after.txt`
- `TEST-DESIGN.md`, `DEFECTS.md`, `SURVIVORS.md`, `TEST-STRENGTH-NOTE.md`
- `README.md` with the exact commands you ran and, pasted as text: the output of `python tools/fingerprint.py`, the last lines of `python -m unittest discover -s tests -t .`, and the summary lines of the before and after mutation runs

## How to submit

Make the repository **public** and open it in a private or incognito window to check that it opens without signing in. Paste the repository link into the Task 3 box on your Torodo dashboard. Do not upload files to Torodo. A person reviews every submission within 24 hours.

## Acceptance criteria

Your submission is accepted when all of these are true:

1. The link opens without a login and has every file listed under Deliverables.
2. `python tools/fingerprint.py` prints the combined fingerprint `88dd674036000414`, and `test_engine.py` still contains the original 17 tests.
3. `python -m unittest discover -s tests -t .` passes. Every expected failure has a comment naming a defect in `DEFECTS.md`.
4. Running `python tools/mutate.py` on your repository gives a mutation score of at least 85%.
5. Every surviving mutant is listed in `SURVIVORS.md` with a verdict and a reason, and nothing is called equivalent unless it really is.
6. `DEFECTS.md` reports at least one real disagreement between the engine and the policy, with rule id, input, expected value from the policy and actual value from the engine, and a matching expected-failure test.
7. Your new tests assert exact values that come from the policy. No test reads the source code, the mutation reports, or patches the engine.

## Before you submit, check yourself

- Does `tools/fingerprint.py` still print `88dd674036000414`?
- Did you test exactly at each boundary and just below it (for hours, minutes, age and money)?
- Where two rules meet, did you test the order they apply in?
- Did any expected value in your tests come from running the engine? If so, work it out from the policy instead.
- Did you check every worked example adds up before turning it into a test?
- For each mutant you call equivalent, could a friend find an input that tells it apart? If yes, it is not equivalent.

Data notice: all data is synthetic and created for Torodo. Sahyatri Coaches, its policy, passengers and amounts are fictional.
