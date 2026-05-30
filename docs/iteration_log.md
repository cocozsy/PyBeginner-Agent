# Iteration Log

## 2026-05-29 — v0.1.0 初始实现

### 完成内容
- 项目结构按 skill 文档规范搭建
- 数据模型：Concept, LearnerProfile, KnowledgeState, Exercise, LearningEvent, LearningReport, LearningPlan
- 种子数据：17 概念、15 练习题（5 大概念各 3 题）、20 个资源
- 核心逻辑：mastery 更新规则、诊断规则、规划算法
- 工具：code_runner（subprocess + timeout + 危险操作检测）
- 服务：evaluation_service、report_service
- Streamlit UI：8 个页面/标签（onboarding、diagnostic、plan、resources、exercise、report、debug）
- 测试：37 个测试全部通过

### 测试覆盖
- test_mastery.py: 9 tests ✅
- test_diagnosis.py: 5 tests ✅
- test_planner.py: 5 tests ✅
- test_code_runner.py: 7 tests ✅
- test_evaluation_service.py: 6 tests ✅
- test_report_service.py: 5 tests ✅

### 已知局限
- 无持久化（页面刷新后状态丢失，Milestone 2+可加 SQLite）
- code_runner 为演示级沙箱，非生产级隔离
- LLM 集成预留接口但未实现（Milestone 4）

### 下一步迭代建议
1. 加入 SQLite 持久化（SQLModel）
2. 增加更多练习题（目标 15 题以上）
3. 接入 LLM 做自然语言解释和报告润色
4. 增加模拟学员评估指标
