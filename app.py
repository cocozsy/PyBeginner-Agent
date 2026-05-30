"""PyBeginner-Agent — Streamlit Demo App"""
from __future__ import annotations
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

import streamlit as st
from pybeginner.models.learner import LearnerProfile, KnowledgeState
from pybeginner.data.seed_concepts import CONCEPTS, CONCEPT_MAP
from pybeginner.data.seed_exercises import EXERCISES, EXERCISE_MAP
from pybeginner.data.seed_resources import RESOURCES, RESOURCE_MAP
from pybeginner.core.mastery import update_mastery_correct, update_mastery_wrong, update_mastery_diagnostic_correct, update_mastery_diagnostic_wrong, is_weak
from pybeginner.core.planner import build_plan
from pybeginner.services.evaluation_service import evaluate
from pybeginner.services.report_service import generate_report
import uuid

st.set_page_config(page_title="PyBeginner Agent", page_icon="🐍", layout="wide")

# ── Session state initialization ──────────────────────────────────────────────
def _init():
    defaults = {
        "page": "onboarding",
        "learner_id": str(uuid.uuid4()),
        "profile": None,
        "states": {},          # concept_id -> KnowledgeState
        "plan": None,
        "session_concepts": [],
        "failed_exercises": [],
        "current_exercise_id": None,
        "hint_level": 0,
        "events": [],
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

_init()


def _get_state(concept_id: str) -> KnowledgeState:
    if concept_id not in st.session_state.states:
        st.session_state.states[concept_id] = KnowledgeState(
            learner_id=st.session_state.learner_id,
            concept_id=concept_id,
        )
    return st.session_state.states[concept_id]


# ── Navigation ─────────────────────────────────────────────────────────────────
def nav(page: str):
    st.session_state.page = page
    st.rerun()


# ── Pages ──────────────────────────────────────────────────────────────────────

def page_onboarding():
    st.title("🐍 PyBeginner Agent — 欢迎")
    st.markdown("本工具帮助你从零开始学习 Python，根据你的情况制定专属学习计划。")
    st.divider()

    with st.form("onboarding_form"):
        name = st.text_input("你叫什么名字？（可选）")
        goal = st.text_area("你学习 Python 的目标是什么？", placeholder="例如：想用 Python 做数据分析")
        weekly_minutes = st.slider("每周能投入多少分钟学习？", 30, 600, 120, step=30)
        prior_experience = st.selectbox("你的 Python 基础如何？", ["none（零基础）", "beginner（了解一点）", "intermediate（有一些经验）"])
        preferred_style = st.selectbox("你偏好哪种学习方式？", ["practice（多做练习）", "reading（多读文档）", "mixed（混合）"])
        submitted = st.form_submit_button("开始学习 →", type="primary")

    if submitted:
        if not goal.strip():
            st.error("请填写学习目标")
            return
        st.session_state.profile = LearnerProfile(
            learner_id=st.session_state.learner_id,
            name=name or None,
            goal=goal,
            weekly_minutes=weekly_minutes,
            prior_experience=prior_experience.split("（")[0],
            preferred_style=preferred_style.split("（")[0],
        )
        nav("diagnostic")


def page_diagnostic():
    st.title("📋 入门诊断测验")
    st.markdown("回答以下问题，帮助系统了解你当前的知识水平。")
    st.divider()

    questions = [
        {"concept": "variables", "q": "以下哪个是合法的 Python 变量名？", "options": ["1name", "my_name", "my-name", "class"], "answer": 1},
        {"concept": "conditionals", "q": "Python 中 if 语句块的缩进是几个空格（推荐）？", "options": ["2", "4", "8", "随意"], "answer": 1},
        {"concept": "loops_for", "q": "range(3) 生成哪些数字？", "options": ["1,2,3", "0,1,2", "0,1,2,3", "1,2"], "answer": 1},
        {"concept": "lists", "q": "访问列表 lst=[10,20,30] 的第一个元素用？", "options": ["lst[1]", "lst[0]", "lst[-1]", "lst.first()"], "answer": 1},
        {"concept": "functions", "q": "定义函数用哪个关键字？", "options": ["function", "func", "def", "define"], "answer": 2},
    ]

    if "diag_answers" not in st.session_state:
        st.session_state.diag_answers = [None] * len(questions)

    with st.form("diagnostic_form"):
        for i, q in enumerate(questions):
            st.subheader(f"题目 {i+1}")
            choice = st.radio(q["q"], q["options"], key=f"diag_{i}", index=None)
            st.session_state.diag_answers[i] = choice
        submitted = st.form_submit_button("提交答案 →", type="primary")

    if submitted:
        for i, q in enumerate(questions):
            cid = q["concept"]
            chosen = st.session_state.diag_answers[i]
            correct = chosen == q["options"][q["answer"]]
            state = _get_state(cid)
            if correct:
                st.session_state.states[cid] = update_mastery_diagnostic_correct(state)
            else:
                st.session_state.states[cid] = update_mastery_diagnostic_wrong(state)

        # Build plan after diagnostic
        profile: LearnerProfile = st.session_state.profile
        plan = build_plan(profile, st.session_state.states, num_days=7)
        st.session_state.plan = plan
        nav("dashboard")


def page_dashboard():
    profile: LearnerProfile = st.session_state.profile
    st.title(f"📊 学习看板 — 你好，{profile.name or '同学'}！")

    col1, col2, col3 = st.columns(3)
    total = len(CONCEPTS)
    mastered = sum(1 for c in CONCEPTS if not is_weak(_get_state(c.id)))
    weak = sum(1 for c in CONCEPTS if is_weak(_get_state(c.id)) and _get_state(c.id).evidence_count > 0)
    col1.metric("已掌握知识点", mastered)
    col2.metric("薄弱知识点", weak)
    col3.metric("总知识点", total)

    st.divider()
    tab1, tab2, tab3, tab4 = st.tabs(["📅 今日计划", "📚 推荐资源", "✍️ 练习", "📝 学习报告"])

    with tab1:
        page_plan()
    with tab2:
        page_resources()
    with tab3:
        page_exercise()
    with tab4:
        page_report()


def page_plan():
    plan = st.session_state.plan
    if not plan:
        st.info("尚未生成学习计划，请先完成诊断测验。")
        return

    st.subheader("🗓️ 7 天学习计划")
    st.caption(plan.rationale)
    if plan.risk_notes:
        for note in plan.risk_notes:
            st.warning(note)

    for day in plan.days:
        with st.expander(f"第 {day.day} 天 — {', '.join(CONCEPT_MAP[c].name if c in CONCEPT_MAP else c for c in day.concept_ids)} （{day.estimated_minutes} 分钟）"):
            for act in day.activities:
                st.markdown(f"- {act}")


def page_resources():
    st.subheader("📚 推荐学习资源")

    # Find weak concepts for targeted recommendations
    weak_concepts = [c.id for c in CONCEPTS if is_weak(_get_state(c.id))]
    target = weak_concepts or [c.id for c in CONCEPTS[:5]]

    shown = []
    for r in RESOURCES:
        overlap = set(r.concept_ids) & set(target)
        if overlap:
            shown.append((len(overlap), r))
    shown.sort(key=lambda x: -x[0])

    if not shown:
        shown = [(0, r) for r in RESOURCES[:5]]

    for _, r in shown[:8]:
        with st.expander(f"{'🔴' if any(c in weak_concepts for c in r.concept_ids) else '🟢'} [{r.type.upper()}] {r.title} — {r.provider}"):
            st.markdown(f"**相关知识点：** {', '.join(CONCEPT_MAP[c].name if c in CONCEPT_MAP else c for c in r.concept_ids)}")
            st.markdown(f"**难度：** {'⭐' * r.difficulty}")
            st.markdown(f"**备注：** {r.notes}")
            st.markdown(f"[点击访问]({r.url})")


def page_exercise():
    st.subheader("✍️ 练习题")

    # Filter exercises by weak or plan concepts
    plan = st.session_state.plan
    plan_concepts = set(c for d in plan.days for c in d.concept_ids) if plan else set()
    relevant = [e for e in EXERCISES if any(c in plan_concepts for c in e.concept_ids)] or EXERCISES

    # Exercise selector
    ex_options = {f"[难度{e.difficulty}] {e.title}": e.id for e in relevant}
    selected_title = st.selectbox("选择练习题", list(ex_options.keys()))
    selected_id = ex_options[selected_title]

    if st.session_state.current_exercise_id != selected_id:
        st.session_state.current_exercise_id = selected_id
        st.session_state.hint_level = 0

    ex = EXERCISE_MAP[selected_id]
    st.markdown(f"**题目描述：** {ex.prompt}")

    # Show current hint
    if st.session_state.hint_level > 0 and ex.hints:
        level = min(st.session_state.hint_level, len(ex.hints)) - 1
        st.info(f"💡 提示 {level+1}/{len(ex.hints)}：{ex.hints[level]}")

    st.markdown("**在这里写你的 Python 代码：**")
    try:
        from streamlit_ace import st_ace
        code = st_ace(
            value=ex.starter_code,
            language="python",
            theme="monokai",
            font_size=14,
            tab_size=4,
            show_gutter=True,
            show_print_margin=False,
            wrap=False,
            auto_update=True,
            height=250,
            key=f"ace_{selected_id}",
        )
    except ImportError:
        code = st.text_area("", value=ex.starter_code, height=200, key=f"code_{selected_id}")

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("🚀 提交代码", type="primary"):
            result = evaluate(ex, code, st.session_state.hint_level)
            st.session_state.hint_level = result.next_hint_level

            # Track session
            if selected_id not in st.session_state.session_concepts:
                st.session_state.session_concepts.extend(ex.concept_ids)

            # Update mastery
            used_hint = st.session_state.hint_level > 0
            for cid in ex.concept_ids:
                state = _get_state(cid)
                if result.passed:
                    st.session_state.states[cid] = update_mastery_correct(state, used_hint)
                else:
                    st.session_state.states[cid] = update_mastery_wrong(state, result.error_type)

            if not result.passed and selected_id not in st.session_state.failed_exercises:
                st.session_state.failed_exercises.append(selected_id)
            elif result.passed and selected_id in st.session_state.failed_exercises:
                st.session_state.failed_exercises.remove(selected_id)

            if result.passed:
                st.success(f"✅ {result.feedback}  得分：{result.score:.0%}")
            else:
                st.error(f"❌ {result.feedback}")
                if result.stdout:
                    st.code(result.stdout, language="text")
                if result.stderr:
                    st.code(result.stderr, language="text")

            if result.public_test_results:
                with st.expander("测试结果详情"):
                    for r in result.public_test_results:
                        icon = "✅" if r["passed"] else "❌"
                        st.markdown(f"{icon} 测试 {r['index']+1}")

    with col2:
        if st.button("💡 获取提示"):
            if ex.hints and st.session_state.hint_level < len(ex.hints):
                st.session_state.hint_level += 1
                st.rerun()
            else:
                st.info("没有更多提示了。")


def page_report():
    st.subheader("📝 本次学习报告")

    session_concepts = list(set(st.session_state.session_concepts))
    if not session_concepts:
        st.info("完成至少一道练习题后，报告将在这里生成。")
        return

    if st.button("生成学习报告", type="primary"):
        report = generate_report(
            learner_id=st.session_state.learner_id,
            session_concept_ids=session_concepts,
            states=st.session_state.states,
            failed_exercise_ids=st.session_state.failed_exercises,
        )

        st.markdown("### 📌 本次学习内容")
        st.write("、".join(CONCEPT_MAP[c].name if c in CONCEPT_MAP else c for c in report.session_concepts))

        st.markdown("### ✅ 已掌握知识点")
        if report.mastered_concepts:
            st.success("、".join(CONCEPT_MAP[c].name if c in CONCEPT_MAP else c for c in report.mastered_concepts))
        else:
            st.info("继续努力，还没有完全掌握的知识点。")

        st.markdown("### ⚠️ 薄弱知识点")
        if report.weak_concepts:
            st.warning("、".join(CONCEPT_MAP[c].name if c in CONCEPT_MAP else c for c in report.weak_concepts))
        else:
            st.success("没有明显薄弱点，表现很好！")

        if report.error_patterns:
            st.markdown("### 🔍 错误模式")
            for p in report.error_patterns:
                st.markdown(f"- `{p}`")

        st.markdown("### 🎯 下一步计划")
        for step in report.next_steps:
            st.markdown(f"- {step}")

        if report.recommended_resources:
            st.markdown("### 📚 推荐资源")
            for rid in report.recommended_resources:
                r = RESOURCE_MAP.get(rid)
                if r:
                    st.markdown(f"- [{r.title}]({r.url}) — {r.provider}")

        if report.review_exercises:
            st.markdown("### 🔁 需要复习的题目")
            for eid in report.review_exercises:
                ex = EXERCISE_MAP.get(eid)
                if ex:
                    st.markdown(f"- {ex.title}")


# ── Debug / State Viewer ───────────────────────────────────────────────────────
def page_debug():
    st.title("🔧 调试 / 状态查看器")
    st.json({
        "page": st.session_state.page,
        "learner_id": st.session_state.learner_id,
        "profile": st.session_state.profile.model_dump() if st.session_state.profile else None,
        "states": {k: v.model_dump() for k, v in st.session_state.states.items()},
        "session_concepts": st.session_state.session_concepts,
        "failed_exercises": st.session_state.failed_exercises,
        "hint_level": st.session_state.hint_level,
    })
    if st.button("重置所有状态"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()


# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("🐍 PyBeginner")
    st.divider()
    if st.button("🏠 首页 / 重新注册"):
        nav("onboarding")
    if st.session_state.profile:
        if st.button("📋 诊断测验"):
            nav("diagnostic")
        if st.button("📊 学习看板"):
            nav("dashboard")
    st.divider()
    if st.button("🔧 调试视图"):
        nav("debug")
    st.caption("PyBeginner-Agent v0.1 | 本地演示版")


# ── Router ─────────────────────────────────────────────────────────────────────
page = st.session_state.page
if page == "onboarding":
    page_onboarding()
elif page == "diagnostic":
    if st.session_state.profile is None:
        nav("onboarding")
    else:
        page_diagnostic()
elif page == "dashboard":
    if st.session_state.profile is None:
        nav("onboarding")
    else:
        page_dashboard()
elif page == "debug":
    page_debug()
else:
    nav("onboarding")
