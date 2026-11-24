# /// script
# requires-python = ">=3.11"
# ///
"""计算机基础补课计划的周历与校验，只用标准库。

在仓库根目录运行：
  uv run .agents/skills/weekly-review/scripts/progress.py week [--date YYYY-MM-DD]
  uv run .agents/skills/weekly-review/scripts/progress.py check

week：今天在哪一周、下个停学期、待复盘的周。待复盘 = 今天之前已结束（周日当天算已结束）、
      周志里还没有记录的学习周和停学期，按时间排列。
check：校验执行清单和周志：周号与日期、阶段预算与连续性、实际完成与偏差、
       链接与锚点、周志标题、停学期表。有问题时逐条列出，退出码 1。

W1、停学期表和周期最后一周从 plan/checklist.md 读取；--plan-dir 指定其他目录（测试用）。
「规则」缺 W1 或停学期表时退出码 2。
"""

import argparse
import re
import sys
import unicodedata
from datetime import date, timedelta
from pathlib import Path

WEEK = timedelta(days=7)
WEEKDAYS = "一二三四五六日"
DATE = r"\d{4}-\d{2}-\d{2}"
END = r"\d{4}-\d{2}-\d{2}|\d{2}-\d{2}"  # 区间终点：同一年时只写月-日


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(2)


def strip_fences(text):
    """去掉 ``` 代码块，模板里的占位标题不参与解析。"""
    return re.sub(r"^```.*?^```[^\n]*$", "", text, flags=re.M | re.S)


def section(text, title):
    """二级标题 title 到下一个一、二级标题之间的内容；没有这一节时返回 None。"""
    m = re.search(rf"^## {re.escape(title)}[^\n]*$", text, re.M)
    if not m:
        return None
    rest = text[m.end():]
    n = re.search(r"^#{1,2} ", rest, re.M)
    return rest[: n.start()] if n else rest


def tables(text):
    """返回 text 里的每张表：(表头单元格, [行单元格…])。"""
    result, block = [], []
    for line in text.splitlines() + [""]:
        if line.startswith("|"):
            block.append([c.strip() for c in line.strip().strip("|").split("|")])
        else:
            if len(block) >= 2:
                result.append((block[0], block[2:]))
            block = []
    return result


def end_date(start, s):
    """区间终点：MM-DD 沿用起点的年份，比起点早就算下一年。"""
    if len(s) > 5:
        return date.fromisoformat(s)
    d = date(start.year, int(s[:2]), int(s[3:]))
    return d if d >= start else d.replace(year=start.year + 1)


def fmt_range(a, b):
    return f"{a} – {b:%m-%d}" if a.year == b.year else f"{a} – {b}"


def fmt_dev(n):
    return "0" if n == 0 else f"+{n} 周" if n > 0 else f"-{-n} 周"


class Plan:
    def __init__(self, plan_dir):
        self.checklist_path = plan_dir / "checklist.md"
        self.log_path = plan_dir / "weekly-log.md"
        self.text = self.checklist_path.read_text()
        self.log = self.log_path.read_text()
        rules = section(self.text, "规则")
        if rules is None:
            die("执行清单缺少「## 规则」一节")
        m = re.search(rf"W1 = ({DATE})", rules)
        if not m:
            die("「规则」里找不到「W1 = YYYY-MM-DD」")
        self.w1 = date.fromisoformat(m.group(1))
        self.stops = [
            (name, date.fromisoformat(a), date.fromisoformat(b), int(after))
            for name, a, b, after in re.findall(
                rf"^\| ([^|]+?) \| ({DATE}) \| ({DATE}) \| W(\d+) \|$", rules, re.M)
        ]
        if not self.stops:
            die("「规则」里找不到停学期表（| 停学期 | 起 | 止 | 在第几周后 |）")
        m = re.search(r"（W(\d+)），共", self.text)
        self.last = int(m.group(1)) if m else None
        # 周历：W0 是 W1 前一周；周一落在停学期里的周不占周号
        self.monday = {0: self.w1 - WEEK}
        d, n = self.w1, 0
        while n < (self.last or 0) + 60:
            if not self.stop_at(d):
                n += 1
                self.monday[n] = d
            d += WEEK

    def stop_at(self, d):
        return next((s for s in self.stops if s[1] <= d <= s[2]), None)

    def sunday(self, n):
        return self.monday[n] + timedelta(days=6)

    def label(self, n):
        return f"W{n}（{fmt_range(self.monday[n], self.sunday(n))}）"

    def week_of(self, d):
        return next((n for n, m in self.monday.items() if m <= d <= m + timedelta(days=6)), None)


# ---------- week ----------

