"""progress.py 测试。

在仓库根目录运行：uv run python -m unittest discover -s .agents/skills/weekly-review/tests -v

每个用例把仓库里真实的 plan/ 和 docs/roadmap.md 复制到临时目录，按需改坏一处，再用子进程调用真实脚本。
基线（预期完成、计划起止）写下后不再改，所以改坏基线的用例不会因为每周复盘而失效。

覆盖的失败方式：
周历（week）
1. 周号算错：W1 第一天、W0、跨年的周（日期区间要写出年份）、停学期之后的第一周
2. 停学期内的日期被算进某个学习周，或没说是哪段停学、上一个学习周是哪周
3. 待复盘列表：漏掉周日当天结束的周；把还没结束的周算进去；周志里已有记录的周又列出来；
   已结束的停学期没提示记录；计划开始前的日期报错而不是说明还没到 W0
4. 「规则」里缺 W1 或停学期表时，没报错就按错误的周历往下算
校验（check）
5. 合法文件被误报：仓库里真实的 plan/ 通不过；填对了的实际完成和偏差、阶段实际起止被误报
6. 单周日期、区间起止、「当前位置」那一周的起止、周志标题的日期写错，没报错
7. 阶段预算和区间周数不符、阶段之间有空档、系统线终点不是周期最后一周，没报错
8. 相对链接指向不存在的文件、锚点不存在，没报错
9. 实际完成填了但偏差算错，或偏差写了但实际完成是空的，没报错
10. 周志同一周写了两条、顺序颠倒、标题格式不对、停学记录的名字或起止和停学期表不符，没报错
11. 停学期表本身写错（不是从周一开始、「在第几周后」不对），没报错
"""

import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "progress.py"


class Workspace:
    """临时目录里的 plan/ 和 docs/roadmap.md 副本。"""

    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        (self.dir / "docs").mkdir()
        shutil.copy(ROOT / "docs" / "roadmap.md", self.dir / "docs" / "roadmap.md")
        shutil.copytree(ROOT / "plan", self.dir / "plan")
        self.checklist = self.dir / "plan" / "checklist.md"
        self.log = self.dir / "plan" / "weekly-log.md"

    def replace(self, path, old, new, count=1):
        text = path.read_text()
        assert old in text, f"夹具里找不到要替换的文本：{old}"
        path.write_text(text.replace(old, new, count))

    def append_log(self, *lines):
        with self.log.open("a") as f:
            f.write("\n" + "\n".join(lines) + "\n")

    def run(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args, "--plan-dir", str(self.dir / "plan")],
            capture_output=True, text=True,
        )

    def close(self):
        self.tmp.cleanup()


def log_heading(n):
    """W0–W9 之间没有停学期，按 W1 = 2026-11-30 直接推算，不依赖被测脚本。"""
    monday = date(2026, 11, 30) + timedelta(weeks=n - 1)
    sunday = monday + timedelta(days=6)
    end = sunday.strftime("%m-%d") if sunday.year == monday.year else sunday.isoformat()
    return f"### W{n}（{monday.isoformat()} – {end}）"


class Base(unittest.TestCase):
    def setUp(self):
        self.ws = Workspace()

    def tearDown(self):
        self.ws.close()

    def week(self, day):
        r = self.ws.run("week", "--date", day)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout

    def check_ok(self):
        r = self.ws.run("check")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("全部通过", r.stdout)

    def check_fails(self, *needles):
        r = self.ws.run("check")
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        for needle in needles:
            self.assertIn(needle, r.stdout)


