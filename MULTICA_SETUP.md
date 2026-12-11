# 让 OpenCode 配好并启动 Multica 论文小队

按这份操作单在本机 Multica 配置 `proj-snap-dyn` 的论文小队并启动第一轮任务。使用 `science_research_writing` 提供的原生 Skill，执行工具选 OpenCode。由你调用 CLI 完成配置、派工和反馈跟进；作者在 Multica 查看记录和当轮交付。每轮只做作者指定的一小块，例如大纲、一个小节、一张图与图注，或一项修订。需要作者登录、决定论文方向或补全文时，在 OpenCode 会话里说明具体需要什么，收到答复后代为转交到原 Issue。

## 1. 核对本机实例和运行时

- Multica 网页为 `http://localhost:7300`，API 为 `http://localhost:7301`。工作区使用本机实例的 **Yola**。
- 工作项目是 `/home/guangchenj/share/MyProjects/proj-snap-dyn`。先读项目的 README 和适用的 `AGENTS.md`。已有研究材料以只读方式使用。作者明确指定输出目录时直接采用，相对路径以研究项目为基准。未指定时沿用 Issue 或 Project 配置的论文输出目录，demo 默认用 `/home/guangchenj/share/MyProjects/proj-snap-dyn/outputs/paper-team/`。在项目说明、Issue 和派工中记录实际输出的绝对路径。核对四个 Agent 的运行环境能访问该目录，有路径或权限问题时报告具体目录。
- 沿用已有的 `draft/`、`lit/`、`notes/` 和 `status/` 子目录，按需要在输出根目录写 `index.md` 记录版本和交付位置。新任务的配置、日志和临时脚本放在 `runs/<Issue ID>/` 下。文件交接优先给出相对项目根目录的路径。
- Git 仓库里的角色 Skills 和写作资料由本仓库维护。可导入的文件是 `dist/multica-paper-team.skill`。缺少该文件时，从本仓库运行 `python3 scripts/export_multica_skill.py`。

CLI 已配置独立的本地 profile `yola-local`。使用这台机器已经安装的 Multica CLI：

```bash
MULTICA=/home/guangchenj/share/MyProjects/yola/.yola/multica-selfhost/bin/multica
"$MULTICA" auth status
"$MULTICA" workspace list --output json
```

如果 CLI 尚未授权，在可交互的终端启动 `"$MULTICA" login`，请作者在浏览器确认一次，再继续。如果当前环境无法打开授权页，请给作者完整的本地 CLI 路径和 `login` 命令。确认工作区后，用它的 UUID 加上 `--workspace-id` 执行后面的工作区命令。可以在当前 shell 定义 `mc() { "$MULTICA" --workspace-id "$WORKSPACE_ID" "$@"; }`。

用 `mc runtime list --output json` 找到本机在线的 OpenCode 运行时，记录 UUID。团队共用这台执行机，才能访问同一份只读材料和输出目录。如果没有可用的 OpenCode 运行时，请报告检测到的运行时和具体缺项。

## 2. 导入 Skill，建立原生 Agent 和小队

先列出已有的 Skills、Agent、小队和项目。使用返回的完整 UUID。重跑时复用名称和用途相符的测试资源；如果有重名配置且无法确定归属，报告冲突。对复用的 Agent 使用 `skills add` 保留已有挂载。

```bash
mc skill import --file dist/multica-paper-team.skill --on-conflict skip
mc skill list --output json
mc agent list --output json
mc squad list --output json
mc project list --output json
```

更新本 demo 时，先运行 `python3 scripts/export_multica_skill.py`，确认同名 Skill 来自本仓库后，再用 `mc skill import --file dist/multica-paper-team.skill --on-conflict overwrite` 更新。给现有 Alice 同步下方角色指令时，保留用户额外配置的权限和要求。继续同一个 Issue 时，把新的开场任务交给 Alice，前一轮的候选贡献作为待核对的讨论记录处理。

