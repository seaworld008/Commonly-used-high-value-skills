#!/usr/bin/env python3
"""Offline tests for ci_profile.py and test_times.py. Run: python3 test_scripts.py"""
import contextlib
import importlib.util
import io
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def t(sec):
    return f"2026-01-01T00:{sec // 60:02d}:{sec % 60:02d}Z"


def job(name, start, end, conclusion="success", steps=None):
    return {"name": name, "created_at": t(start), "started_at": t(start), "completed_at": t(end),
            "conclusion": conclusion,
            "steps": steps if steps is not None else
            [{"name": "Run tests", "started_at": t(start), "completed_at": t(end),
              "conclusion": conclusion}]}


def run(rid, jobs, event="pull_request", conclusion="success", attempt=1, branch="feature"):
    return {"id": rid, "name": "CI", "path": ".github/workflows/ci.yml", "workflow_id": 1,
            "event": event, "conclusion": conclusion, "status": "completed",
            "run_attempt": attempt, "head_branch": branch, "head_sha": f"{rid:040d}",
            "created_at": t(0), "run_started_at": t(0), "_fake_jobs": jobs}


class FakeGitHub:
    def __init__(self, runs, page_size=100):
        self.runs, self.page_size = runs, page_size

    def __call__(self, path):
        if re.match(r"repos/[^/]+/[^/?]+$", path):
            return {"default_branch": "main"}
        if "/commits?" in path:
            return []
        m = re.search(r"/runs/(\d+)/jobs\?per_page=\d+&page=(\d+)", path)
        if m:
            jobs = next(r["_fake_jobs"] for r in self.runs if r["id"] == int(m[1]))
            page = int(m[2])
            return {"total_count": len(jobs),
                    "jobs": jobs[(page - 1) * self.page_size: page * self.page_size]}
        if "/runs?" in path:
            page = int(re.search(r"[?&]page=(\d+)", path)[1])
            return {"workflow_runs": self.runs if page == 1 else []}
        raise AssertionError(path)


def profile(runs, page_size=100):
    mod = load("ci_profile")
    mod.gh = FakeGitHub(runs, page_size)
    out = io.StringIO()
    argv = sys.argv
    sys.argv = ["ci_profile.py", "--repo", "o/r", "--limit", "50"]
    try:
        with contextlib.redirect_stdout(out):
            mod.main()
    finally:
        sys.argv = argv
    return out.getvalue()


class ProfileTests(unittest.TestCase):
    def test_jobs_beyond_first_page_are_counted(self):
        jobs = [job(f"j{i}", 0, 1) for i in range(100)] + [job("slow", 0, 900)]
        out = profile([run(1, jobs)], page_size=100)
        self.assertIn("created to done: median 15m00s", out)
        self.assertIn("`slow` 1/1", out)

    def test_skipped_job_is_not_the_long_pole(self):
        jobs = [job("test", 0, 30), job("notify", 40, 40, conclusion="skipped")]
        out = profile([run(1, jobs)])
        self.assertIn("`test` 1/1", out)
        self.assertNotIn("`notify`", out.split("last-finishing job")[1].splitlines()[0])

    def test_failures_and_reruns_stay_out_of_timing(self):
        runs = [run(1, [job("test", 0, 600)]),
                run(2, [job("test", 0, 5, "failure")], conclusion="failure"),
                run(3, [job("test", 0, 30)], attempt=2)]
        out = profile(runs)
        self.assertIn("(n=1, too few", out)
        self.assertIn("median 10m00s", out)
        self.assertIn("1 re-run, excluded from timing", out)

    def test_shards_fold_into_one_group(self):
        jobs = [job("Linux (1/3)", 0, 100), job("Linux (2/3)", 0, 300), job("Linux (3/3)", 0, 200)]
        out = profile([run(1, jobs)])
        row = next(l for l in out.splitlines() if l.startswith("| Linux (N/3)"))
        cells = [c.strip() for c in row.strip("|").split("|")]
        self.assertEqual(cells[2], "3")          # shards
        self.assertEqual(cells[7], "5m00s")      # slowest shard
        self.assertEqual(cells[9], "10m00s")     # sum of shards

    def test_matrix_names_are_not_folded(self):
        jobs = [job("test (ubuntu, 1)", 0, 60), job("test (ubuntu, 2)", 0, 60)]
        out = profile([run(1, jobs)])
        self.assertIn("| test (ubuntu, 1) |", out)

    def test_cancelled_run_without_jobs_is_a_signal(self):
        runs = [run(1, [job("test", 0, 60)]),
                run(2, [], event="push", conclusion="cancelled", branch="main")]
        out = profile(runs)
        self.assertIn("cancelled with no recorded jobs", out)

    def test_nearest_rank_p90(self):
        mod = load("ci_profile")
        self.assertEqual(mod.p90([1, 2, 3, 4, 5, 6]), 6)
        self.assertEqual(mod.p90([5]), 5)
        self.assertIsNone(mod.p90([]))


