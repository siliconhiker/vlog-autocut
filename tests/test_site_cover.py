"""网站模式的封面：工作流只出素材（主图 + 字段），封面由个人网站的 scripts/covers.py 统一画。"""
import os
import textwrap

import pytest
from PIL import Image

import archive
import cover
import draft_cover


@pytest.fixture
def site(tmp_path):
    """一个假的网站仓库：scripts/covers.py 把收到的 md 抄一份，再写出三张 PNG。"""
    root = tmp_path / "siliconhikerWeb"
    (root / "scripts").mkdir(parents=True)
    (root / "scripts" / "covers.py").write_text(textwrap.dedent('''
        import shutil, sys
        md, out = sys.argv[1], sys.argv[sys.argv.index("--out") + 1]
        assert "--png" in sys.argv
        shutil.copy(md, out + "/seen.md")
        for n in ("cover-site", "cover-xhs", "cover-bili"):
            open(f"{out}/{n}.png", "wb").write(b"png")
        print("封面画法：photo")
    '''), encoding="utf-8")
    return root


def test_site_root_remembers_and_validates(tmp_path, site):
    assert cover.site_root() is None
    with pytest.raises(SystemExit, match="scripts/covers.py"):
        cover.site_root(str(tmp_path))
    assert cover.site_root(str(site)) == str(site)
    assert cover.site_root() == str(site)                 # 记住了
    assert cover.site_root(no_site=True) is None


def test_site_cover_writes_still_and_fields_then_lets_site_draw(tmp_path, site):
    w = tmp_path / "素材" / "_autocut"
    w.mkdir(parents=True)
    out = cover.site_cover(str(w), Image.new("RGB", (1920, 1080), (90, 120, 160)), str(site),
                           "枸杞岛骑行", "因祸得福", "40% 50%", "4:3", "环岛 32 km · 4 h")
    d = tmp_path / "素材" / "封面"
    assert out == str(d / "cover-xhs.png")
    assert Image.open(d / "cover.jpg").size == (1920, 1080)
    md = (d / "seen.md").read_text(encoding="utf-8")
    for line in ("title: 枸杞岛骑行：因祸得福", "kind: vlog", "cover: ./cover.jpg", "cover_focus: 40% 50%",
                 "cover_xhs: 4:3", "cover_metrics: 环岛 32 km · 4 h"):
        assert line in md
    with pytest.raises(SystemExit, match="--replace"):
        cover.site_cover(str(w), Image.new("RGB", (8, 8)), str(site), "x")


def test_main_uses_site_when_configured(tmp_path, site, capsys):
    folder = tmp_path / "素材"
    w = folder / "_autocut"
    w.mkdir(parents=True)
    Image.new("RGB", (1600, 1200), (200, 180, 160)).save(folder / "主图.jpg")
    cover.main(["--work", str(w), "--hero", str(folder / "主图.jpg"), "--title", "枸杞岛骑行",
                "--ratio", "4:3", "--site", str(site), "--tag", "Vlog"])
    text = capsys.readouterr().out
    assert "网站封面只用一张主图" in text
    assert "封面已生成（网站同款）" in text
    assert (folder / "封面" / "cover.jpg").exists()
    assert not list((folder / "封面").glob("*小红书*"))   # 没出拼图


def test_draft_cover_prefers_site_cover_when_newest(tmp_path):
    d = tmp_path / "封面"
    d.mkdir()
    (d / "旧_小红书4x3.png").write_bytes(b"0")
    os.utime(d / "旧_小红书4x3.png", (1, 1))
    (d / "cover-xhs.png").write_bytes(b"0")
    assert os.path.basename(draft_cover.find_cover_image(str(tmp_path))) == "cover-xhs.png"


def test_archive_takes_still_and_cover_fields(tmp_path, monkeypatch):
    monkeypatch.setattr(archive, "CONFIG", str(tmp_path / "cfg" / "archive.json"))
    folder = tmp_path / "素材"
    w = folder / "_autocut"
    w.mkdir(parents=True)
    (folder / "封面").mkdir()
    (folder / "封面" / "cover.jpg").write_bytes(b"jpg")
    (folder / "封面" / "cover-xhs.png").write_bytes(b"png")
    (folder / "封面" / "cover.md").write_text(
        "---\ntitle: 枸杞岛骑行：因祸得福\ncover: ./cover.jpg\ncover_focus: 40% 50%\ncover_xhs: 4:3\n---\n", encoding="utf-8")
    lb = tmp_path / "logbook"
    args = ["--work", str(w), "--logbook", str(lb), "--slug", "gouqi", "--date", "2026-11-18"]
    assert archive.main(args) == 0
    entry = lb / "2026" / "2026-11-18-gouqi"
    assert (entry / "cover.jpg").read_bytes() == b"jpg"
    assert not (entry / "cover.png").exists()
    idx = (entry / "index.md").read_text(encoding="utf-8")
    assert "cover: ./cover.jpg" in idx and "cover_focus: 40% 50%" in idx
    assert "cover_title: 枸杞岛骑行：因祸得福" in idx and "cover_xhs: 4:3" in idx
    # 已有的 index.md：只补没写过的封面字段
    idx = idx.replace("cover_focus: 40% 50%\n", "").replace("cover_xhs: 4:3", "cover_xhs: 3:4")
    (entry / "index.md").write_text(idx, encoding="utf-8")
    assert archive.main(args) == 0
    idx = (entry / "index.md").read_text(encoding="utf-8")
    assert "cover_focus: 40% 50%" in idx and "cover_xhs: 3:4" in idx and "cover_xhs: 4:3" not in idx
