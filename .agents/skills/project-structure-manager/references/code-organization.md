# code-organization — RC.4 normative baseline

Sections retain original numbering; cross-section references refer to the matching files in this directory. SKILL.md routes execution; the normative requirements remain authoritative.

## 7. 核心实现、执行入口、配置和环境

| 职责 | 默认位置 | 规则 |
| --- | --- | --- |
| 可复用功能 | src/；原生代码包仅作为有依据的例外 | 按功能和模块边界组织；避免 final、new、fixed 等无意义副本 |
| 执行与编排 | scripts/；原生 CLI、Makefile、npm scripts 等可直接承担入口 | 提供稳定入口；复杂业务逻辑不重复实现于包装脚本 |
| 可调参数 | configs/ 或有明确契约的现有配置体系 | 仅配置化有实际变化需求的参数，明确覆盖优先级 |
| 构建与依赖 | 生态指定位置 | 使用实际依赖声明和锁定机制；不强制统一工具 |
| 部署及凭证 | 环境变量、Secret Manager、原生机制 | 文档只描述变量名和配置方式，不记录秘密值 |
| 运行参数记录 | 对应 Run、批次记录加单次覆盖，或等价平台 | 记录或可恢复地引用真实生效的参数，过滤敏感信息 |

SHOULD：默认配置 → 任务/实验配置 → 显式覆盖；以真实框架优先级为准。复杂配置可按模型、数据、方法、实验因素组合，不为简单参数创建层层子目录。

可重复任务的启动指令与历史实际指令不同：前者由稳定入口提供，后者由运行记录保留。临时调试命令无长期价值时不必持久化。代码版本由 Git 等维护；具有真实语义的 API 版本、算法对比实现不视为冗余。

避免将特定设备的绝对路径写死到可移植核心逻辑中。允许通过明确配置提供外部绝对路径，并区分其适用环境。
