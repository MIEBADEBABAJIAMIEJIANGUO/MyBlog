# 文件说明：生成「转产品」方向的 ATS 友好单栏简历（DOCX + 可转 PDF）。
# 底座与 BOSS 版一致：单栏、无表格、标准小节标题、公司/职位/时间同一行、日期 YYYY.MM。
# 内容策略：以真实做过的系统为载体，用「问题 → 动作 → 结果」的产品语言重述，
#           不虚构产品经理头衔、不编用户量/营收等无法核实的指标。
import sys
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT = sys.argv[1] if len(sys.argv) > 1 else "唐文轩-产品经理-简历.docx"

CJK_FONT = "微软雅黑"
LATIN_FONT = "Calibri"
INK = RGBColor(0x1A, 0x1A, 0x1A)
MUTED = RGBColor(0x55, 0x55, 0x55)


def set_run_font(run, size=10.5, bold=False, color=INK):
    run.font.name = LATIN_FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    rpr = run._element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.append(fonts)
    fonts.set(qn("w:ascii"), LATIN_FONT)
    fonts.set(qn("w:hAnsi"), LATIN_FONT)
    fonts.set(qn("w:eastAsia"), CJK_FONT)


def set_bottom_border(paragraph, color="BFBFBF", size=6):
    ppr = paragraph._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), color)
    pbdr.append(bottom)
    ppr.append(pbdr)


def section_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    set_run_font(run, 12, bold=True)
    set_bottom_border(p)
    return p


def body(doc, text, size=10.5, bullet=False, color=INK, space_after=1):
    p = doc.add_paragraph()
    fmt = p.paragraph_format
    fmt.space_before = Pt(0)
    fmt.space_after = Pt(space_after)
    fmt.line_spacing = 1.08
    if bullet:
        fmt.left_indent = Cm(0.55)
        fmt.first_line_indent = Cm(-0.55)
        text = "• " + text
    run = p.add_run(text)
    set_run_font(run, size, color=color)
    return p


def entry_line(doc, left, right):
    """公司/项目 | 角色 | 时间 写在同一行，便于简历解析器按行抽取。"""
    p = doc.add_paragraph()
    fmt = p.paragraph_format
    fmt.space_before = Pt(4)
    fmt.space_after = Pt(1)
    fmt.line_spacing = 1.15
    fmt.keep_with_next = True
    run = p.add_run(left)
    set_run_font(run, 10.5, bold=True)
    run2 = p.add_run("　|　" + right)
    set_run_font(run2, 10, color=MUTED)
    return p


def sub_line(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    set_run_font(run, 9.5, color=MUTED)
    return p


doc = Document()

sec = doc.sections[0]
sec.page_width = Cm(21)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(1.3)
sec.bottom_margin = Cm(1.3)
sec.left_margin = Cm(2)
sec.right_margin = Cm(2)

normal = doc.styles["Normal"]
normal.font.name = LATIN_FONT
normal.font.size = Pt(10.5)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), CJK_FONT)

# ---------------- 抬头 ----------------
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
set_run_font(p.add_run("唐文轩"), 20, bold=True)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(1)
set_run_font(p.add_run("产品经理（B 端 / AI 应用）｜4 年企业级系统设计与交付经验"), 11, color=MUTED)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(0)
set_run_font(p.add_run("手机：182-6032-9723　｜　邮箱：marcoustang@gmail.com　｜　现居：上海"), 10)

# ---------------- 求职意向 ----------------
section_heading(doc, "求职意向")
body(doc, "产品经理（企业服务 / AI 应用方向），期望城市上海。研发转产品，能把业务诉求直接翻译成可执行方案，"
          "已独立完成 3 套业务系统从需求到上线的闭环。")

# ---------------- 个人优势 ----------------
section_heading(doc, "个人优势")
for t in [
    "4 年 B 端系统落地经验：国家电网检测平台、船舶智能化中台、多套低代码业务系统，走完「需求调研 → 流程设计 → 研发协同 → 验收上线」全流程。",
    "平台型产品经验：定义子系统接入契约与协作规范，支撑 4 个子系统独立开发上线，理解多团队并行的边界划分与故障隔离。",
    "AI 应用从 0 到 1：RAG 问答覆盖导入 → 检索 → 生成 → 引用回溯，按模型能力边界（幻觉、延迟）设计产品约束。",
    "技术背景：能读代码、能在低代码平台直接搭出可点原型，需求可执行性强，减少跨职能沟通损耗。",
]:
    body(doc, t, bullet=True)

# ---------------- 工作经历 ----------------
section_heading(doc, "工作经历")

entry_line(doc, "上海招商局招商智科　|　前端开发（平台接入方案负责人）", "2026.06 - 至今")
body(doc, "参与船舶智能化中台的平台化设计：梳理能效、监控、数字化交付、岸船同步 4 个子系统的接入诉求，"
          "输出统一接入契约与接入规范，明确各团队职责边界。", bullet=True)
body(doc, "负责「数字化交付」子系统的需求落地：与业务方确认船舶文档管理、证书告警、维保提醒等场景的字段与流程。", bullet=True)
body(doc, "主导 RAG 智能问答的方案设计：定义「文件导入 → 向量化 → 检索 → 生成 → 引用回看」的可用路径，"
          "用引用页码解决「答案不可信」这一落地阻碍。", bullet=True)