def cmd_week(plan, today):
    head = f"今天：{today}（周{WEEKDAYS[today.weekday()]}），"
    stop = plan.stop_at(today)
    n = plan.week_of(today)
    if today < plan.monday[0]:
        print(head + f"还没到 W0（{plan.monday[0]} 起）")
    elif stop:
        name, a, b, after = stop
        print(head + f"停学：{name}（{fmt_range(a, b)}），上一个学习周 W{after}")
    elif plan.last is not None and (n is None or n > plan.last):
        print(head + f"计划已结束（W{plan.last} 于 {plan.sunday(plan.last)} 结束）")
    else:
        print(head + plan.label(n) + ("，开学前准备周" if n == 0 else ""))

    nxt = next((s for s in sorted(plan.stops, key=lambda s: s[1]) if s[1] > today), None)
    print("下个停学：" + (f"{nxt[0]}（{fmt_range(nxt[1], nxt[2])}，W{nxt[3]} 后）" if nxt else "无"))

    log = strip_fences(plan.log)
    logged = {int(x) for x in re.findall(r"^### W(\d+)（", log, re.M)}
    logged_stops = set(re.findall(r"^### 停学：(.+?)（", log, re.M))
    pending = [
        (plan.monday[k], plan.label(k)) for k in plan.monday
        if plan.sunday(k) <= today and k not in logged and (plan.last is None or k <= plan.last)
    ]
    pending += [
        (a, f"停学：{name}（{fmt_range(a, b)}）") for name, a, b, _ in plan.stops
        if b <= today and name not in logged_stops
    ]
    print("待复盘：" + ("、".join(x for _, x in sorted(pending)) or "无"))


# ---------- check ----------

def slug(heading):
    """GitHub 的锚点规则：小写，去掉标点，空格换成连字符。"""
    h = heading.strip().lower()
    h = "".join(c for c in h if unicodedata.category(c)[0] in "LNM" or c in " -_")
    return h.replace(" ", "-")


def check_links(src, errors):
    text = strip_fences(src.read_text())
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if "://" in target or target.startswith("mailto:"):
            continue
        path, _, anchor = target.partition("#")
        f = (src.parent / path) if path else src
        if not f.exists():
            errors.append(f"{src.name}：链接目标不存在 {target}")
            continue
        if anchor:
            slugs = {slug(h) for h in re.findall(r"^#+ (.+)$", strip_fences(f.read_text()), re.M)}
            if anchor not in slugs:
                errors.append(f"{src.name}：锚点不存在 {target}")


def check_dates(plan, name, text, errors):
    def known(n):
        if n not in plan.monday:
            errors.append(f"{name}：W{n} 超出周历")
            return False
        return True

    # 单周日期：Wn（周日）
    for n, ds in re.findall(rf"W(\d+)（({END})）", text):
        n = int(n)
        if known(n) and end_date(plan.sunday(n), ds) != plan.sunday(n):
            errors.append(f"{name}：W{n}（{ds}）应为 W{n}（{plan.sunday(n)}）")
    # 多周区间：Wa–Wb（Wa 周一 – Wb 周日）
    for a, b, d1, d2 in re.findall(rf"W(\d+)–W(\d+)（({DATE}) – ({END})", text):
        a, b = int(a), int(b)
        if known(a) and known(b):
            s = date.fromisoformat(d1)
            if s != plan.monday[a] or end_date(s, d2) != plan.sunday(b):
                errors.append(f"{name}：W{a}–W{b}（{d1} – {d2}）应为 "
                              f"W{a}–W{b}（{fmt_range(plan.monday[a], plan.sunday(b))}）")
    # 单周区间：Wn（周一 – 周日），如周志标题
    for n, d1, d2 in re.findall(rf"(?<!–)W(\d+)（({DATE}) – ({END})）", text):
        n = int(n)
        if known(n):
            s = date.fromisoformat(d1)
            if s != plan.monday[n] or end_date(s, d2) != plan.sunday(n):
                errors.append(f"{name}：W{n}（{d1} – {d2}）应为 {plan.label(n)}")


def check_current(plan, errors):
    cur = section(plan.text, "当前位置")
    if cur is None:
        errors.append("执行清单缺少「## 当前位置」一节")
        return
    m = re.search(rf"^\*\*W(\d+)[^｜*\n]*｜({DATE}) – ({END})\*\*", cur, re.M)
    if not m:
        errors.append("当前位置：找不到「**Wn …｜起 – 止**」那一行")
        return
    n, d1, d2 = int(m.group(1)), m.group(2), m.group(3)
    s = date.fromisoformat(d1)
    if n in plan.monday and (s != plan.monday[n] or end_date(s, d2) != plan.sunday(n)):
        errors.append(f"当前位置：W{n} 的起止 {d1} – {d2} 应为 {fmt_range(plan.monday[n], plan.sunday(n))}")


def check_stops(plan, errors):
    for name, a, b, after in plan.stops:
        if a.weekday() != 0 or b.weekday() != 6:
            errors.append(f"停学期表：{name} 应从周一开始、到周日结束（{a} – {b}）")
        before = plan.week_of(a - timedelta(days=1))
        if before != after:
            errors.append(f"停学期表：{name} 的「在第几周后」应为 W{before}，写的是 W{after}")


