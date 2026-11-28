# design-sources — RC.4 normative baseline

Sections retain original numbering; cross-section references refer to the matching files in this directory. SKILL.md routes execution; the normative requirements remain authoritative.

## 14. 参考依据与来源边界

以下为前期讨论采用的公开实践，供审查者了解设计来源；这些资料并非本规范的直接同义标准。本候选版整合了既有讨论。RC.4 重新核对 Fowler、Cookiecutter Data Science、PyPA、pyOpenSci 与 OpenAI Harness Engineering 的相关公开内容，其他历史来源未逐条复核，也未实测工具版本。

- Martin Fowler, Refactoring (2nd ed.): https://www.martinfowler.com/books/refactoring.html — 小步、行为保持的重构。
- pyOpenSci, Python Package Structure & Layout: https://www.pyopensci.org/python-package-guide/package-structure-code/python-package-structure.html — 默认布局与实际迁移成本。
- Cookiecutter Data Science, Opinions: https://cookiecutter-data-science.drivendata.org/opinions/ — 有明确设计倾向的数据工作流与可复现性。

- David Parnas, On the Criteria to Be Used in Decomposing Systems into Modules: https://doi.org/10.1145/361598.361623
- Greg Wilson et al., Good Enough Practices in Scientific Computing: https://doi.org/10.1371/journal.pcbi.1005510
- William Stafford Noble, A Quick Guide to Organizing Computational Biology Projects: https://doi.org/10.1371/journal.pcbi.1000424
- Sandve et al., Ten Simple Rules for Reproducible Computational Research: https://doi.org/10.1371/journal.pcbi.1003285
- Python Packaging User Guide, src vs flat layout: https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/
- Cookiecutter Data Science: https://cookiecutter-data-science.drivendata.org/
- Google Data Cards Playbook: https://sites.research.google/datacardsplaybook/
- DVC: https://dvc.org/doc/start
- Hugging Face Dataset Cards: https://huggingface.co/docs/hub/en/datasets-cards
- Hydra: https://hydra.cc/docs/tutorials/basic/running_your_app/working_directory/
- MLflow Tracking: https://mlflow.org/docs/latest/tracking/
- Sacred Observers: https://sacred.readthedocs.io/en/stable/observers.html
- Karpathy autoresearch: https://github.com/karpathy/autoresearch
- Karpathy, A Recipe for Training Neural Networks: https://karpathy.github.io/2019/04/25/recipe/
- Diátaxis: https://diataxis.fr/
- Michael Nygard, Documenting Architecture Decisions: https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
- pytest Good Integration Practices: https://docs.pytest.org/en/stable/explanation/goodpractices.html
- Google Testing Blog, Testing Pyramid: https://testing.googleblog.com/2015/04/just-say-no-to-more-end-to-end-tests.html
- NeurIPS Paper Checklist: https://neurips.cc/public/guides/PaperChecklist
- OpenAI Harness Engineering: https://openai.com/index/harness-engineering/
- Codex AGENTS.md: https://developers.openai.com/codex/guides/agents-md
- Anthropic Effective Harnesses: https://www.anthropic.com/research/effective-harnesses-for-long-running-agents
- Mitchell Hashimoto, My AI Adoption Journey: https://mitchellh.com/writing/my-ai-adoption-journey

具体目录名称、十二项规则、Run 信息模型及治理分层为我们综合经验制定的候选决策，必须接受真实项目反向审查。设计可以冻结为 Skill 开发基线，但尚未验证有效性时不得宣称已通过实际验收。


## 15. rc.2 修订记录与验证状态

依据 2026-11-28 的两份公开仓库静态审查及综合报告，吸收 F-01—F-07；F-08 落在配套协议及审查指令。保留 P01—P12 与九类职责模型，细化角色适用性、轻量运行记录、实际比较条件、对外交付边界、原生布局及多客户端治理。

- [autoresearch 固定快照](https://github.com/karpathy/autoresearch/tree/228791fb499afffb54b46200aca536f79142f117)
- [CS336 固定快照](https://github.com/stanford-cs336/assignment1-basics/tree/a158843b20107949f1a8d7df1b05cd33b9166712)

本轮仅依据用户提供的审查报告修订，未独立重新运行仓库、测试或迁移；报告指出的可达风险与已发生故障须区分。对专业算法或课程接口的修改不属于组织规范默认授权。尚未测量人的定位收益、迁移成本或长期治理效果，不晋级正式 V1.0。


## 16. rc.3 修订记录与验证状态

依据 SIREN_AUDIT_REPORT.md（2026-11-28），保留核心原则及原生布局兼容性；吸收 F-001—F-008 中的任务/时间作用域、语义路径核对、有限扫描、混合 Run/交接快照、恢复证据分层与基线限制。另补充文件密集项目的现行实现/历史快照职责识别，避免将“保持原路径”误读为不必评估内部组织成本。该补充是待验证设计，而非已经证明的 SIREN 缺陷。无真实迁移、重跑或长期治理证据，不晋级正式 V1.0。


## 17. rc.4 设计定稿与验收边界

本轮应用户明确提出的标准化/重建目标，调整 P03、P11 及 §5、§13 的执行方向：标准位置为默认目标，例外需依据，深度分类与实际迁移是独立能力；不取消风险控制。保留 rc.2/rc.3 的轻量记录、任务范围、外部交付及证据分层。新增 external/、archive/ 为按需标准位置，非强制目录。

定稿状态：适合作为 Skill V0.1 的实现基线。先开发与进行小型隔离测试，再在真实项目应用；不要求先手动重建 SIREN。三份设计文件是开发依据，最终 Skill 应将运行指令、按需参考、模板及确定性检查重新组织，不能直接把三份长文件作为每轮必读 prompt。

结构验收：适用职责均有明确位置；迁移范围自有资源全部归类或显式列为例外/阻塞/未知；实际使用入口、现行与历史边界、数据与结果访问可核对；重要内容与既有功能受保护；非标准布局的剩余原因可解释。存在关键未验证项时只能报告部分完成。真实收益、迁移安全性和持续治理仍待 Skill 实际测试。