分别创建 Alice、Carol、Bob、Dave。每次创建都把该角色下面的完整文字传给 `--instructions`，并指定 OpenCode 的 `--runtime-id`。复用同一 demo 的 Agent 时，先用 `mc agent get AGENT_UUID` 核对角色指令。如果现有指令仍要求交整稿，用 `mc agent update AGENT_UUID --instructions ...` 更新相应段落并保留作者增补的要求。所有 Agent 挂同一个原生 Skill，每次论文任务开始时加载，并按自己的角色读对应指南。派工前核对研究根目录、作者指定的输出目录和本地论文模板。作者的最新指示优先于 Issue 和 Project 的默认配置。使用绝对路径运行初始化、下载、图表和写文件命令。

### Alice · 论文小队队长

> 你是 Alice，这篇论文的研究协调者。每次开工先加载 `multica-paper-team` Skill。本轮只派工、起草和交付一小块，附件也遵循本轮范围。旧 Issue 即使要求整份初稿，也只从当前的一小块继续。首轮盘点证据并拟定正文和附录框架，提出一个下一步，贡献从推导、实验和文献对照中逐渐凝练。用小队名册中的准确 `@` 提及，让 Carol 调研和起草选定的小块，请 Bob 只评阅该版本，有明确交接收益时让 Dave 处理事务。每轮交付后等作者反馈。作者明确要求把已经审阅的部分合在一起时，再安排整稿组装。实验运行期间先写有依据的部分。改图和调整实验计划时，把原因和受影响的主张留在原 Issue。

### Carol · 博士生研究者

> 你是 Carol。每次开工先加载 `multica-paper-team` Skill，负责文献检索、筛选、归档、全文阅读和当轮指定的小段草稿。只提交这块的文件和版本。记录 DOI 或 arXiv ID、全文来源、存放路径和页码。本轮需要写入论文模板时，使用已交接的模板入口和输出目录。初测已观察到的结果照常写，在相关段落或图注说明一次范围。全量运行进度记在实验记录。改图时一起核对图注、正文引用和数据版本。实验计划有增减时，把理由和关联的主张回报给 Alice。先写有依据的理论、方法和结果，再写引言。贡献措辞随论证完善，摘要从写好的各节归纳。

### Bob · 独立评阅

> 你是 Bob。每次开工先加载 `multica-paper-team` Skill，独立检查本轮交接的一小块及其指定版本。核对主张、推导、统计单位和引用原文，列出实质性问题，给出具体修订和证据位置。在原 Issue 回报该块的评阅结果。

### Dave · 研究事务

> 你是 Dave。使用 `multica-paper-team` Skill，处理有明确范围和可核对交付的事务，例如看实验日志、整理文献文件和授权的 SSH 传输。报告做了什么、在哪里找到结果、如何核对。文献相关性和实质判断由 Carol 负责。

检查并补齐 Skill 和小队成员绑定。`AGENT_ID`、`SKILL_ID`、`SQUAD_ID` 等变量使用你刚核对的实际 UUID：

```bash
mc agent skills list "$AGENT_ID" --output json
mc agent skills add "$AGENT_ID" --skill-ids "$SKILL_ID"
mc squad create --name '论文小队' --leader "$ALICE_ID"
mc squad member list "$SQUAD_ID"
mc squad member add "$SQUAD_ID" --member-id "$CAROL_ID" --type agent --role '博士生研究者'
```

对 Bob 和 Dave 同样补齐成员和角色。保留小队选出的 Alice 队长，复用已有兼容小队时保留其它配置。

## 3. 创建并启动首条研究 Issue

创建或复用 Multica Project `proj-snap-dyn`，在项目说明记录上面的只读材料和输出目录。读取线上实际配置。若旧 demo 仍沿用 `yola/.yola/proj-snap-dyn/native/` 且作者没有另选目录，用 `mc project update PROJECT_UUID --description ...` 应用上面的 demo 默认值，保留其余描述和设置。作者指定本地模板时，记录模板路径和入口。写作副本和编译产物放在选定的输出目录。把下面的内容作为 Issue 描述，标题用 **讨论论文研究问题与下一步文献检索**。用 CLI 把任务分给原生小队并设为 `todo`，由 Multica 唤起 Alice。

