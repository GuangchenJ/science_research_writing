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

项目仓库中的 submodule、软链接或本地 agent 的 Skills 目录供本地工具发现。Multica 原生小队使用导入到工作区并挂载到 Agent 的版本。修改仓库后重新打包，并在已确认来源的同名工作区 Skill 上应用更新。

```bash
multica skill import --file dist/multica-paper-team.skill --on-conflict overwrite
```

归档导入的覆盖操作由该 Skill 的创建者执行。更新后核对工作区里的内容和 Agent 挂载。 [Multica Skills](https://multica.ai/docs/skills)

## 3. 按角色复用 Agent 和小队

队长、研究者、独立评阅者和事务助手可以使用任意名称。现有 Agent 的职责和运行时适合本项目时直接复用。每个角色挂载同一份 Skill，并在 Agent 指令中选用相应的简短说明。更新旧 Agent 时，把加载 Skill、交付范围和角色职责补齐，保留用户另行配置的要求。

| 角色 | 可复制到 Agent 的指令 |
| --- | --- |
| 队长 | 每次论文任务先加载 `multica-paper-team`。从当前 Issue 和 Project 取得研究路径与当轮目标。作者要求从头想论文时，先给出建议，把旧章节和实验计划作为参考。按这一篇的情况提出起笔建议。作者已经明确指定且材料足够时，直接起草那一块。和相关成员讨论可写的两个或三个起点，说明理由并推荐一个，交作者选择。队长拟论文的大体框架和当轮写法，亲自审读和润色选定的一小块。遇到必须由作者决定的问题，在原 Issue 用「需要作者决定」单独提问，写明选项、影响和建议。已知作者是哪个成员时，用原生 @ 提及通知。依赖决定的工作等明确答复再继续。根据小队名册的实际成员派工。作者要求合并已审阅的内容时再安排整稿组装。 |
| 研究者 | 每次论文任务先加载 `multica-paper-team`。调研、取得并阅读文献，记录全文、引文出处和缺件。用核对过的证据和指定模板起草本轮的一小块，在原 Issue 回报其版本。 |
| 独立评阅者 | 每次论文任务先加载 `multica-paper-team`。独立核对交接的小块及版本，检查推导、实验和引用的支撑。在原 Issue 返回具体修改和证据位置。 |
| 事务助手 | 每次论文任务先加载 `multica-paper-team`。负责指定的实验监看、批量整理或授权的文件传输，使用交接给你的环境和路径。交付保存位置及核对结果。 |

用能执行该角色任务的已连接运行时创建或选择 Agent。在 **Runtimes** 核对实际机器，确认它能读取研究资料和需要的模板，能写到本轮输出目录。不同机器上的路径可以不同。交接时使用接收方可访问的路径或已有共享文件。运行时变更后重新核对路径，避免把一台机器的绝对路径直接交给另一台。几个项目共用 Agent 时，按新任务需要选合适的既有 Agent 或运行时配置。

在工作区将 Skill 挂到相应 Agent，并在小队名册填写角色。下列命令使用从当前工作区查到的 UUID。

```bash
multica agent skills list "$AGENT_ID" --output json
multica agent skills add "$AGENT_ID" --skill-ids "$SKILL_ID"
multica squad member list "$SQUAD_ID"
```

如果需要创建 Agent 或小队，在界面设置或使用 `multica agent create --name ... --runtime-id ... --instructions ...`、`multica squad create --name ... --leader ...` 和 `multica squad member add ... --member-id ... --type agent --role ...`。核对实际角色和 Skill 挂载后再派工。 [Multica 运行时](https://multica.ai/docs/daemon-runtimes) · [Multica 小队](https://multica.ai/docs/squads)

## 4. 按项目配置首轮 Issue

Skill 和小队就绪后，打开用户选择的 Issue。已有 Project 可以保存共用设置。也可以直接在一条 Issue 填全本轮设置。只有要启动新任务时才创建 Issue。作者最新的设置优先，相对路径以该运行时上的研究目录为基准。

```text
研究目录 <执行机上的研究目录>
输出目录 <执行机上的用户指定目录，可选>
本地论文模板 <模板文件，或目录和入口，可选>
当前写作目标 <例如只做局部草稿，材料仍在整理>
本轮资料 <需要读取的文件、章节或资源>
本轮交付 <选定的一小块草稿和相关 Markdown 链接，或请小队给 2–3 个起笔方案>
本轮验收 <按内容填写。公式块可检查符号、公式叙述顺序、数学一致性和成品栏宽>
配套笔记 <沿用已有证据、推导、写作提纲或修订记录，可选>
拍板人 <已确认的 Multica 成员，可选>
```

未指定输出时沿用该项目已有的论文工作区，必要时使用研究目录下的 `outputs/paper-team/`。如果连资料可读性或输出权限都无法确认，把具体路径问题反馈在原 Issue，继续能完成的部分。输出目录和模板可以按项目或轮次更换。

作者还没选先写哪块时，把首轮交付写成「起笔方案和建议」，由队长组织讨论并询问作者。确定论文方向后，也要明确这一轮具体写哪一块。当前目标是分段起草时，交可讨论的小块并链接配套 Markdown。索引要能看出版本、作者是否审过、证据位置和待补项。后续 Agent 先读草稿和与它相关的 Markdown，再续写或修订。作者要求合稿时，从审过的版本和笔记核对正文、引用和附录。把 Issue 交给原生小队并设为 **Todo**，由队长开始处理。派工前核对实际描述和给成员的指令是否都只指向选定的小块。标题简称「阶段一」不改变交付范围。摘要、引言、全文骨架和整篇 PDF 不能合在一个分段任务里。现有 Issue 从最近已确认的内容继续，旧描述中要求交整稿的部分改为本轮的一小块。CLI 创建时可用 `multica issue create --project "$PROJECT_ID" --assignee-id "$SQUAD_ID" --status todo --title ... --description-stdin`，从标准输入传正文。

## 5. 让代办会话把作者决定带回来

当 OpenCode 受托启动和跟进时，保留本轮 Issue ID，跟到本轮交付、确切阻塞或需要作者决定。核对实际受派者。若本轮直接交给研究者或评阅者，仍由队长汇总会影响下一轮的选择。代办发现成员回贴里已有明确的待作者选择时，要转回当前对话。用下面的只读命令检查运行和最近评论。接手旧轮次时也查看仍未解决的作者问题。运行结束后再确认评论，避免错过最后一条提问。

```bash
multica issue runs "$ISSUE_ID" --active --output json
multica issue comment list "$ISSUE_ID" --since "$ROUND_STARTED_AT" --compact --output json
```

`ROUND_STARTED_AT` 是本轮开始前记录的 RFC 3339 时间。用 `--thread <comment-id>` 读完整对话，确认问题仍未回答。新版队长用「需要作者决定」或「Author decision needed」标记等待作者的问题。旧 Agent 以普通评论明确向作者提出的选择也要转达。用评论 ID 避免在轮询时重复弹出。

发现待决定的问题就转回当前 OpenCode 对话。支持交互式 `question` 时用它弹出这一个问题。否则在聊天里直接列出问题、各真实选项会改变什么、建议和来源 Issue，让用户当场回答。拍板以作者明确答复为准，可以来自原 Issue 的作者回复或当前交互会话。代办用作者账号回贴只能转述实际收到的决定。把建议保留为待确认，暂缓创建或启动依赖该决定的下一轮。已有记录写成「作者已选」但确认来源不清时，先把记录和真实选项拿给作者核对。队长可同时用 Multica 原生 @ 提及已确认的作者，让用户也能从收件箱看到提问。 [OpenCode Question](https://opencode.ai/docs/tools/#question) · [Multica 评论提及](https://multica.ai/docs/comments#mentions)

收到决定后，先核对原评论下是否已经有作者的答复。代办范围包含回填时，把用户的实际决定回复到同一条提问下，用提问评论 ID 做幂等键，避免重试发两次。回复后检查是否已排队让队长接续，可用 Issue 的回复路由。依赖决定的工作等答复后再安排。

```bash
multica issue comment add "$ISSUE_ID" --parent "$QUESTION_COMMENT_ID" \
  --content-stdin --idempotency-key "paper-decision-$QUESTION_COMMENT_ID" < "$REPLY_FILE"
```

`REPLY_FILE` 是在当轮输出目录中准备的作者答复。会话关闭后，通知依赖 Multica 的原生提及，OpenCode 转达需要代办会话继续运行。

## 6. 检查一次真实交付

打开这条 Issue 的执行记录，核对实际 runtime、**Context received** 中的工作区 Skill，以及 Agent 的交付。收据显示的是包的传递情况。Agent 是否按 Skill 工作，看作者是否先选定了具体小块，队长是否给了写法并参与润色，以及实际文件和附件是否都在这一小块范围内。也核对输出目录和指定模板。检查 CLI 任务和回贴时可用 `multica issue runs "$ISSUE_ID" --output json` 和 `multica issue comment list "$ISSUE_ID" --output json`。 [Multica Skill 交付检查](https://multica.ai/docs/skills#check-skill-delivery-and-tool-calls)