LOG = """test\tRun npm test\t2026-01-01T00:00:00.0000000Z > root@1.0.0 test
test\tRun npm test\t2026-01-01T00:00:00.1000000Z > npm test --workspaces --if-present
test\tRun npm test\t2026-01-01T00:00:01.0000000Z > @a/api@1.0.0 test
test\tRun npm test\t2026-01-01T00:00:01.1000000Z > node --test
test\tRun npm test\t2026-01-01T00:00:02.0000000Z ✔ api does a thing ({ms}ms)
test\tRun npm test\t2026-01-01T00:00:03.0000000Z > test
test\tRun npm test\t2026-01-01T00:00:03.1000000Z > tsx run.ts
test\tRun npm test\t2026-01-01T00:00:04.0000000Z ✔ web renders (500ms)
go\tRun go test\t2026-01-01T00:00:05.0000000Z --- PASS: TestSettle (2.50s)
py\tRun pytest\t2026-01-01T00:00:06.0000000Z 1.25s call     tests/test_x.py::test_wait
"""


class TestTimesTests(unittest.TestCase):
    def test_groups_by_workspace_and_parses_each_runner(self):
        mod = load("test_times")
        with tempfile.TemporaryDirectory() as d:
            paths = []
            for i, ms in enumerate((1000, 1000, 1000)):
                p = os.path.join(d, f"{i}.log")
                Path(p).write_text(LOG.replace("{ms}", str(ms)), encoding="utf-8")
                paths.append(p)
            rows = mod.parse(paths[0])
            groups = {(job, group) for job, group, _, _ in rows}
            self.assertIn(("test", "test #1 @a/api"), groups)
            self.assertTrue(any(g.startswith("test #2") for _, g in groups))
            self.assertIn(("go", "Run go test"), groups)
            self.assertIn(("py", "Run pytest"), groups)
            names = {name for _, _, name, _ in rows}
            self.assertEqual(names, {"api does a thing", "web renders", "TestSettle",
                                     "tests/test_x.py::test_wait"})
            out = io.StringIO()
            argv = sys.argv
            sys.argv = ["test_times.py", *paths, "--top", "3"]
            try:
                with contextlib.redirect_stdout(out):
                    mod.main()
            finally:
                sys.argv = argv
            self.assertIn("steady", out.getvalue())

    def test_main_handles_zero_total_durations_without_zero_division(self):
        mod = load("test_times")
        zero_log = "go\tRun go test\t2026-01-01T00:00:00Z --- PASS: TestFast (0.00s)\n"
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "zero.log"
            p.write_text(zero_log, encoding="utf-8")
            out = io.StringIO()
            argv = sys.argv
            sys.argv = ["test_times.py", str(p), "--top", "5"]
            try:
                with contextlib.redirect_stdout(out):
                    mod.main()
            finally:
                sys.argv = argv
        self.assertIn("Sum of medians 0s; slowest 5 are 0s (0%)", out.getvalue())

    def test_aggregates_pytest_phases_per_log_before_median(self):
        mod = load("test_times")
        multi_phase = (
            "py\tRun pytest\t2026-01-01T00:00:00Z 20.00s setup    tests/test_x.py::test_slow_init\n"
            "py\tRun pytest\t2026-01-01T00:00:21Z 1.00s call     tests/test_x.py::test_slow_init\n"
            "py\tRun pytest\t2026-01-01T00:00:22Z 1.00s teardown tests/test_x.py::test_slow_init\n"
        )
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "phases.log"
            p.write_text(multi_phase, encoding="utf-8")
            out = io.StringIO()
            argv = sys.argv
            sys.argv = ["test_times.py", str(p), "--top", "5"]
            try:
                with contextlib.redirect_stdout(out):
                    mod.main()
            finally:
                sys.argv = argv
        text = out.getvalue()
        self.assertIn("Sum of medians 22s; slowest 5 are 22s (100%)", text)
        self.assertNotIn(" steady ", text)

    def test_workspace_state_resets_between_steps_with_same_job_and_dash_step(self):
        mod = load("test_times")
        same_job_log = (
            "j1\t-\t2026-01-01T00:00:00Z ##[group]Run npm test\n"
            "j1\t-\t2026-01-01T00:00:01Z > root@1.0.0 test\n"
            "j1\t-\t2026-01-01T00:00:01Z > npm test --workspaces\n"
            "j1\t-\t2026-01-01T00:00:02Z > @a/api@1.0.0 test\n"
            "j1\t-\t2026-01-01T00:00:02Z > node --test\n"
            "j1\t-\t2026-01-01T00:00:03Z ✔ api spec (100ms)\n"
            "j1\t-\t2026-01-01T00:00:04Z ##[group]Run pytest\n"
            "j1\t-\t2026-01-01T00:00:05Z 1.50s call tests/test_a.py::test_ok\n"
        )
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "samejob.log"
            p.write_text(same_job_log, encoding="utf-8")
            rows = mod.parse(str(p))
        self.assertEqual(
            [(r[0], r[1], r[2]) for r in rows],
            [("j1", "test #1 @a/api", "api spec"), ("j1", "-", "tests/test_a.py::test_ok")],
        )

    def test_preserves_pytest_parameterized_nodeids_containing_spaces(self):
        mod = load("test_times")
        log = (
            "py\tRun pytest\t2026-01-01T00:00:00Z 2.00s call     tests/test_x.py::test_value[hello world]  \n"
            "py\tRun pytest\t2026-01-01T00:00:03Z 5.00s call     tests/test_x.py::test_value[hello there]\n"
        )
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "spaced.log"
            p.write_text(log, encoding="utf-8")
            rows = mod.parse(str(p))
            self.assertEqual(
                [(r[2], r[3]) for r in rows],
                [("tests/test_x.py::test_value[hello world]", 2.0),
                 ("tests/test_x.py::test_value[hello there]", 5.0)],
            )
            out = io.StringIO()
            saved = sys.argv
            sys.argv = ["test_times.py", str(p), "--top", "5"]
            try:
                with contextlib.redirect_stdout(out):
                    mod.main()
            finally:
                sys.argv = saved
        text = out.getvalue()
        self.assertIn("2 distinct tests", text)
        self.assertIn("Sum of medians 7s", text)


