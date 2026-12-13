"""Exercise the actual retention step against an in-memory GitHub API."""
from pathlib import Path
import subprocess

import yaml

WORKFLOW = Path(__file__).resolve().parents[1] / ".github/workflows/release-retention.yml"


def test_release_retention():
    workflow = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
    triggers = workflow.get("on", workflow.get(True))
    assert triggers["workflow_run"]["workflows"] == ["Verified Release"]
    assert triggers["release"]["types"] == ["published"]
    assert workflow["permissions"] == {"contents": "write"}
    step, = workflow["jobs"]["prune"]["steps"]
    script = step["with"]["script"]
    harness = """
    import assert from 'node:assert/strict';
    const context = {repo: {owner: 'fixture', repo: 'skills'}};
    const core = {info() {}};
    const rows = [];
    const deleted = [];
    const repos = {
      listReleases() {},
      async deleteRelease(args) {
        assert.deepEqual(args, {...context.repo, release_id: args.release_id});
        deleted.push(args.release_id);
      }
    };
    const github = {
      rest: {repos},
      async paginate(method, params) {
        assert.equal(method, repos.listReleases);
        assert.deepEqual(params, {...context.repo, per_page: 100});
        return rows;
      }
    };
    async function prune() {
    """ + script + """
    }
    const release = id => ({id, draft: false, published_at: new Date(id * 1000).toISOString()});
    await prune();
    rows.push(...[3, 1, 2, 5, 4].map(release), {...release(9), draft: true});
    await prune();
    assert.deepEqual(deleted, []);
    rows.push({...release(6), prerelease: true}, release(6), {...release(42), published_at: release(1).published_at});
    await prune();
    assert.deepEqual(deleted, [42, 1]);
    deleted.length = 0;
    rows.push({...release(99), published_at: 'unknown'});
    await assert.rejects(prune);
    assert.deepEqual(deleted, []);
    rows.length = 0;
    rows.push(...Array.from({length: 106}, (_, i) => release(i + 1)));
    await prune();
    assert.deepEqual(deleted, Array.from({length: 101}, (_, i) => 101 - i));
    """
    subprocess.run(["node", "--input-type=module"], input=harness, text=True, check=True)
