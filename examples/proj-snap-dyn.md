# proj-snap-dyn 论文小队示例

先按[通用 Multica 设置](../MULTICA_SETUP.md)导入 Skill 并选择小队。以下内容只在运行这个 demo 时填入当前 Project 和 Issue。OpenCode 是本例选用的运行工具，选择能读到项目资料和模板、能写入指定目录的执行机。

## Project 设置

- 研究目录填写所选运行时实际能访问的 `proj-snap-dyn` checkout。
- 作者指定输出目录时使用该目录。本例可以把 `outputs/paper-team/` 相对研究目录填写。
- 作者提供投稿模板时记录其路径和入口。项目现有的 LaTeX 研究笔记可以作为推导和实验的来源。

如果作者希望直接起草，可以从 Method 的一个段落开始，例如先定义两种更新时序，并说明比较时哪些条件保持一致。以现有推导确认后的定义和条件为准。

## 首条 Issue 示例

标题可用「这篇论文值得回答什么问题」。

> 先从目标会议读者的角度想这篇稿子应该回答什么。给我一个暂定问题，解释它为什么值得回答，再建议从哪一小块入手。已有章节、实验和图是参考。用它们判断什么能支撑你的建议，以及缺什么证据。把详细证据盘点和暂定框架存到输出目录。后续按我选定的一小块起草和修订。
>
> 首轮从这些材料开始：
>
> - `docs/latex_notes/chapters/appendix_contribution_memo/01_supported_contributions.tex` 第 61–113 行。
> - `docs/latex_notes/chapters/appendix_contribution_memo/02_result_dependent_contributions.tex` 第 1–88 行。
> - 需要核对已有实验时，查 `docs/game_dyn_infer/63_icml2027_mechanism_figures_guide.md` 第 20–50 行。