class DiagnoseTests(unittest.TestCase):
    def test_pauses_and_signals(self):
        mod = load("ci_diagnose")
        log = (
            "build\tStep\t2026-01-01T00:00:00.0000000Z \x1b[1mInstalling collected packages: a, b\x1b[0m\n"
            "build\tStep\t2026-01-01T00:00:50.0000000Z Successfully installed a b\n"
            "build\tStep\t2026-01-01T00:00:51.0000000Z Cache hit occurred on the primary key lint-abc, not saving cache\n"
            "build\tStep\t2026-01-01T00:00:52.0000000Z Cache hit occurred on the primary key setup-python-Linux-pip-x, not saving cache\n"
            "build\tStep\t2026-01-01T00:00:53.0000000Z libpq-dev is already the newest version (16.1).\n"
            "build\tStep\t2026-01-01T00:00:54.0000000Z created: 2/2 workers\n"
        )
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "1.log"
            p.write_text(log, encoding="utf-8")
            rows = mod.read_log(p)
            self.assertEqual(rows[0][3], "Installing collected packages: a, b")
            gaps = mod.pauses(rows)
            self.assertEqual(len(gaps), 1)
            self.assertEqual(gaps[0][0], 50)
            hits = {k for k, rx, _ in mod.SIGNALS for r in rows if rx.search(r[3])}
            self.assertTrue({"frozen-cache", "already-installed", "workers"} <= hits)
            frozen = [rx for k, rx, _ in mod.SIGNALS if k == "frozen-cache"][0]
            keys = [frozen.search(r[3])[1] for r in rows if frozen.search(r[3])]
            self.assertEqual([k for k in keys if not mod.DEPENDENCY_CACHE.match(k)], ["lint-abc"])


