# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""第 9 步 归档（可选）：发布以后，把这一期留下的文字和小文件拷进一个「行记档案」（logbook）目录

视频、剪映草稿和 _autocut 中间文件都很大，过几个月就删了；真正值得留的是这一期讲了什么：拍摄脚本、旁白稿、
每段素材的画面描述、训练数据、轨迹、封面和发布链接。归档后它们按日期放在一个文件夹里，一期几十 KB，
可以放进 git 仓库、Obsidian 库或 iCloud，以后的自己或个人 Agent（饮食训练计划、选题）直接读。

  <logbook>/<年>/<发布日期>-<slug>/
    index.md            元数据（frontmatter）+ 正文：发布文案.md 的原文（B 站简介、小红书正文）
    拍摄脚本.md  旁白稿.md  footage_brief.md   有就拷
    training.json       训练题材有就拷
    track.gpx           素材目录里的轨迹（route.json 指定的，或唯一的 .gpx）
    cover.jpg           cover.py 网站模式截的主图（index.md 里带 cover_* 字段，网站按它画封面）；
                        没用网站模式时是 <素材目录>/封面/ 里最新的一张图

用法:
  uv run --script archive.py --work W --logbook ~/notes/logbook --slug biaoyi-line --date 2026-12-06 \\
      --bilibili BV1AQCgzhE3D [--xhs <小红书链接>] [--title 标题] [--places 标毅线] [--check]
  --logbook 给一次就记住（~/.config/vlog-autocut/archive.json）。--check 只列出会写什么，不写文件。
  --post <文章 slug>：这一期另有一篇文章做母本（比如个人网站上的路书）。记录里只写 post: <slug>，
  不写平台链接；给了 --bilibili / --xhs 就提示把它们填到那篇文章里，一条链接只留在一个地方。

