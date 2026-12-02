"""review.html: an offline viewer (viewer.html is the page template)."""
import json
from pathlib import Path

from . import __date__, __version__
from .report import VOTES, short_ref

VIEWER_HTML = Path(__file__).with_name("viewer.html")


def build_data(pr, iterations, files, history, views, repo_label, analysis=None, stats=None):
    """Everything the viewer page shows, as a JSON-able dict."""
    kinds = {c["item"]["path"]: c["changeType"] for c in files}
    tids = {c["item"]["path"]: c.get("changeTrackingId") for c in files}

    def text(data):
        return None if data is None else data.decode("utf-8", "replace")

    data = {
        "pr": {"id": pr["pullRequestId"], "title": pr["title"], "status": pr["status"],
               "author": pr["createdBy"]["displayName"], "created": pr["creationDate"],
               "source": short_ref(pr["sourceRefName"]), "target": short_ref(pr["targetRefName"]),
               "description": pr.get("description") or "", "repo": repo_label,
               "reviewers": [{"n": r["displayName"], "vote": VOTES.get(r.get("vote", 0), str(r.get("vote"))),
                              "req": bool(r.get("isRequired"))} for r in pr.get("reviewers", [])]},
        "iterations": [{"id": it["id"], "date": it.get("createdDate", "")[:16].replace("T", " "),
                        "commit": (it.get("sourceRefCommit") or {}).get("commitId", "")[:8],
                        "desc": (it.get("description") or "").strip()} for it in iterations],
        "files": [{"path": path, "change": kinds.get(path, "edit"), "tid": tids.get(path),
                   "binary": any(d and b"\0" in d for _, d in vs),
                   "versions": [{"i": i, "t": None if (d and b"\0" in d) else text(d)}
                                for i, d in vs]} for path, vs in sorted(history.items())],
        "threads": views,
        "tool": {"version": __version__, "date": __date__},
    }
    if analysis:
        data["analysis"] = analysis
    if stats:
        data["stats"] = stats
    return data


def render_page(data):
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return VIEWER_HTML.read_text(encoding="utf-8").replace("__DATA__", payload)


def write_html(out, pr, iterations, files, history, views, repo_label, analysis=None, stats=None):
    """Self-contained offline review page: pick any two versions, diff, comments in place."""
    data = build_data(pr, iterations, files, history, views, repo_label, analysis, stats)
    (out / "review.html").write_text(render_page(data), encoding="utf-8")