class WorkflowScanTests(unittest.TestCase):
    def test_hygiene_findings(self):
        mod = load("workflow_scan")
        wf = """name: CI
on:
  push:
  pull_request:
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python: ["3.11", "3.12"]
    steps:
      - uses: actions/checkout@v5
        with:
          fetch-depth: 0
      - uses: actions/setup-python@v6
        with:
          python-version: ${{ matrix.python }}
      - run: pip install -e .[test]
      - run: pytest --cov
      - run: python -m doctest docs/a.md
      - run: python -m doctest docs/a.md
      - uses: actions/cache@v4
        with:
          path: ~/.thing
          key: thing-cache
      - uses: codecov/codecov-action@v5
        if: matrix.python == '3.11'
  lint:
    runs-on: macos-latest
    timeout-minutes: 5
    steps:
      - run: go install example.com/tool@latest
"""
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / ".github" / "workflows"
            p.mkdir(parents=True)
            (p / "ci.yml").write_text(wf, encoding="utf-8")
            keys = {k for _, _, k, _ in mod.scan(d)}
        for k in ["no-cancel", "double-run", "full-history", "repeated-step", "pip-no-cache",
                  "coverage-every-leg", "static-cache-key", "lint-on-costly-os", "compiled-tool",
                  "no-timeout"]:
            self.assertIn(k, keys)
        # setup-python is not flagged here because an actions/cache step exists in the job.
        self.assertNotIn("setup-no-cache", keys)

    def test_push_concurrency_drop_and_clean_run_id(self):
        mod = load("workflow_scan")
        bad_wf = """name: CI
on:
  push:
    branches: [main]
  pull_request:
concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
jobs:
  validate:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: echo ok
"""
        good_wf = """name: CI
on:
  push:
    branches: [main]
  pull_request:
concurrency:
  group: ci-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
jobs:
  validate:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: echo ok
"""
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / ".github" / "workflows"
            p.mkdir(parents=True)
            (p / "ci.yml").write_text(bad_wf, encoding="utf-8")
            bad_keys = {k for _, _, k, _ in mod.scan(d)}
            self.assertIn("push-concurrency-drop", bad_keys)
            (p / "ci.yml").write_text(good_wf, encoding="utf-8")
            good_keys = {k for _, _, k, _ in mod.scan(d)}
            self.assertNotIn("push-concurrency-drop", good_keys)

    def test_setup_cache_ignores_runtime_only_jobs_and_detects_quoted_pip(self):
        mod = load("workflow_scan")
        wf = """name: Check
on: [pull_request]
concurrency:
  group: chk-${{ github.ref }}
  cancel-in-progress: true
jobs:
  stdlib_only:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/setup-python@v6
        with:
          python-version: '3.12'
      - uses: actions/setup-node@v5
        with:
          node-version: '22'
      - run: python scripts/check.py && node --test a.test.cjs
  cached_pip:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/setup-python@v6
        with:
          python-version: '3.12'
          cache: 'pip'
      - run: pip install -r requirements-dev.txt
"""
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / ".github" / "workflows"
            p.mkdir(parents=True)
            (p / "chk.yml").write_text(wf, encoding="utf-8")
            keys = {k for _, _, k, _ in mod.scan(d)}
        self.assertNotIn("setup-no-cache", keys)
        self.assertNotIn("pip-no-cache", keys)


