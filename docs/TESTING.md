# Verification and limitations — 27 December 2026
Tested on a Windows 10/11-class PC with Python 3.12.1, Node 24 for syntax checking, Git, and 12 logical CPUs. Runtime requires only Python and a modern browser; no package installation. 17 automated tests passed:
- 9 engine tests: reproducibility, scenario coverage, office calendar, night shift, holiday/Ramadan, capacity contention and queue order, simulated mandatory human approval, validation, paired deltas.
- 5 advisory tests: bilingual reporting, six transparent deterministic rules, real comparison summaries, missing inputs, Markdown escaping.
- 3 server integration tests: local storage, save/load, all four study types, advice disabled, review validation and SQLite persistence.

Isolated browser test (in-memory database): opened Overview; ran default fictional scenario through the UI; observed 10 metrics, hierarchy and event sequence; ran a 100-trial paired comparison with seed 42; verified confidence intervals, chart, bilingual reports and RTL navigation; added a fictional role, changed reporting parent and saved the organisation. The final UI comparison screenshot uses the same isolated synthetic setting. No live research data was entered by the tester.

The actual simulated baseline recovery mean was 627.5 min versus 261.8 min for the predefined delegated-authority variant (100 paired trials, seed 42), with paired difference about -365.8 min. These are outputs of this particular synthetic configuration, not national or sector-wide measurements. Reproduce from examples/generate_example.py. No claim that the policy works better in an actual organisation.

Screenshots: overview.jpg, comparison.jpg, arabic.jpg are actual test-browser captures, not mockups. No screenshots of actual work data.

Production: verified localhost health and empty initial study history, default fictional template; no external service integrations. No data from an actual government environment. No live browser offline-network switch was tested; the app uses only localhost resources and Python standard-library dependencies. Physical drag gesture, CSV download click, print/PDF, screen-reader adherence and independent security/empirical validation remain untested; backend dataset/export computations and parent selector tested. Arabic UI and advisory prose translated; canonical engine evidence and parameters may remain English. Public strategy and controls mapping is conceptual, not a compliance claim. NCSC drill webpage retrieval limitation documented in strategy alignment.
