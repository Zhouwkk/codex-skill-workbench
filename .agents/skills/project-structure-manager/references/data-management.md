# data-management — RC.4 normative baseline

Sections retain original numbering; cross-section references refer to the matching files in this directory. SKILL.md routes execution; the normative requirements remain authoritative.

## 8. data/：输入数据管理

适用于实际存在的数据资源。项目可以使用外部数据存储，不要求复制数据本体。

```
data/
├── README.md           # 导航与语义说明（必要时）
├── manifest.yaml       # 多数据集/版本时可选，或复用既有管理系统
├── raw/                # 原始数据
├── external/           # 独立外部资源（可选，可合入 raw）
├── interim/            # 中间数据（可选）
├── processed/         # 可复用任务输入
├── schemas/           # 结构与校验定义（可选）
└── samples/           # 合法、脱敏的小样例（可选）
```

MUST（适用时）：
- 重要数据能够定位，来源与用途明确；记录版本或快照标识，无法确认的标为未知。
- 关键字段、类型、单位、标签、数据划分等语义可获取；检查重要使用限制、许可及隐私要求。
- 原始数据原则上保持不变；处理后的数据和生成证据可追溯到处理代码、配置和上游数据。
- 重要运行记录实际使用的数据版本；不能将当前默认数据版本当作历史事实。
- 数据本体与逻辑标识可分离；单工作区使用稳定可定位的本地路径即可，有跨设备需求时再引入存储根配置。临时运行环境中的重要数据必须有持久化策略。
- 缓存、分片、tokenizer 或其他衍生输入被复用时，按结果解释和恢复所需记录实际组成、版本、来源与复用边界；仅当文件存在不代表输入完整或版本正确。未知项标 UNKNOWN。优先复用已有版本标识，不要求为每次运行重扫或复制全部数据。

SHOULD：按需保留统计、校验值、处理入口、外部资源获取方式及数据质量说明。数据处理代码归核心实现，执行入口归脚本/CLI，参数归配置，测试 fixture 归测试体系。由运行生成、后续成为输入的文件应通过源 Run ID、产物 URI/版本建立关联。

Manifest 示例字段（按需）：dataset_id、source、revision、format、splits、location、schema、derived_from、preparation、checksum、license。采用 DVC、HF Revision 或现有数据注册机制时，优先复用其权威记录。敏感数据、超大文件不得未经确认提交 Git；不要下载真实数据只为完成结构审查。