def check_stages(plan, errors):
    summary = []
    for title, is_system in (("系统线总表", True), ("数学 / AI 线总表", False)):
        sec = section(plan.text, title)
        if sec is None:
            errors.append(f"执行清单缺少「## {title}」一节")
            continue
        prev, count = 0, 0
        for header, rows in tables(sec):
            if "预算" not in header or "计划起止" not in header:
                continue
            bi, ri = header.index("预算"), header.index("计划起止")
            for row in rows:
                bud = re.match(r"(\d+) 周", row[bi])
                rng = re.search(r"W(\d+)–W(\d+)", row[ri])
                if not bud or not rng:
                    continue
                a, b, bud = int(rng.group(1)), int(rng.group(2)), int(bud.group(1))
                stage = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", row[0])
                if b - a + 1 != bud:
                    errors.append(f"{title}：{stage} 预算 {bud} 周，但 W{a}–W{b} 是 {b - a + 1} 周")
                if a != prev + 1:
                    errors.append(f"{title}：{stage} 起点 W{a} 未接上前一阶段的 W{prev}")
                prev, count = b, count + 1
        if is_system:
            expect = plan.last
        else:
            merge = re.search(r"\*W(\d+)（[^）]*）起并入", sec)
            expect = int(merge.group(1)) - 1 if merge else None
        if expect is not None and prev != expect:
            errors.append(f"{title}：终点 W{prev}，应为 W{expect}" + ("（周期最后一周）" if is_system else "（合并前一周）"))
        summary.append(f"{title} {count} 个阶段 W1–W{prev}")
    return summary


def check_completion(plan, errors):
    """每张带「预期 / 实际 / 偏差」列的表：实际完成的格式，偏差 = 实际 − 预期。"""
    for header, rows in tables(plan.text):
        exp = next((header.index(h) for h in ("预期完成", "必须完成", "计划起止") if h in header), None)
        act = next((header.index(h) for h in ("实际完成", "实际起止") if h in header), None)
        if exp is None or act is None or "偏差" not in header:
            continue
        dev, span = header.index("偏差"), header[act] == "实际起止"
        for row in rows:
            if len(row) != len(header):
                errors.append(f"表格列数不对：{' | '.join(row)[:40]}")
                continue
            m = re.search(r"W\d+–W(\d+)" if span else r"W(\d+)", row[exp])
            if not m:
                continue  # 停学、合并等说明行
            label = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", row[0])[:30]
            if not row[act]:
                if row[dev]:
                    errors.append(f"{label}：写了偏差 {row[dev]}，但实际完成为空")
                continue
            pat = rf"^W\d+–W(\d+)（{DATE} – (?:{END})）$" if span else rf"^W(\d+)（{DATE}）$"
            a = re.match(pat, row[act])
            if not a:
                fmt = "Wa–Wb（起 – 止）" if span else "Wn（该周周日）"
                errors.append(f"{label}：实际完成「{row[act]}」应写成 {fmt}")
                continue
            want = fmt_dev(int(a.group(1)) - int(m.group(1)))
            if row[dev] != want:
                errors.append(f"{label}：偏差应为 {want}，写的是「{row[dev]}」")


def check_log(plan, errors):
    log = strip_fences(plan.log)
    seen = []
    for line in re.findall(r"^### W.*$", log, re.M):
        m = re.match(rf"^### W(\d+)（{DATE} – (?:{END})）$", line)
        if not m:
            errors.append(f"周志：标题格式应为「### Wn（YYYY-MM-DD – MM-DD）」：{line}")
            continue
        n = int(m.group(1))
        if n in seen:
            errors.append(f"周志：W{n} 重复记录")
        elif seen and n < seen[-1]:
            errors.append(f"周志：W{n} 写在 W{seen[-1]} 之后，顺序颠倒")
        seen.append(n)
    stops = {name: (a, b) for name, a, b, _ in plan.stops}
    for name, rng in re.findall(r"^### 停学：(.+?)（(.+?)）$", log, re.M):
        if name not in stops:
            errors.append(f"周志：停学期表里没有「{name}」")
        elif rng != fmt_range(*stops[name]):
            errors.append(f"周志：停学记录「{name}」的起止应为 {fmt_range(*stops[name])}，写的是 {rng}")
    return len(seen)


def cmd_check(plan):
    errors = []
    check_links(plan.checklist_path, errors)
    check_links(plan.log_path, errors)
    check_dates(plan, "执行清单", strip_fences(plan.text), errors)
    check_dates(plan, "周志", strip_fences(plan.log), errors)
    check_current(plan, errors)
    check_stops(plan, errors)
    stages = check_stages(plan, errors)
    check_completion(plan, errors)
    weeks = check_log(plan, errors)
    if errors:
        print("\n".join(f"- {e}" for e in errors))
        print(f"共 {len(errors)} 处问题")
        sys.exit(1)
    print("；".join(stages) + f"；周志 {weeks} 条周记录")
    print("全部通过")


def main():
    p = argparse.ArgumentParser(description="计算机基础补课计划的周历与校验")
    p.add_argument("command", choices=["week", "check"])
    p.add_argument("--date", type=date.fromisoformat, default=date.today(), help="week 用的日期，默认今天")
    p.add_argument("--plan-dir", type=Path, default=Path("plan"))
    args = p.parse_args()
    plan = Plan(args.plan_dir)
    if args.command == "week":
        cmd_week(plan, args.date)
    else:
        cmd_check(plan)


if __name__ == "__main__":
    main()