class SubcommandDiagnoseTests(unittest.TestCase):
    def test_subcommand_timings_parses_wrapper_steps_and_ignores_banners(self):
        mod = load("ci_diagnose")
        log = (
            "validate\t-\t2026-01-01T00:00:00Z ##[group]Run python scripts/validate_repository.py\n"
            "validate\t-\t2026-01-01T00:00:01Z Running: python scripts/refresh_repo_views.py\n"
            "validate\t-\t2026-01-01T00:00:25Z Running: python scripts/lint_skill_quality.py\n"
            "validate\t-\t2026-01-01T00:00:25Z === Skill Quality Report ===\n"
            "validate\t-\t2026-01-01T00:00:26Z Running: python -m pytest -q tests\n"
            "validate\t-\t2026-01-01T00:04:46Z ##[group]Run npm test\n"
        )
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "1.log"
            p.write_text(log, encoding="utf-8")
            parsed = mod.read_log(p)
        timings = mod.subcommand_timings(parsed)
        by_cmd = {cmd: dur for dur, _, _, _, cmd in timings}
        self.assertAlmostEqual(by_cmd["python scripts/refresh_repo_views.py"], 24.0)
        self.assertAlmostEqual(by_cmd["python scripts/lint_skill_quality.py"], 1.0)
        self.assertAlmostEqual(by_cmd["python -m pytest -q tests"], 260.0)

    def test_main_runs_workflow_scan_when_no_clean_runs_exist(self):
        mod = load("ci_diagnose")
        failed_run = run(10, [job("test", 0, 5, "failure")], conclusion="failure")
        mod.ci_profile.gh = FakeGitHub([failed_run])
        mod.ci_profile._CACHE.clear()
        with tempfile.TemporaryDirectory() as d:
            wf_dir = Path(d) / ".github" / "workflows"
            wf_dir.mkdir(parents=True)
            (wf_dir / "ci.yml").write_text(
                "name: CI\non: [pull_request]\njobs:\n  a:\n    runs-on: ubuntu-latest\n    timeout-minutes: 5\n    steps:\n      - run: echo hi\n",
                encoding="utf-8",
            )
            out = io.StringIO()
            saved = sys.argv
            sys.argv = ["ci_diagnose.py", "--repo", "o/r", "--root", d, "--out", os.path.join(d, "logs")]
            try:
                with contextlib.redirect_stdout(out):
                    mod.main()
            finally:
                sys.argv = saved
        text = out.getvalue()
        self.assertIn("No successful runs to read logs from.", text)
        self.assertIn("# Workflow hygiene scan", text)
        self.assertIn("**no-cancel**", text)
        self.assertIn("# Leads to confirm or dismiss", text)

    def test_gh_log_preserves_distinct_steps_and_disambiguates_duplicate_step_names(self):
        import types
        cd = load("ci_diagnose")
        tt = load("test_times")
        steps = [
            {"name": "Set up job", "number": 1, "conclusion": "success",
             "started_at": "2026-01-01T00:00:00Z", "completed_at": "2026-01-01T00:00:01Z"},
            {"name": "Run tests", "number": 2, "conclusion": "success",
             "started_at": "2026-01-01T00:00:02Z", "completed_at": "2026-01-01T00:00:05Z"},
            {"name": "Run tests", "number": 3, "conclusion": "success",
             "started_at": "2026-01-01T00:00:05Z", "completed_at": "2026-01-01T00:00:08Z"},
        ]
        fake_job = {
            "id": 99,
            "name": "backend",
            "conclusion": "success",
            "started_at": "2026-01-01T00:00:00Z",
            "completed_at": "2026-01-01T00:00:08Z",
            "steps": steps,
        }
        raw_log = (
            "2026-01-01T00:00:00.1000000Z ##[group]Runner Image Provisioner\n"
            "2026-01-01T00:00:02.1000000Z ##[group]Run pytest --backend=sqlite\n"
            "2026-01-01T00:00:04.5000000Z 2.00s call tests/test_db.py::test_query\n"
            "2026-01-01T00:00:05.2000000Z ##[group]Run pytest --backend=postgres\n"
            "2026-01-01T00:00:07.8000000Z 5.00s call tests/test_db.py::test_query\n"
        )
        cd.ci_profile.fetch_jobs = lambda _repo, _rid: ([fake_job], True)
        orig_run = cd.subprocess.run
        cd.subprocess.run = lambda *a, **kw: types.SimpleNamespace(returncode=0, stdout=raw_log)
        try:
            with tempfile.TemporaryDirectory() as d:
                dest = Path(d) / "101.log"
                self.assertTrue(cd.gh_log("o/r", 101, dest))
                rows = tt.parse(str(dest))
                out = io.StringIO()
                saved = sys.argv
                sys.argv = ["test_times.py", str(dest), "--top", "5"]
                try:
                    with contextlib.redirect_stdout(out):
                        tt.main()
                finally:
                    sys.argv = saved
        finally:
            cd.subprocess.run = orig_run
        self.assertEqual(
            [(r[0], r[1], r[2], r[3]) for r in rows],
            [
                ("backend", "Run tests (#1)", "tests/test_db.py::test_query", 2.0),
                ("backend", "Run tests (#2)", "tests/test_db.py::test_query", 5.0),
            ],
        )
        self.assertIn("Sum of medians 7s; slowest 5 are 7s (100%)", out.getvalue())

    def test_gh_log_falls_back_to_group_counters_without_steps_metadata(self):
        import types
        cd = load("ci_diagnose")
        fake_job = {
            "id": 100,
            "name": "worker",
            "conclusion": "success",
            "started_at": "2026-01-01T00:00:00Z",
            "completed_at": "2026-01-01T00:00:05Z",
        }
        raw_log = (
            "2026-01-01T00:00:01.0Z ##[group]Run pytest a\n"
            "2026-01-01T00:00:02.0Z 1.00s call tests/test_x.py::test_same\n"
            "2026-01-01T00:00:03.0Z ##[group]Run pytest b\n"
            "2026-01-01T00:00:04.0Z 3.00s call tests/test_x.py::test_same\n"
        )
        cd.ci_profile.fetch_jobs = lambda _repo, _rid: ([fake_job], True)
        orig_run = cd.subprocess.run
        cd.subprocess.run = lambda *a, **kw: types.SimpleNamespace(returncode=0, stdout=raw_log)
        try:
            with tempfile.TemporaryDirectory() as d:
                dest = Path(d) / "102.log"
                self.assertTrue(cd.gh_log("o/r", 102, dest))
                rows = cd.read_log(dest)
        finally:
            cd.subprocess.run = orig_run
        self.assertEqual(rows[0][1], "step-1: Run pytest a")
        self.assertEqual(rows[2][1], "step-2: Run pytest b")


