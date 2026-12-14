"""Chọn commit đã chứa nền main từ các ref sẵn có, chỉ đọc Git cục bộ."""
from pathlib import Path
import re
import subprocess


KHO = {"m12": "ops-core", "m7": "golden-hour", "m8": "ivr"}
HEX = re.compile("[0-9a-f]{40}")
MR = re.compile(r"refs/(?:remotes/origin/)?merge-requests/[1-9][0-9]*/head")


def _git(repo, *args):
    try:
        out = subprocess.run(
            ["git", "--no-optional-locks", "--no-lazy-fetch", "--no-replace-objects",
             "-C", str(repo), *args],
            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            encoding="utf-8", errors="replace", timeout=15,
        )
    except (OSError, subprocess.TimeoutExpired):
        raise ValueError("Không kiểm được nguồn Git cục bộ.") from None
    if out.returncode:
        raise ValueError(f"Git không xác nhận được nguồn ở bước {args[0]}.")
    return out.stdout.rstrip("\n")


def chon_nguon(repo: Path, module: str, base: str, sha: str) -> dict:
    """Bên gọi đối chiếu lại main và MR với GitLab trước khi dùng bản đã ghim."""
    if not isinstance(module, str) or module not in KHO:
        raise ValueError("Chỉ nhận m12, m7, m8.")
    if base == sha or not all(isinstance(s, str) and HEX.fullmatch(s) for s in (base, sha)):
        raise ValueError("Cần hai SHA đầy đủ, khác nhau.")

    origin = f"git@192.168.1.66:ssavigroup/ginsengfood-{KHO[module]}.git"
    if _git(repo, "remote", "get-url", "--all", "origin") != origin:
        raise ValueError("origin phải trỏ duy nhất tới đúng kho của module trên .66.")
    if _git(repo, "symbolic-ref", "--quiet", "HEAD") != "refs/heads/main":
        raise ValueError("Checkout phải ở main.")
    if _git(repo, "rev-parse", "--verify", "refs/remotes/origin/main^{commit}") != base:
        raise ValueError("Nền đã chọn khác origin/main.")
    if _git(repo, "rev-parse", "--verify", sha + "^{commit}") != sha:
        raise ValueError("SHA nguồn phải là commit.")
    _git(repo, "merge-base", "--is-ancestor", base, sha)

    refs = _git(repo, "for-each-ref", "--contains=" + sha, "--format=%(refname) %(objectname)",
                "refs/heads/main", "refs/merge-requests", "refs/remotes/origin/merge-requests")
    for line in refs.splitlines():
        ref, _, tip = line.partition(" ")
        if ref == "refs/heads/main" or (MR.fullmatch(ref) and tip == sha):
            break
    else:
        raise ValueError("Bản thử phải nằm trên main nội bộ hoặc đúng đầu MR.")

    tree = _git(repo, "rev-parse", "--verify", sha + "^{tree}")
    if not HEX.fullmatch(tree):
        raise ValueError("Không xác nhận được cây mã nguồn.")
    return dict(module=module, base=base, sha=sha, tree=tree)
