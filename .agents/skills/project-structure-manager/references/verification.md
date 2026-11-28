# verification — RC.4 normative baseline

Sections retain original numbering; cross-section references refer to the matching files in this directory. SKILL.md routes execution; the normative requirements remain authoritative.

## 11. tests/：验证机制

MUST：存在代码修改时，采用与风险相称的实际验证，并如实记录执行或未执行状态。SHOULD：优先低成本、快速、隔离的检查，然后再进行完整运行。

```
tests/
├── unit/
├── integration/
├── smoke/
├── e2e/
├── regression/
├── fixtures/
└── structure/
```

上述是候选分类而非必选目录。冒烟、回归与单元/集成测试可重叠，允许使用测试框架 markers 或原生布局。测试数据不污染正式数据。重要评估算法归核心实现，评估配置归配置系统，运行证据归 outputs，研究有效性分析归 reports；不将完整科研实验当作必须每次执行的软件测试。

验证维度：结构、功能、数据、流程、性能、研究有效性。对于训练任务，可按风险检查数据及泄漏、模型输入输出和 Loss、梯度与参数更新、小规模过拟合/试运行、Checkpoint 恢复和正式训练。科研有效性关注公平基线、变量控制、随机性及统计可靠性、计算预算和结论证据；此规范不代替专业实验设计。对涉及固定评估或固定预算的比较，核查可调参数是否传入评估并改变有效覆盖、计时边界或指标定义；必要时记录实际比较协议，不能只依据函数名或文档宣称公平。

Agent 不得以删除测试、无依据放宽断言、虚报通过等方式掩盖问题。普通测试结果保留在终端/CI 即可，重要验证证据进入权威运行记录；不为每次测试生成 Markdown 总结。高成本任务和外部调用须遵守授权预算。
