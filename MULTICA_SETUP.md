# 在 Multica 配置可复用的论文小队

导入一次 `multica-paper-team`，就可以在同一个工作区把它挂到不同项目的小队和 Agent。Skill 提供论文协作方法。研究材料、输出目录、模板和每轮任务从当前 Project 或 Issue 取得。根据论文类型、作者本轮目标和现有材料，选择一个能推进稿件的片段。可以从方法、理论、结果、图或框架开始。作者要求合并已审阅的内容时再组装整稿。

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
| 队长 | 每次论文任务先加载 `multica-paper-team`。从当前 Issue 和 Project 取得研究路径与当轮目标。作者要求从头想论文时，先给出建议，把旧章节和实验计划作为参考。按这一篇的情况选择第一块。有明确指定且材料足够时，直接起草那一块。每轮只安排和交付一小块，交完等作者反馈。根据小队名册的实际成员派工。作者要求合并已审阅的内容时再安排整稿组装。 |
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
本轮资料 <需要读取的文件、章节或资源>
本轮交付 <一小块，例如一段推导、一张图和图注、一小节附录>
```

未指定输出时沿用该项目已有的论文工作区，必要时使用研究目录下的 `outputs/paper-team/`。如果连资料可读性或输出权限都无法确认，把具体路径问题反馈在原 Issue，继续能完成的部分。输出目录和模板可以按项目或轮次更换。

把 Issue 交给原生小队并设为 **Todo**，由队长开始处理。现有 Issue 从最近已确认的内容继续，旧描述中要求交整稿的部分改为本轮的一小块。CLI 创建时可用 `multica issue create --project "$PROJECT_ID" --assignee-id "$SQUAD_ID" --status todo --title ... --description-stdin`，从标准输入传正文。

## 5. 检查一次真实交付

打开这条 Issue 的执行记录，核对实际 runtime、**Context received** 中的工作区 Skill，以及 Agent 的交付。收据显示的是包的传递情况。Agent 是否按 Skill 工作，看当轮产物是否写进指定目录、是否使用指定模板、是否只交约定的一小块。检查 CLI 任务和回贴时可用 `multica issue runs "$ISSUE_ID" --output json` 和 `multica issue comment list "$ISSUE_ID" --output json`。 [Multica Skill 交付检查](https://multica.ai/docs/skills#check-skill-delivery-and-tool-calls)