class WeekTest(Base):
    # 1
    def test_week_numbers(self):
        self.assertIn("今天：2026-11-30（周一），W1（2026-11-30 – 12-06）", self.week("2026-11-30"))
        self.assertIn("今天：2026-11-25（周三），W0（2026-11-23 – 11-29）", self.week("2026-11-25"))
        self.assertIn("W5（2026-12-28 – 2027-01-03）", self.week("2027-01-01"))
        self.assertIn("W10（2027-02-15 – 02-21）", self.week("2027-02-15"))

    # 2
    def test_inside_stop(self):
        out = self.week("2027-02-03")
        self.assertIn("停学：2027 春节（2027-02-01 – 02-14）", out)
        self.assertIn("上一个学习周 W9", out)
        self.assertNotIn("W10（", out)

    def test_next_stop(self):
        self.assertIn("下个停学：2027 春节（2027-02-01 – 02-14，W9 后）", self.week("2026-11-30"))

    # 3
    def test_pending_includes_week_ending_today(self):
        self.assertIn("待复盘：W0（2026-11-23 – 11-29）", self.week("2026-11-29"))
        self.assertIn("待复盘：无", self.week("2026-11-28"))

    def test_pending_skips_logged_and_unfinished_weeks(self):
        self.ws.append_log(log_heading(0))
        self.assertIn("待复盘：W1（2026-11-30 – 12-06）、W2（2026-12-07 – 12-13）", self.week("2026-12-13"))
        out = self.week("2026-12-09")
        self.assertIn("待复盘：W1（2026-11-30 – 12-06）", out)
        self.assertNotIn("W2（2026-12-07", out.split("待复盘：")[1])

    def test_pending_stop(self):
        self.ws.append_log(*(log_heading(n) for n in range(10)))
        out = self.week("2027-02-16")
        self.assertIn("待复盘：停学：2027 春节（2027-02-01 – 02-14）", out)
        self.assertNotIn("W10（2027-02-15", out.split("待复盘：")[1])
        self.ws.append_log("### 停学：2027 春节（2027-02-01 – 02-14）")
        self.assertIn("待复盘：无", self.week("2027-02-16"))

    def test_before_plan(self):
        out = self.week("2026-11-20")
        self.assertIn("还没到 W0（2026-11-23 起）", out)
        self.assertIn("待复盘：无", out)

    # 4
    def test_missing_rules(self):
        self.ws.replace(self.ws.checklist, "W1 = 2026-11-30", "W1 从 2026-11-30 开始")
        r = self.ws.run("week", "--date", "2026-11-30")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("W1", r.stderr)

    def test_missing_stop_table(self):
        self.ws.replace(self.ws.checklist, "| 停学期 | 起 | 止 | 在第几周后 |", "停学期：")
        text = self.ws.checklist.read_text()
        lines = [l for l in text.splitlines() if not l.startswith("| 202")]
        self.ws.checklist.write_text("\n".join(lines) + "\n")
        r = self.ws.run("week", "--date", "2026-11-30")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("停学期", r.stderr)


