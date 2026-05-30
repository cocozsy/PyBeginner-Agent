# PyBeginner-Agent

本地优先的 Python 初学者个性化学习辅助系统，基于 Agent4Edu 风格的封闭学习循环设计。

## 快速启动

```bash
# 1. 创建并激活虚拟环境
python3 -m venv .venv
source .venv/bin/activate

# 2. 安装依赖
pip install streamlit pydantic pytest python-dotenv

# 3. 运行 Streamlit 应用
streamlit run app.py
```

## 运行测试

```bash
pytest
```

## 架构概览

```
核心循环：诊断 → 规划 → 推荐 → 练习 → 评估 → 诊断弱点 → 更新计划 → 报告
```

### 模块说明

| 模块 | 说明 |
|------|------|
| `models/` | Pydantic 数据模型：learner、exercise、event、report |
| `core/mastery.py` | 掌握度更新逻辑（clamp、delta 规则） |
| `core/diagnosis.py` | 基于错误类型的概念弱点诊断 |
| `core/planner.py` | 个性化 7/14 天学习计划生成 |
| `tools/code_runner.py` | 安全沙箱代码执行（subprocess + timeout） |
| `services/evaluation_service.py` | 代码评测：公开测试 + 隐藏测试 + 弱点映射 |
| `services/report_service.py` | 学习报告生成 |
| `data/seed_*.py` | 种子数据：17 个概念、15 道练习、20 个资源 |
| `app.py` | Streamlit 应用入口 |

## 论文映射（Agent4Edu）

见 `docs/paper_mapping.md`

## Demo 脚本

见 `docs/demo_script.md`