entry_line(doc, "上海骞行　|　低代码业务系统负责人（需求到交付）", "2025.06 - 2025.12")
body(doc, "独立负责三套业务系统（YFS 工单、CCAB 窗口匹配、多维表格合同管理）的需求评审、方案设计与交付上线。", bullet=True)
body(doc, "与财务、产品共同确定合同管理的字段模型与三表联动规则，把分散在多维表格里的采购 / 销售 / 开票数据"
          "统一成可追溯的系统数据，明确「签署到执行」的口径。", bullet=True)
body(doc, "设计工单与窗口匹配的业务流程：状态机、转单规则、超时催办（24 小时 / 12 小时定时），"
          "并把消息通知规则做成配置项，交付后由业务侧自助维护。", bullet=True)

entry_line(doc, "上海思创电器设备有限公司　|　前端开发（国家电网检测平台）", "2023.09 - 2025.04")
body(doc, "参与与北京电科院对接的送检业务线上化：梳理委托单字段、流程节点与角色权限，把线下 Word 流转搬到系统。", bullet=True)
body(doc, "推动「试验完成后自动生成样品合格检测报告」，替代原先人工整理报告的环节。", bullet=True)

entry_line(doc, "云智能科技　|　前端开发实习生（数字化货代平台）", "2022.08 - 2023.07")
body(doc, "参与跨境货代平台的官网、管理后台与移动端需求落地，涉及多语言、在线支付与 AI 客服接入。", bullet=True)

# ---------------- 项目经历 ----------------
section_heading(doc, "项目经历")

entry_line(doc, "船舶智能化中台 · 平台接入方案　|　方案负责人", "2026.06 - 至今")
sub_line(doc, "问题：4 个子系统由不同团队开发，接入方式各异，主应用容易被单个子系统拖垮。")
body(doc, "设计接入契约：一个配置文件声明模块信息、菜单、路由、多语言、样式与初始化钩子，主应用自动装载。", bullet=True)
body(doc, "定义加载状态与故障边界：子系统不可用时只标记异常，不影响主应用与其他子系统启动。", bullet=True)
body(doc, "产出接入 checklist，新增子系统按清单接入；子系统可独立发版，主应用无需重新打包。", bullet=True)

entry_line(doc, "数字化交付 · RAG 智能问答　|　产品设计 + 落地", "2026.06 - 至今")
sub_line(doc, "问题：船舶文档（证书、图纸、说明书）体量大，靠人工翻查，效率低且容易漏。")
body(doc, "设计知识库导入与向量化流程，把「文件是否可问」这件事做成可观测状态（处理中 / 失败 / 可重试）。", bullet=True)
body(doc, "针对大模型幻觉设计约束：每个回答必须带引用文件与页码，可一键回到原文核对。", bullet=True)
body(doc, "交互上支持逐字输出与随时中止、历史会话导出，长文档场景下用户不必干等整段生成。", bullet=True)

entry_line(doc, "延锋 YFS 工单系统　|　独立负责需求与交付", "2025.06 - 2025.12")
sub_line(doc, "问题：四类运维工单散落在不同系统，人工在群里派单，漏单和超时无法追溯。")
body(doc, "把 WMS、ISEE 报警、IT 变更、服务器上下线四类工单接入统一入口，飞书卡片一键接单。", bullet=True)
body(doc, "设计状态流转与回调：接单 → 更新状态 → 回调第三方平台 → 完成通知，异常单可重放。", bullet=True)
body(doc, "24 小时定时扫描未接单工单并二次提醒，通知规则、站点与 BU 做成后台配置项。", bullet=True)

entry_line(doc, "社群 / 内容电商经营报表自动化　|　独立负责（内部工具）", "2025.12 - 2026.03")
sub_line(doc, "问题：数据分散在吉客云订单、本地 Excel 与小红书投放后台，日报靠人工汇总，各组口径不一致。")
body(doc, "与业务确认口径（业务日按 10:00 切分、店铺与货品编码如何对齐），并串联「拉订单 → 导出投放 → 合并目标与成本 → 生成报表 → 定时邮件推送」，替代手工汇总。", bullet=True)

# ---------------- 教育经历 ----------------
section_heading(doc, "教育经历")
entry_line(doc, "广东白云学院　|　软件工程　|　本科", "2019.09 - 2023.06")
body(doc, "GPA 4.0（专业前 5%）；主修软件工程、数据结构与算法、线性代数、离散数学。")
body(doc, "证书：大学英语四级（CET-4）、大学英语六级（CET-6）、普通话二级甲等")

# ---------------- 产品能力 ----------------
section_heading(doc, "产品能力")
for t in [
    "需求与方案：需求调研与访谈、业务流程梳理、状态机与权限模型、字段与口径定义、验收 checklist、指标与埋点",
    "平台与协作：多团队接入规范、接口契约、跨端一致性、发布与灰度、故障边界划分",
    "AI 应用：RAG 知识库设计、Prompt 设计、流式交互、引用溯源、能力边界与降级策略",
    "工具与原型：飞书 aPaaS / 多维表格（可直接出可点原型）、AI 辅助（Cursor / Trae）",
]:
    body(doc, t, bullet=True)

doc.save(OUT)
print("saved:", OUT)
