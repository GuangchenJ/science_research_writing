# 在 Multica 配置可复用的论文小队

导入一次 `multica-paper-team`，就可以在同一个工作区把它挂到不同项目的小队和 Agent。Skill 提供论文协作方法。研究材料、输出目录、模板和每轮任务从当前 Project 或 Issue 取得。根据论文类型、作者本轮目标和现有材料，选择一个能推进稿件的片段。可以从方法、理论、结果、图或框架开始。作者要求合并已审阅的内容时再组装整稿。通过交互式 OpenCode 代办时，启动后继续跟踪该轮，把需要用户决定的问题带回同一个会话。

## 1. 核对当前工作区和现有配置

从用户当前打开的 Multica 工作区开始。通过 CLI 代办时，用已登录的 `multica` 命令。先列出工作区和现有配置，再决定要复用或补齐什么。已有相同名称时核对用途及所属工作区。

```bash
multica auth status
multica workspace list --output json
```

CLI 当前选错工作区时，可切换到用户当前使用的工作区，或给相关命令传 `--workspace-id`。仅在需要登录云端时运行 `multica setup cloud`，按提示完成授权。 [Multica CLI](https://multica.ai/docs/cli)

确认工作区后，检查已有配置。

```bash
multica runtime list --output json
multica skill list --output json
multica agent list --output json
multica squad list --output json
multica project list --output json
```

## 2. 导入或更新工作区 Skill

在 Skill 仓库根目录运行 `python3 scripts/export_multica_skill.py`，生成 `dist/multica-paper-team.skill`。在工作区的 **Team → Skills → New skill → Import from local** 导入，或使用下面的 CLI 命令。

```bash
multica skill import --file dist/multica-paper-team.skill
```

项目仓库中的 submodule、软链接或本地 Agent 的 Skills 目录供本地工具发现。Multica 原生小队使用导入到工作区并挂载到 Agent 的版本。开工前核对 OpenCode 实际读取的操作说明和 Multica 实际挂载的 Skill。工作区版本应包含本轮依赖的规则。发现版本不一致时先说明差异，并在授权范围内更新。修改仓库后重新打包，并在已确认来源的同名工作区 Skill 上应用更新。

```bash
multica skill import --file dist/multica-paper-team.skill --on-conflict overwrite
```

归档导入的覆盖操作由该 Skill 的创建者执行。更新后核对工作区里的内容和 Agent 挂载。 [Multica Skills](https://multica.ai/docs/skills)

## 3. 按角色复用 Agent 和小队

四个角色按职责匹配，可沿用现有 Agent。比如 Alice 任导师兼队长，Carol 任博士生兼主笔，Bob 任同行，负责事实核对与讨论，Dave 负责事务。姓名只作示例。每人挂载同一份 Skill。切换分工时，同时核对小队名册、Agent 指令和进行中 Issue 的分派说明，保留用户另行配置的要求。若旧配置仍要求同行主笔、博士生只提供材料或导师重写全文，先按作者确认的分工更新对应条目。单独覆盖 Skill 不会改动这些配置。

| 角色 | 可复制到 Agent 的指令 |
| --- | --- |
| 导师兼队长 | 每次论文任务先加载 `multica-paper-team`。从当前 Issue 和 Project 取得研究路径与目标。负责论文框架、派工、作者沟通和审稿。未定起点时和博士生、同行讨论，提出两三个可行选项并推荐一个，等作者选择。已选定时，把这一小块的写作目的和材料交给主笔。读稿并按需小改措辞和衔接，写得好可原样交付。需要调整论证、结构、公式或图表时，给出具体意见交原主笔改，再审阅。只向作者交付本轮审过的一小块和笔记链接。需要作者拍板时在原 Issue 单独发布「需要作者决定」，写明选项、影响和建议，原生提及已确认的作者，等明确答复再继续相关工作。仅按作者明确要求合稿。 |
| 博士生兼主笔 | 每次论文任务先加载 `multica-paper-team`。负责检索、归档和精读文献，整理证据、推导、出处与缺件记录。作者选定片段后，负责初稿和后续实质性修改，组织段落、符号、图表与文字，按目标版式检查。与同行讨论有疑问的事实。将独立稿、配套 Markdown 和必要的预览交回队长。收到意见后沿用最新审过的版本修订，再交队长复核。 |
| 同行（独立评阅） | 每次论文任务先加载 `multica-paper-team`。只负责事实核对和讨论。根据原始资料核实具体论断、推导、数据和引用，与导师、博士生或相关成员讨论分歧，在原 Issue 向队长报告核对结果、出处和未决问题。保留稿件原样，写作与返修交由博士生负责。 |
| 事务助手 | 每次论文任务先加载 `multica-paper-team`。负责指定的实验监看、批量整理或授权的文件传输，使用交接给你的环境和路径。交付保存位置及核对结果。 |

用能执行该角色任务的已连接运行时创建或选择 Agent。在 **Runtimes** 核对实际机器，确认它能读取研究资料和需要的模板，能写到本轮输出目录。不同机器上的路径可以不同。交接时使用接收方可访问的路径或已有共享文件。运行时变更后重新核对路径，避免把一台机器的绝对路径直接交给另一台。几个项目共用 Agent 时，按新任务需要选合适的既有 Agent 或运行时配置。遇到卡顿先核对活跃运行和失败原因，在授权的工具和模型范围内恢复。换用其他运行工具、模型或机器前先征得作者同意。

在工作区将 Skill 挂到相应 Agent，并在小队名册填写角色。下列命令使用从当前工作区查到的 UUID。

```bash
multica agent skills list "$AGENT_ID" --output json
multica agent skills add "$AGENT_ID" --skill-ids "$SKILL_ID"
multica squad member list "$SQUAD_ID"
```

如果需要创建 Agent 或小队，在界面设置或使用 `multica agent create --name ... --runtime-id ... --instructions ...`、`multica squad create --name ... --leader ...` 和 `multica squad member add ... --member-id ... --type agent --role ...`。核对实际角色和 Skill 挂载后再派工。论文小队的协作方式应设为「队长分派」；CLI 用 `multica squad get` 检查 `handoff_mode`，该模式值为 `leader`。 [Multica 运行时](https://multica.ai/docs/daemon-runtimes) · [Multica 小队](https://multica.ai/docs/squads)

## 4. 按项目配置首轮 Issue

Skill 和小队就绪后，打开用户选择的 Issue。已有 Project 可以保存共用设置。也可以直接在一条 Issue 填全本轮设置。只有要启动新任务时才创建 Issue。作者最新的设置优先，相对路径以该运行时上的研究目录为基准。

```text
研究目录 <执行机上的研究目录>
输出目录 <执行机上的用户指定目录，可选>
本地论文模板 <模板文件，或目录和入口，可选>
当前写作目标 <例如只做局部草稿，材料仍在整理>
本轮资料 <需要读取的文件、章节或资源>
本轮交付 <独立的小块草稿和相关 Markdown 链接，或请小队给 2–3 个起笔方案>
本轮验收 <按内容填写。公式块可检查符号、公式叙述顺序、数学一致性和成品栏宽>
配套笔记 <沿用已有证据、推导、写作提纲或修订记录，可选>
拍板人 <已确认的 Multica 成员，可选>
```

未指定输出时沿用该项目已有的论文工作区，必要时使用研究目录下的 `outputs/paper-team/`。如果连资料可读性或输出权限都无法确认，把具体路径问题反馈在原 Issue，继续能完成的部分。输出目录和模板可以按项目或轮次更换。

作者还没选先写哪块时，把首轮交付写成「起笔方案和建议」，由队长组织讨论并询问作者。确定论文方向后，也要明确这一轮具体写哪一块。当前目标是分段起草时，把正文片段另存为独立草稿并链接配套 Markdown。预览需要时单独编译，只显示本轮片段，用文件名或回贴标明是草稿预览，页面按正式章节的样式呈现。正式入口及其已有引用文件供草拟时阅读。作者要求在正文留位置时，只写一个短注释或占位符。等作者明确要求并入时，再改正文、已有章节文件或它的引用关系。索引要能看出版本、作者是否审过、证据位置和待补项。后续 Agent 先读草稿和与它相关的 Markdown，再续写或修订。作者要求合稿时，从审过的版本和笔记核对正文、引用和附录。把 Issue 交给原生小队并设为 **Todo**，由队长开始处理。作者也可以直接在同一条 Issue 回复队长，或通过提及选择器 @ 队长传达新意见。队长按名册派工，成员交回后由队长决定下一步并负责审修。派工前核对实际描述和给成员的指令是否都只指向选定的小块。标题简称「阶段一」不改变交付范围。摘要、引言、全文骨架和整篇 PDF 不能合在一个分段任务里。现有 Issue 从最近已确认的内容继续，旧描述中要求交整稿的部分改为本轮的一小块。CLI 创建时可用 `multica issue create --project "$PROJECT_ID" --assignee-id "$SQUAD_ID" --status todo --title ... --description-stdin`，从标准输入传正文。

## 5. 让代办会话把作者决定带回来

当 OpenCode 受托启动和跟进时，保留本轮 Issue ID，跟到本轮交付、确切阻塞或需要作者决定。核对实际受派者。用户委托 Multica 团队完成的写作、修稿和排版，由团队实施。负责代办的 OpenCode 转达、跟踪和核验，用户明确指定由它代改时才直接编辑论文产物。代办提交新任务时将 Issue 分给小队。作者的后续决定、返工要求和排版意见在原 Issue 转给队长。代办避免直接提及或重新指派博士生、同行、事务助手，这会把该次运行交给相应成员。明确另有授权的成员单独任务按作者的指定处理。代办发现成员回贴里已有明确的待作者选择时，要转回当前对话。用下面的只读命令检查运行和最近评论。接手旧轮次时也查看仍未解决的作者问题。运行结束后再确认评论，避免错过最后一条提问。

```bash
multica issue runs "$ISSUE_ID" --active --output json
multica issue comment list "$ISSUE_ID" --since "$ROUND_STARTED_AT" --compact --output json
```

`ROUND_STARTED_AT` 是本轮开始前记录的 RFC 3339 时间。用 `--thread <comment-id>` 读完整对话，确认问题仍未回答。新版队长用「需要作者决定」或「Author decision needed」标记等待作者的问题。旧 Agent 以普通评论明确向作者提出的选择也要转达。用评论 ID 避免在轮询时重复弹出。

发现待决定的问题就转回当前 OpenCode 对话。支持交互式 `question` 时用它弹出这一个问题。否则在聊天里直接列出问题、各真实选项会改变什么、建议和来源 Issue，让用户当场回答。拍板以作者明确答复为准，可以来自原 Issue 的作者回复或当前交互会话。代办用作者账号回贴只能转述实际收到的决定。把建议保留为待确认，暂缓创建或启动依赖该决定的下一轮。已有记录写成「作者已选」但确认来源不清时，先把记录和真实选项拿给作者核对。队长可同时用 Multica 原生 @ 提及已确认的作者，让用户也能从收件箱看到提问。 [OpenCode Question](https://opencode.ai/docs/tools/#question) · [Multica 评论提及](https://multica.ai/docs/comments#mentions)

收到决定后，先核对原评论下是否已经有作者的答复。代办范围包含回填时，把用户的实际决定回复到同一条提问下并交给队长，用提问评论 ID 做幂等键，避免重试发两次。回复后检查是否已排队让队长接续，可用 Issue 的回复路由。依赖决定的工作等答复后再安排。

```bash
multica issue comment add "$ISSUE_ID" --parent "$QUESTION_COMMENT_ID" \
  --content-stdin --idempotency-key "paper-decision-$QUESTION_COMMENT_ID" < "$REPLY_FILE"
```

`REPLY_FILE` 是在当轮输出目录中准备的作者答复。会话关闭后，通知依赖 Multica 的原生提及，OpenCode 转达需要代办会话继续运行。

## 6. 检查一次真实交付

打开这条 Issue 的执行记录，核对实际 runtime、**Context received** 中的工作区 Skill，以及 Agent 的交付。收据显示的是包的传递情况。Agent 是否按 Skill 工作，看作者是否选定了具体小块、博士生是否负责初稿和实质性返修、同行是否只参与核对和讨论、队长是否读过并交付了对应版本，以及文件和附件是否都在选定范围内。核对输出目录和模板。队长读渲染后的片段，检查它是否像给读者写的一节，公式和图表是否与论证衔接，有无露出的内部标签或路径。把编译检查和阅读、目视检查的结果分别报告，尚未执行的检查保留待办。检查 CLI 任务和回贴时可用 `multica issue runs "$ISSUE_ID" --output json` 和 `multica issue comment list "$ISSUE_ID" --output json`。 [Multica Skill 交付检查](https://multica.ai/docs/skills#check-skill-delivery-and-tool-calls)