class SecurityValidationTests(unittest.TestCase):
    def test_validate_repo_rejects_traversal_and_suffixes(self):
        mod = load("ci_profile")
        self.assertEqual(mod.validate_repo("yuwen-cool/actions-speedup"), "yuwen-cool/actions-speedup")
        for bad in ("../other/repo", "owner/repo.git", "owner/..", "owner/repo?x=1", "owner", ""):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    mod.validate_repo(bad)

    def test_safe_log_dest_blocks_symlinks_and_non_numeric_ids(self):
        mod = load("ci_diagnose")
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            dest = mod.safe_log_dest(out, 12345)
            self.assertEqual(dest, out.resolve() / "12345.log")
            with self.assertRaises(ValueError):
                mod.safe_log_dest(out, "../escape")
            outside = out / "outside.log"
            outside.write_text("x", encoding="utf-8")
            linked = out / "999.log"
            linked.symlink_to(outside)
            with self.assertRaises(ValueError):
                mod.safe_log_dest(out, 999)

    def test_workflow_scan_skips_symlinks(self):
        mod = load("workflow_scan")
        with tempfile.TemporaryDirectory() as d:
            wf_dir = Path(d) / ".github" / "workflows"
            wf_dir.mkdir(parents=True)
            outside = Path(d) / "outside.yml"
            outside.write_text(
                "name: X\non: [pull_request]\njobs:\n  a:\n    runs-on: ubuntu-latest\n    steps:\n      - run: echo ok\n",
                encoding="utf-8",
            )
            (wf_dir / "link.yml").symlink_to(outside)
            self.assertEqual(mod.scan(d), [])

    def test_test_times_parses_vitest_variants_and_rejects_symlink(self):
        mod = load("test_times")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "run.log"
            p.write_text(
                "test\tRun\t2026-01-01T00:00:00Z ✓ case a (150 ms)\n"
                "test\tRun\t2026-01-01T00:00:01Z ✓ case b 250ms\n",
                encoding="utf-8",
            )
            rows = mod.parse(str(p))
            self.assertEqual([(r[2], r[3]) for r in rows], [("case a", 0.15), ("case b", 0.25)])
            link = Path(d) / "link.log"
            link.symlink_to(p)
            with self.assertRaises(ValueError):
                mod.parse(str(link))

    def test_parsers_handle_adversarial_long_lines_without_redos(self):
        import time
        tt = load("test_times")
        cp = load("ci_profile")
        adversarial_log = (
            "j\tStep\t2026-01-01T00:00:00Z ✓" + (" " * 4000) + "abc\n"
            "j\tStep\t2026-01-01T00:00:01Z ✔" + (" " * 4000) + " (1ms) abc\n"
            "j\tStep\t2026-01-01T00:00:02Z 0.50s call" + (" " * 4000) + "\n"
            "j\tStep\t2026-01-01T00:00:03Z ✓ ok (10 ms)\n"
        )
        t0 = time.monotonic()
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "redos.log"
            p.write_text(adversarial_log, encoding="utf-8")
            rows = tt.parse(str(p))
        self.assertEqual([(r[2], r[3]) for r in rows], [("ok", 0.01)])
        self.assertLess(time.monotonic() - t0, 0.5)

        t1 = time.monotonic()
        self.assertFalse(cp.is_setup_step("run a/" + ("cache" * 3000) + "!"))
        self.assertTrue(cp.is_setup_step("Run my-org/actions-cache-plus@v2"))
        self.assertLess(time.monotonic() - t1, 0.5)


if __name__ == "__main__":
    unittest.main(verbosity=1)