class CheckTest(Base):
    # 5
    def test_real_plan_passes(self):
        self.check_ok()

    def test_filled_rows_pass(self):
        self.ws.replace(self.ws.checklist,
                        "| W1 | 3B1B《微积分的本质》1–12 集 | W1（2026-12-06） | | |",
                        "| W1 | 3B1B《微积分的本质》1–12 集 | W1（2026-12-06） | W2（2026-12-13） | +1 周 |")
        self.ws.replace(self.ws.checklist,
                        "| 7 周 | W1–W7（2026-11-30 – 2027-01-17） | | |",
                        "| 7 周 | W1–W7（2026-11-30 – 2027-01-17） | W1–W6（2026-11-30 – 2027-01-10） | -1 周 |")
        self.ws.append_log(log_heading(0), log_heading(1), "### 停学：2027 春节（2027-02-01 – 02-14）")
        self.check_ok()

    # 6
    def test_single_date_wrong(self):
        self.ws.replace(self.ws.checklist, "W7（2027-01-17）", "W7（2027-01-18）")
        self.check_fails("W7（2027-01-18）")

    def test_range_wrong(self):
        self.ws.replace(self.ws.checklist, "W8–W12（2027-01-18 – 03-07", "W8–W12（2027-01-18 – 03-14")
        self.check_fails("W8–W12（2027-01-18 – 03-14）")

    def test_current_week_wrong(self):
        self.ws.replace(self.ws.checklist, "**W0 开学前｜2026-11-23 – 11-29**", "**W0 开学前｜2026-11-24 – 11-29**")
        self.check_fails("当前位置")

    def test_log_heading_date_wrong(self):
        self.ws.append_log("### W1（2026-11-30 – 12-07）")
        self.check_fails("W1（2026-11-30 – 12-07）")

    # 7
    def test_stage_budget_wrong(self):
        self.ws.replace(self.ws.checklist, "| 7 周 | W1–W7", "| 8 周 | W1–W7")
        self.check_fails("预算 8 周")

    def test_stage_gap(self):
        self.ws.replace(self.ws.checklist, "| 5 周 | W8–W12（2027-01-18 – 03-07，含春节）",
                        "| 4 周 | W9–W12（2027-01-25 – 03-07，含春节）")
        self.check_fails("未接上")

    def test_system_end(self):
        self.ws.replace(self.ws.checklist, "2029-03-04（W110）", "2029-03-11（W111）")
        self.check_fails("W111")

    # 8
    def test_broken_anchor(self):
        self.ws.replace(self.ws.checklist, "../docs/roadmap.md#阶段-0工具与-c-语言", "../docs/roadmap.md#不存在")
        self.check_fails("#不存在")

    def test_broken_link(self):
        self.ws.replace(self.ws.checklist, "[weekly-log.md](weekly-log.md)", "[weekly-log.md](weekly.md)")
        self.check_fails("weekly.md")

    # 9
    def test_deviation_wrong(self):
        self.ws.replace(self.ws.checklist,
                        "| W1 | 3B1B《微积分的本质》1–12 集 | W1（2026-12-06） | | |",
                        "| W1 | 3B1B《微积分的本质》1–12 集 | W1（2026-12-06） | W2（2026-12-13） | 0 |")
        self.check_fails("+1 周")

    def test_deviation_without_actual(self):
        self.ws.replace(self.ws.checklist,
                        "| W1 | 3B1B《微积分的本质》1–12 集 | W1（2026-12-06） | | |",
                        "| W1 | 3B1B《微积分的本质》1–12 集 | W1（2026-12-06） | | +1 周 |")
        self.check_fails("实际完成为空")

    # 10
    def test_log_duplicate_and_order(self):
        self.ws.append_log(log_heading(0), log_heading(1), log_heading(1))
        self.check_fails("重复")

    def test_log_order(self):
        self.ws.append_log(log_heading(1), log_heading(0))
        self.check_fails("顺序")

    def test_log_heading_format(self):
        self.ws.append_log("### W1（2026-12-06）")
        self.check_fails("格式")

    def test_log_stop_mismatch(self):
        self.ws.append_log("### 停学：2027 春节（2027-02-01 – 02-13）")
        self.check_fails("2027 春节")

    def test_log_stop_unknown(self):
        self.ws.append_log("### 停学：2027 元旦（2027-01-01 – 01-03）")
        self.check_fails("2027 元旦")

    # 11
    def test_stop_table_after_week(self):
        self.ws.replace(self.ws.checklist, "| 2027 春节 | 2027-02-01 | 2027-02-14 | W9 |",
                        "| 2027 春节 | 2027-02-01 | 2027-02-14 | W10 |")
        self.check_fails("在第几周后")

    def test_stop_table_not_monday(self):
        self.ws.replace(self.ws.checklist, "| 2027 国庆 | 2027-10-04 | 2027-10-10 | W42 |",
                        "| 2027 国庆 | 2027-10-05 | 2027-10-10 | W42 |")
        self.check_fails("周一")


if __name__ == "__main__":
    unittest.main()
