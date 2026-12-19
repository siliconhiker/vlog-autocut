import json
import os

import pytest

import archive


@pytest.fixture
def episode(tmp_path, monkeypatch):
    """一个剪完的素材目录：拍摄脚本、旁白稿、画面描述、训练数据、轨迹、封面都有。"""
    monkeypatch.setattr(archive, "CONFIG", str(tmp_path / "cfg" / "archive.json"))
    folder = tmp_path / "素材"
    w = folder / "_autocut"
    w.mkdir(parents=True)
    (folder / "拍摄脚本.md").write_text("# 标毅线\n", encoding="utf-8")
    (folder / "旁白稿.md").write_text("第一句\n", encoding="utf-8")
    (w / "footage_brief.md").write_text("c001 山脊\n", encoding="utf-8")
    (w / "shoot_plan.json").write_text(json.dumps(
        {"meta": {"title": "标毅线 · 拉练", "theme": "拉练", "intent": "一车人走完毕业线"}}, ensure_ascii=False), encoding="utf-8")
    (w / "training.json").write_text(json.dumps({"title": "越野 18KM"}, ensure_ascii=False), encoding="utf-8")
    (w / "inventory.csv").write_text("clip_id,shot_time\nc001,2026-12-05T08:00:00Z\nc002,2026-12-06T09:00:00Z\n", encoding="utf-8")
    (folder / "track.gpx").write_text("<gpx/>", encoding="utf-8")
    (folder / "封面").mkdir()
    (folder / "封面" / "标毅线.png").write_bytes(b"png")
    return w, tmp_path / "logbook"


def run(w, lb, *extra):
    return archive.main(["--work", str(w), "--logbook", str(lb), "--slug", "biaoyi-line", "--date", "2026-12-06", *extra])


def test_archive_creates_entry_with_metadata_and_files(episode):
    w, lb = episode
    assert run(w, lb, "--bilibili", "https://www.bilibili.com/video/BV1AQCgzhE3D/") == 0
    entry = lb / "2026" / "2026-12-06-biaoyi-line"
    names = {p.name for p in entry.iterdir()}
    assert names == {"cover.png", "footage_brief.md", "index.md", "track.gpx", "training.json", "旁白稿.md", "拍摄脚本.md"}
    idx = (entry / "index.md").read_text(encoding="utf-8")
    assert "title: 标毅线 · 拉练" in idx
    assert "bilibili: BV1AQCgzhE3D" in idx
    assert 'xiaohongshu: ""' in idx
    assert "shot: 2026-12-05 – 12-06" in idx
    assert "training: 越野 18KM" in idx
    assert "导演意图：一车人走完毕业线" in idx
    assert "〔待补〕" not in idx


def test_archive_puts_publish_copy_into_index(episode):
    w, lb = episode
    (w.parent / "发布文案.md").write_text("## B 站简介\n\n老和云起到吴山大观\n", encoding="utf-8")
    assert run(w, lb) == 0
    entry = lb / "2026" / "2026-12-06-biaoyi-line"
    idx = (entry / "index.md").read_text(encoding="utf-8")
    assert "## B 站简介\n\n老和云起到吴山大观" in idx
    assert not (entry / "发布文案.md").exists()


def test_archive_keeps_user_text_and_only_fills_empty_links(episode):
    w, lb = episode
    run(w, lb)
    idx = lb / "2026" / "2026-12-06-biaoyi-line" / "index.md"
    idx.write_text(idx.read_text(encoding="utf-8") + "\n我改过的简介\n", encoding="utf-8")
    run(w, lb, "--xhs", "https://www.xiaohongshu.com/explore/abc", "--bilibili", "BV1AQCgzhE3D")
    text = idx.read_text(encoding="utf-8")
    assert "我改过的简介" in text
    assert "xiaohongshu: https://www.xiaohongshu.com/explore/abc" in text
    assert "bilibili: BV1AQCgzhE3D" in text


def test_archive_check_writes_nothing_and_logbook_is_remembered(episode, capsys):
    w, lb = episode
    run(w, lb, "--check")
    assert not lb.exists()
    assert "新建 index.md" in capsys.readouterr().out
    run(w, lb)
    # 第二次不给 --logbook 也知道放哪；没有变化时什么都不写
    assert archive.main(["--work", str(w), "--slug", "biaoyi-line", "--date", "2026-12-06"]) == 0
    assert "没有变化" in capsys.readouterr().out


def test_archive_updates_regenerated_files(episode):
    w, lb = episode
    run(w, lb)
    (w.parent / "旁白稿.md").write_text("改过的第一句\n", encoding="utf-8")
    run(w, lb)
    assert (lb / "2026" / "2026-12-06-biaoyi-line" / "旁白稿.md").read_text(encoding="utf-8") == "改过的第一句\n"


def test_archive_rejects_bad_date_and_slug(episode):
    w, lb = episode
    with pytest.raises(SystemExit, match="YYYY-MM-DD"):
        archive.main(["--work", str(w), "--logbook", str(lb), "--slug", "x", "--date", "12-06"])
    with pytest.raises(SystemExit, match="slug"):
        archive.main(["--work", str(w), "--logbook", str(lb), "--slug", "标毅线", "--date", "2026-12-06"])


def test_archive_with_post_points_at_the_article_and_keeps_links_out(episode, capsys):
    w, lb = episode
    assert run(w, lb, "--post", "biaoyi-line", "--bilibili", "BV1AQCgzhE3D") == 0
    idx = (lb / "2026" / "2026-12-06-biaoyi-line" / "index.md").read_text(encoding="utf-8")
    assert "kind: vlog\npost: biaoyi-line\n" in idx
    assert "bilibili" not in idx and "xiaohongshu" not in idx
    assert "填到文章 biaoyi-line 的 frontmatter 里：bilibili: BV1AQCgzhE3D" in capsys.readouterr().out


def test_archive_post_on_existing_entry_adds_pointer_and_flags_filled_links(episode, capsys):
    w, lb = episode
    run(w, lb, "--bilibili", "BV1AQCgzhE3D")  # 先发平台：链接在记录里，小红书还空着
    idx = lb / "2026" / "2026-12-06-biaoyi-line" / "index.md"
    idx.write_text(idx.read_text(encoding="utf-8") + "\n我改过的简介\n", encoding="utf-8")
    capsys.readouterr()
    run(w, lb, "--post", "biaoyi-line")  # 后补文章
    text = idx.read_text(encoding="utf-8")
    assert "kind: vlog\npost: biaoyi-line\n" in text
    assert "xiaohongshu" not in text  # 空占位去掉
    assert "bilibili: BV1AQCgzhE3D" in text and "我改过的简介" in text  # 填过的不动，只提示
    assert "还填着 bilibili" in capsys.readouterr().out
    run(w, lb, "--post", "biaoyi-line")
    assert text == idx.read_text(encoding="utf-8")
