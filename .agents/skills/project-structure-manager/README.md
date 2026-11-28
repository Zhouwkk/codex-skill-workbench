# Project Structure Manager Skill V0.1.0

用于 Codex 的通用项目结构标准化 Skill。以 RC.4 作为设计基线，目标是建立统一、可预测的物理结构，而不是仅解释旧目录。适用于新项目、Clone 项目、混乱项目重建、持续维护、独立审查。不是自动删除或搬运文件的脚本，也不是训练/研究方法 Skill。

## 安装（macOS / Linux / SSH 服务器）
将完整 ZIP 上传到 Codex 实际运行的机器并解压到临时目录。确认已有同名 Skill 是否需要备份；不要覆盖既有安装。假定当前目录为解压所在目录：

```bash
mkdir -p ~/.agents/skills
if [ ! -e ~/.agents/skills/project-structure-manager ] && [ ! -L ~/.agents/skills/project-structure-manager ]; then
  cp -R project-structure-manager ~/.agents/skills/
else
  echo 'Skill already exists; review and back up before replacing.'
fi
```

也可按项目安装到项目根 `.agents/skills/project-structure-manager/`（仅在该项目需要时；全局安装更符合跨项目复用目标）。打开新的 Codex 会话；检查 Skill 列表或显式使用 `$project-structure-manager`。Python 3.9+ 用于辅助工具；不需 pip 安装。Git 可选。实际安装路径取决于客户端版本；此包没有修改任何服务器或用户全局配置。

## 使用
在目标项目中开启新 Codex 会话，选择一个简短指令：

- `$project-structure-manager 初始化这个新项目。`
- `$project-structure-manager 将这个 Clone 项目标准化。`
- `$project-structure-manager 重建当前项目的目录结构。`
- `$project-structure-manager 检查并维护当前项目结构。`
- `$project-structure-manager 只读审查当前项目。`

对正式 SIREN 项目，先使用重建模式让它设计目标结构及迁移方案。核对备份、外部资源、授权范围、具体目标路径与验证预算后，再批准执行。该模式必须规划实际物理重建，不能只加 README；未获授权、未知和阻塞项不算完成。旧规范与审查报告无需每次手动提供；如果希望复用已有审查报告，可指明其实际路径。新项目不建空壳目录。日常维护通过合并后的项目 AGENTS 约束和增量检查完成；不强制每次调用整个 Skill。

整理实验项目时，可以先要求“列出受影响的原启动命令、实际选用的 checkpoint、测试集版本和 split，再给迁移方案”。批准实施后，在可恢复副本中用原调用方式核对这些选择。缺少证据的历史版本保留为未知，相关候选文件原位保留。

## 工具与验证
`python3 -B scripts/inspect_project.py --help` 等可查看使用方法。四个只读检查工具 + 一个显式执行的可选运行记录工具，共用标准库模块 common.py。所有静态检查有覆盖边界，不能证明项目功能正确或语义合规。迁移校验需明确 JSON 文件级映射，使用 `--phase before` 将基线保存到项目外，再以 `--phase after --baseline ...` 比较；仅 move/preserve 计入每阶段默认 64 MiB 的哈希预算，超限返回未知。rewrite 单独做功能验证。不会自动搬迁。结构规则的 JSON 示例不是必须部署的配置。运行工具需明确授权，不能在审查中执行，详见 references/run-tool.md。

运行隔离工具测试：

```bash
python3 evals/test_tools.py
```

19 项隔离工具测试已通过。A01–A10 已在隔离临时项目中运行。重建后保住了原启动命令与历史结果；跨会话试验中，新测试与演示输出分别进入 `tests/` 和 `outputs/`。增量维护曾额外列出归档路径，修订后项目级安装复测通过。各用例结果、触发方式、跨会话对照和开销见[验收记录](evals/agent-cases.md)。真实项目的长期收益仍待验证。traceability.md 为需求追踪。工具不能跟随外部 symlink 或证明全部恢复、动态引用、脚本语义；不提供自动 Hooks/CI，也不自动捕获敏感日志或完整运行环境。运行记录工具不是 sandbox。目录标准为候选设计 V1.0-rc.4，Skill 版本 V0.1.0，尚非真实项目验证后的稳定版。

## 依据
RC.4 原规范及验证协议来自本次设计过程，按主题保留在 references 和 evals；官方 Skill 组织参考 https://developers.openai.com/api/docs/guides/tools-skills 、https://developers.openai.com/api/reference/cli 、https://developers.openai.com/blog/eval-skills 。