规矩：index.md 已经存在时只补空着的链接字段（bilibili / xiaohongshu；给了 --post 就只补 post: 并去掉空着的链接占位），
不改用户写过的任何内容；
拷过去的文件是从 JSON 生成的，内容变了就覆盖并列出来。
"""
import argparse
import glob
import json
import os
import re
import shutil
import sys

from common import load_json, read_csv

CONFIG = os.path.expanduser("~/.config/vlog-autocut/archive.json")
TEXT_FILES = ("拍摄脚本.md", "旁白稿.md")
PUBLISH_COPY = "发布文案.md"  # 写进 index.md 正文，不另拷
LINK_FIELDS = ("bilibili", "xiaohongshu")


def find_gpx(work):
    """route.json 里写了 gpx 就用它，否则用素材目录里唯一的 .gpx；找不到或不唯一返回 None。"""
    cfg = load_json(os.path.join(work, "route.json"), default={}, kind=dict)
    if cfg.get("gpx"):
        p = os.path.expanduser(cfg["gpx"])
        return p if os.path.exists(p) else None
    found = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(work)), "*.gpx")))
    return found[0] if len(found) == 1 else None


def find_cover(work):
    covers = [p for ext in ("png", "jpg", "jpeg") for p in
              glob.glob(os.path.join(os.path.dirname(os.path.abspath(work)), "封面", f"*.{ext}"))]
    return max(covers, key=os.path.getmtime) if covers else None


def shot_range(work):
    """素材的拍摄日期范围（inventory.csv 的 shot_time），如 2026-12-05 或 2026-12-05 – 12-06。"""
    p = os.path.join(work, "inventory.csv")
    if not os.path.exists(p):
        return ""
    days = sorted({r.get("shot_time", "")[:10] for r in read_csv(p) if re.match(r"\d{4}-\d\d-\d\d", r.get("shot_time", ""))})
    if not days:
        return ""
    return days[0] if days[0] == days[-1] else f"{days[0]} – {days[-1][5:]}"


def sources(work):
    """要拷的文件：{目标文件名: 源路径}，只列存在的。"""
    state = load_json(os.path.join(work, "sync_state.json"), default={}, kind=dict)
    md_dir = state.get("md_dir") or os.path.dirname(os.path.abspath(work))
    out = {}
    for name in TEXT_FILES:
        p = os.path.join(md_dir, name)
        if os.path.exists(p):
            out[name] = p
    for name in ("footage_brief.md", "training.json"):
        p = os.path.join(work, name)
        if os.path.exists(p):
            out[name] = p
    gpx = find_gpx(work)
    if gpx:
        out["track.gpx"] = gpx
    site_still = os.path.join(os.path.dirname(os.path.abspath(work)), "封面", "cover.jpg")
    if os.path.exists(site_still):            # cover.py 网站模式：归档主图本身，封面由网站按字段画
        out["cover.jpg"] = site_still
    else:
        cover = find_cover(work)
        if cover:
            out["cover" + os.path.splitext(cover)[1].lower()] = cover
    return out


COVER_KEYS = ("cover", "cover_focus", "cover_title", "cover_metrics", "cover_xhs")


def cover_fields(work):
    """cover.py 网站模式写的 封面/cover.md → 要写进 index.md 的封面字段（标题改名叫 cover_title）。"""
    p = os.path.join(os.path.dirname(os.path.abspath(work)), "封面", "cover.md")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as f:
        m = re.match(r"^---\n(.*?)\n---", f.read(), re.S)
    fm = dict(ln.split(": ", 1) for ln in (m.group(1).splitlines() if m else []) if ": " in ln)
    fm["cover_title"] = fm.pop("title", "")
    return [(k, fm[k].strip('"')) for k in COVER_KEYS if fm.get(k, "").strip('"')]


def add_cover_fields(text, fields):
    """已有的 index.md：frontmatter 里还没有的封面字段补在末尾，写过的不动。返回 (新文本, 补了哪些)。"""
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        return text, []
    have = {ln.split(":", 1)[0].strip() for ln in m.group(1).splitlines()}
    add = [(k, v) for k, v in fields if k not in have]
    if not add:
        return text, []
    head = m.group(1) + "\n" + "\n".join(f"{k}: {fm_value(v)}" for k, v in add)
    return f"---\n{head}\n---" + text[m.end():], [k for k, _ in add]


def fm_value(v):
    v = str(v or "").replace("\n", " ").strip()
    return f'"{v}"' if v == "" or v[0] in "\"'#[{&*!|>%@`" or ": " in v or v.endswith(":") else v


def new_index(work, a):
    meta = load_json(os.path.join(work, "shoot_plan.json"), default={}, kind=dict).get("meta", {})
    tr = load_json(os.path.join(work, "training.json"), default={}, kind=dict)
    title = a.title or meta.get("title") or tr.get("title") or a.slug
    fields = [
        ("date", a.date), ("title", title), ("kind", "vlog"),
        *([("post", a.post)] if a.post else [("bilibili", a.bilibili or ""), ("xiaohongshu", a.xhs or "")]),
        ("shot", shot_range(work)), ("theme", meta.get("theme", "")),
        ("places", a.places or ""), ("gear", ""), ("chips", ""),
        ("training", tr.get("title", "")), ("footage", os.path.dirname(os.path.abspath(work))),
    ] + cover_fields(work)
    # 没有值的字段不写；链接字段留空，等以后 fill_links 回填
    head = "\n".join(f"{k}: {fm_value(v)}" for k, v in fields if v or k in LINK_FIELDS)
    intent = f"\n导演意图：{meta['intent']}\n" if meta.get("intent") else ""
    copy = publish_copy(work)
    body = f"\n{copy}\n" if copy else ""
    return f"---\n{head}\n---\n{intent}{body}"


def publish_copy(work):
    """<素材目录>/发布文案.md 的全文（平台上发的就是它的原样或裁剪）；没有返回空串。"""
    state = load_json(os.path.join(work, "sync_state.json"), default={}, kind=dict)
    md_dir = state.get("md_dir") or os.path.dirname(os.path.abspath(work))
    p = os.path.join(md_dir, PUBLISH_COPY)
    if not os.path.exists(p):
        return ""
    with open(p, encoding="utf-8") as f:
        return f.read().strip()


def fill_links(text, a):
    """已有的 index.md：只把空着的链接字段补上。返回 (新文本, 补了哪些)。"""
    filled = []
    if a.post:
        return set_post(text, a.post)
    for key, val in (("bilibili", a.bilibili), ("xiaohongshu", a.xhs)):
        if not val:
            continue
        pat = re.compile(rf'^{key}:[ \t]*(""|\'\')?[ \t]*$', re.M)
        if pat.search(text):
            text = pat.sub(f"{key}: {fm_value(val)}", text, count=1)
            filled.append(key)
    return text, filled


def set_post(text, slug):
    """有文章做母本：frontmatter 里补上 post:，去掉还空着的链接占位。已经填了的链接不动，由 main 提示用户挪走。"""
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    if not m:
        return text, []
    lines = [ln for ln in m.group(1).split("\n")
             if not re.fullmatch(rf'({"|".join(LINK_FIELDS)}):[ \t]*(""|\'\')?[ \t]*', ln)]
    done = []
    if not any(re.match(r"post:", ln) for ln in lines):
        at = next((i + 1 for i, ln in enumerate(lines) if ln.startswith("kind:")), len(lines))
        lines.insert(at, f"post: {fm_value(slug)}")
        done.append("post")
    new = "---\n" + "\n".join(lines) + "\n---" + text[m.end():]
    return new, done or (["post（去掉空着的链接占位）"] if new != text else [])


def links_left(text):
    """index.md 的 frontmatter 里还填着的平台链接字段。"""
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    return [k for k in LINK_FIELDS if m and re.search(rf'^{k}:[ \t]*[^\s"\']', m.group(1), re.M)]


def same(a, b):
    with open(a, "rb") as fa, open(b, "rb") as fb:
        return fa.read() == fb.read()


def main(argv=None):
    ap = argparse.ArgumentParser(description="发布后把这一期的文字和小文件归档到 logbook")
    ap.add_argument("--work", required=True, help="工作目录 W（<素材目录>/_autocut）")
    ap.add_argument("--logbook", help="行记档案根目录（给一次就记住）")
    ap.add_argument("--slug", required=True, help="这一期的英文短名，如 biaoyi-line")
    ap.add_argument("--date", required=True, help="发布日期 YYYY-MM-DD")
    ap.add_argument("--title")
    ap.add_argument("--bilibili", help="BV 号或链接")
    ap.add_argument("--xhs", help="小红书链接")
    ap.add_argument("--post", help="这一期另有文章做母本时填文章的 slug：记录里写 post:，平台链接留给那篇文章")
    ap.add_argument("--places", help="地点 id，逗号分隔（个人网站看板用，可不写）")
    ap.add_argument("--check", action="store_true", help="只列出会写什么")
    a = ap.parse_args(argv)

    if not re.fullmatch(r"\d{4}-\d\d-\d\d", a.date):
        sys.exit(f"--date 要写成 YYYY-MM-DD：{a.date}")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", a.slug):
        sys.exit(f"--slug 只用小写字母、数字和 -：{a.slug}")
    if a.bilibili:
        m = re.search(r"BV[0-9A-Za-z]{10}", a.bilibili)
        a.bilibili = m.group(0) if m else a.bilibili
    work = os.path.abspath(os.path.expanduser(a.work))
    if not os.path.isdir(work):
        sys.exit(f"没有工作目录 {work}")

    cfg = load_json(CONFIG, default={}, kind=dict)
    root = os.path.expanduser(a.logbook or cfg.get("logbook") or "")
    if not root:
        sys.exit("第一次用要给 --logbook（行记档案放哪），之后会记住")
    root = os.path.abspath(root)
    entry = os.path.join(root, a.date[:4], f"{a.date}-{a.slug}")
    index = os.path.join(entry, "index.md")
    actions = []

    if os.path.exists(index):
        with open(index, encoding="utf-8") as f:
            old = f.read()
        new, filled = fill_links(old, a)
        new, covered = add_cover_fields(new, cover_fields(work))
        filled += covered
        if filled:
            actions.append(("index", f"index.md 补上 {'、'.join(filled)}", new))
    else:
        actions.append(("index", "新建 index.md", new_index(work, a)))
    for name, src in sources(work).items():
        dst = os.path.join(entry, name)
        if not os.path.exists(dst):
            actions.append(("copy", f"拷入 {name}  ← {src}", (src, dst)))
        elif not same(src, dst):
            actions.append(("copy", f"更新 {name}  ← {src}", (src, dst)))

    print(f"归档到 {entry}")
    if not actions:
        print("  没有变化")
    for _, msg, _ in actions:
        print(f"  {msg}")
    if a.check:
        return 0

    os.makedirs(entry, exist_ok=True)
    for kind, _, payload in actions:
        if kind == "index":
            with open(index, "w", encoding="utf-8") as f:
                f.write(payload)
        else:
            shutil.copy2(*payload)
    if a.logbook:
        os.makedirs(os.path.dirname(CONFIG), exist_ok=True)
        cfg["logbook"] = root
        with open(CONFIG, "w", encoding="utf-8") as f:
            json.dump(cfg, f, ensure_ascii=False, indent=2)
    if a.post:
        given = [f"{k}: {v}" for k, v in (("bilibili", a.bilibili), ("xiaohongshu", a.xhs)) if v]
        if given:
            print(f"  链接不写进这条记录，填到文章 {a.post} 的 frontmatter 里：{'；'.join(given)}")
        with open(index, encoding="utf-8") as f:
            left = links_left(f.read())
        if left:
            print(f"  index.md 里还填着 {'、'.join(left)}：挪到文章 {a.post} 里，再从这里删掉")
    if not publish_copy(work):
        print(f"  没有 {PUBLISH_COPY}：把平台上发的文字补进 index.md 正文")
    return 0


if __name__ == "__main__":
    sys.exit(main())
