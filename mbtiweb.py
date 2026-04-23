import streamlit as st

# 定义MBTI类型对应的昵称
mbti_nicknames = {
    'INTJ': '紫老头\n老紫薯',
    'ENTJ': '大头姐\n大老板\n卷王',
    'INTP': '瓶子姐\n哲学家\n温暖机器',
    'ENFP': '快乐小狗\n竞选者',
    'INFJ': '绿老头\n抹茶老头',
    'ENFJ': '大剑哥\n班主任',
    'INFP': '小蝴蝶\n治愈者',
    'ISTJ': '蓝老头\n机器人\n公务员',
    'ESTJ': '尺子姐\n总经理\n执行官',
    'ISFJ': '小护士',
    'ESFJ': '蛋糕哥\n伞哥\n男妈妈管家',
    'ISTP': '电钻哥\n酷哥\n酷姐',
    'ESTP': '墨镜哥\n显眼包\n挑战者',
    'ISFP': '小画家\n艺术家',
    'ESFP': '锤子姐\n开心果\n小太阳'
}

# 页面标题
st.title("MBTI性格测试")

# 测试问题
questions = [
    {
        "title": "你的能量类型是",
        "options": [
            "A. 喜欢社交，精力来源于与人互动，更倾向于外部世界。",
            "B. 喜欢独处，精力来源于自己内心世界，更关注内部思考。"
        ],
        "values": ["I", "E"]
    },
    {
        "title": "你获取信息方式是",
        "options": [
            "A. 关注具体事实，偏好现实和细节，喜欢用五感体验世界。",
            "B. 关注抽象概念，偏好未来和可能性，喜欢通过直觉理解世界。"
        ],
        "values": ["N", "S"]
    },
    {
        "title": "你的决策方式是",
        "options": [
            "A. 注重逻辑分析，做决定时讲求客观公正，更关注事实。",
            "B. 注重情感共鸣，做决定时考虑人际关系，更关注个人价值观。"
        ],
        "values": ["T", "F"]
    },
    {
        "title": "你的生活方式是",
        "options": [
            "A. 喜欢计划和组织，更倾向于结构化的生活。",
            "B. 喜欢灵活和自由，更倾向于随意的生活。"
        ],
        "values": ["J", "P"]
    }
]

# 收集用户选择
mbti = []
for i, q in enumerate(questions):
    st.subheader(q["title"])
    choice = st.radio("", q["options"], key=i)
    if choice.startswith("A"):
        mbti.append(q["values"][0])
    else:
        mbti.append(q["values"][1])

# 生成结果
if st.button("查看结果"):
    mbti_type = "".join(mbti)
    st.success(f"你的MBTI类型是：{mbti_type}")
    if mbti_type in mbti_nicknames:
        st.info(f"你的昵称是：{mbti_nicknames[mbti_type]}")
    else:
        st.info("暂无该类型的昵称")