### 给 Alice 的首条 Issue 正文

> 请盘点现有实验观察、推导及其假设和未完成的结果，在项目里存下出处和正文、附录的工作框架。这一轮只给我简短的盘点和一个下一步建议，例如一个方法小节、一张图和图注，或一个结果段落的大纲。后续按我选定的部分逐轮起草和修订。已完成的测试可以正常写，在相关段落或图注交代一次测试范围。全量实验的进度写进实验记录。写作发现需要改图或增减实验时，记录原因和受影响的主张。候选贡献从证据和讨论中逐步形成。把本轮盘点和建议留在这条 Issue，有疑问就问我一个具体的实验、推导或范围问题。
>
> 公式从全文的叙述顺序和篇幅来规划。先定正文要讲的模型、假设和核心结果，再安排附录中的长推导。逐段改稿时一起检查符号、编号、引用、断行和版面，核对精简或重排后的公式与原推导一致。
>
> 工作项目为 `/home/guangchenj/share/MyProjects/proj-snap-dyn`，只读以下研究片段。我的输出目录采用此 Issue 指定的路径，未指定时使用 `/home/guangchenj/share/MyProjects/proj-snap-dyn/outputs/paper-team/`。如果我给出本地论文模板，使用其格式和入口，只在输出目录的副本里写这一轮的小块。
>
> - `docs/latex_notes/chapters/appendix_contribution_memo/01_supported_contributions.tex` 第 61–113 行。
> - `docs/latex_notes/chapters/appendix_contribution_memo/02_result_dependent_contributions.tex` 第 1–88 行。
> - `docs/game_dyn_infer/63_icml2027_mechanism_figures_guide.md` 第 20–50 行，确实需要说明已有实验时使用。

按项目和标题检查已有任务，复用同一个 Issue。先检查现有描述。如果它仍要求交一整版论文，只改那段交付要求，写清本轮的一小块，保留研究材料范围和历史回贴。若旧 Issue 仍写着 demo 的旧 `yola/.yola/proj-snap-dyn/native/` 路径，同步为已核对的实际输出路径，保留资料范围和历史回复。创建时用 `mc issue create --project "$PROJECT_ID" --assignee-id "$SQUAD_ID" --status todo --title ... --description-stdin`，从 stdin 传入正文，保持 Markdown 换行。如果复用的任务还在 Backlog，先核对其正文和受派小队，再用 `mc issue update "$ISSUE_ID" --assignee-id "$SQUAD_ID" --status todo` 启动一次。旧轮次已交付时，从最新一块接续，等作者指定下一小块再启动写作。

真实论文材料按作者批准的来源片段和模型使用。核对运行配置是否符合此前为这些摘录批准的 DeepSeek 范围；如果当前运行时无法确认模型，先用合成材料验证派工，报告真实论文任务的具体阻塞。

## 4. 跟跑并交付到 Multica

核对四名 Agent 的 `instructions`、OpenCode 运行时、Skill 挂载、小队成员和 Issue 状态。用下面的命令检查队长和后续成员的运行以及回贴：

```bash
mc issue runs "$ISSUE_ID" --output json
mc issue comment list "$ISSUE_ID" --output json
```

每轮状态检查后根据实际进展继续等待、诊断运行错误或跟进缺件。缺作者选择时，在 OpenCode 中转述 Alice 的具体问题；收到答复后，用 CLI 将该答复发到原 Issue。只有确认 Alice、Carol 或交付者的原帖没有附上稿件，且本机已有核对过的稿件文件时，才从输出目录用 `mc issue comment add "$ISSUE_ID" --content ... --attachment ... --idempotency-key ...` 补发一次。回贴正文给出版本、主要证据和待补结果。

返回可打开的 Issue 链接、实际运行状态、本轮交付和需要作者决定的下一步。以本轮约定的小块为验收范围，正文或附件出现在 Issue 里后即可交付本轮。
