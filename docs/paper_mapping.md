# Paper Mapping — Agent4Edu → PyBeginner-Agent

## 核心对应关系

| Agent4Edu 概念 | PyBeginner 实现 |
|---|---|
| Learner Profile（学习者档案） | `LearnerProfile`：目标、每周时间、基础、偏好风格 |
| Memory Module（记忆模块） | `KnowledgeState`（掌握度/置信度/错误历史）+ `LearningEvent` 列表 |
| Action Module（行动模块） | TutorAgent（提示）/ EvaluatorAgent（代码评测）/ PlannerAgent（规划）/ ReporterAgent（报告） |
| Knowledge Concept Graph | Python 17 个概念的前置知识图（prerequisites 字段） |
| Personalized Learning Evaluation | 基于 delta 规则的 mastery 更新 + 自适应学习计划调整 |

## 项目创新点

1. **从模拟学员回应 → 真实学员辅导**：系统直接与真实初学者交互，而非用模拟数据测试
2. **从静态课程推荐 → 封闭循环练习诊断**：每次代码提交都触发弱点诊断和计划更新
3. **从被动问答 → 主动学习计划调整**：系统根据掌握度主动重排学习顺序，弱点先行补强
4. **代码执行安全沙箱**：轻量 subprocess 沙箱，适合本地 MVP 演示
5. **确定性诊断优先**：先用规则引擎诊断，LLM 作为可选增强层，离线可用
