# governance — RC.4 normative baseline

Sections retain original numbering; cross-section references refer to the matching files in this directory. SKILL.md routes execution; the normative requirements remain authoritative.

## 12. AGENTS.md、Skill 与自动化治理

四种机制分工：

| 层级 | 职责 |
| --- | --- |
| Global AGENTS.md | 用户级跨项目原则（如已有则谨慎合并） |
| Project AGENTS.md | 实际目录映射、特殊规则、真实验证命令 |
| Project Structure Manager Skill（下一阶段开发） | Initialize / Standardize / Reconstruct / Maintain / Audit |
| Validator / Hooks / CI（按需） | 可确定性验证、反馈或阻止违规变更 |

AGENTS.md SHOULD 简洁，提供必要约束和知识入口，不复制本规范全部内容；项目级内容应与实际结构匹配。可按需要使用嵌套规则，先核查实际客户端支持及加载范围。常见 Codex 用户级路径为 $CODEX_HOME/AGENTS.md（通常 ~/.codex/AGENTS.md）；Skill 路径与 Hooks 支持应以实际安装版本及官方文档为准。本候选规范不要求修改用户全局配置。

治理入口不强制采用 `AGENTS.md` 文件名：README 或任务入口可以显式加载任务规约，需明确其维护者、加载时机、生效范围和约束对象。项目级规则与任务级规约可同时存在；不同客户端的实际加载方式须核实，不复制独立的权威文本。循环或无人值守任务开始前，应在已有授权中确认工作区、可修改范围、累计资源预算、停止条件和必要回退边界。

建议写入 Agent 的行为原则：先了解项目目标、标准目录及必要例外；新文件先判断持久化必要性和标准归属；优先更新已有权威文件；保护用户修改和历史结果；重要任务使用稳定入口；修改影响导航时同步更新；执行必要验证并报告未知/失败。

Validator SHOULD 默认只读，区分确定性错误、疑似问题和未知；文件名仅作启发式信号，不作为删除依据。可检查失效本地链接、项目明确约定的产物位置、运行元信息、版本库中敏感文件及大型文件风险、疑似重复文件。路径存在性不能证明语义正确：对重要命令结合文档版本、实际工作目录、相对配置、入口身份及消费者核对。自动检查只能报告有确定证据的错误，复杂语义、职责、研究结论及文档真实性由人或 Agent 审查。

按需从手动/任务结束检查开始，再考虑 Hooks、pre-commit、CI；不要每次工具调用都全量扫描。Hooks 不是完整安全边界。重复问题优先消除其根因：局部规则、工具、导航或权限，而非持续增加长 Prompt。

## Implementation integration (V0.1)
After Initialize or Reconstruct, merge actual project layout and exceptions into existing AGENTS (or verified equivalent). For ongoing development, give later sessions concrete destinations for new work (e.g. regression tests under `tests/` and retained command output under `outputs/`), respecting existing project conventions. A documented placement rule needs no empty directory. Add a concrete incrementally scoped check command referencing the installed validator path or an explicitly authorized project-local copy of the validator and common.py; confirm command paths exist. Use `assets/policy.example.json` only if machine-readable project constraints provide a benefit. The sample is not a default policy. For ordinary changes, rely on AGENTS and relevant incremental checks, not the full Skill. Global AGENTS changes are optional and require authorization; provide the suggested short rule if desired. No automatic hooks/CI installation in V0.1.
