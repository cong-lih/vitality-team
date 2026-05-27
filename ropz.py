import streamlit as st

# 页面配置（美化页面，设置标题和图标）
st.set_page_config(page_title="小蜜蜂战队阵容", page_icon="🐝", layout="wide")

# 大标题
st.title("🐝 Team Vitality 小蜜蜂战队 2026现役冠军阵容")
st.divider()

# 1. 战队基本信息
st.subheader("📋 战队核心信息")
basic_info = {
    "全称": "Team Vitality",
    "简称": "VIT",
    "外号": "小蜜蜂",
    "国家/基地": "法国 巴黎",
    "成立时间": "2013年10月",
    "全球排名(2026.5)": "第1名",
    "近期胜率": "74%",
    "历史地位": "CS历史首个双大满贯战队"
}
st.table(basic_info)
st.divider()

# 2. 你要的选手阵容表（和你给的完全一致）

st.subheader("⚔️ CS2 现役选手阵容")
players_data = {
    "选手ID": ["apEX", "ZywOo", "**ropz**", "mezii", "flameZ"],
    "国籍": ["法国", "法国", "爱沙尼亚", "英国", "以色列"],
    "位置": ["指挥/步枪", "主狙击", "自由人/步枪", "突破手/步枪", "补枪手/步枪"],
    "外号": ["豆豆", "载物、天选之子", "你的偶像、残局之神", "英国最后的天才", "火仔"],
    "核心特点": [
        "团队灵魂，经验丰富的老将，CS历史冠军数最多选手之一（26冠）",
        "世界第一狙击手，CS2第一人，30+MVP，多次HLTV年度TOP1",
        "**历史唯一三圈大满贯得主**，智商型选手，幽灵走位，1vN残局教科书",
        "全能型选手，枪法精准，战术执行力极强",
        "激进型突破手，反应极快，年轻有冲劲"
    ]
}

# 静态表格（和你之前用的st.table效果一样）
st.table(players_data)

# ✅ 可选：换成交互表格（可以排序、搜索、复制单元格内容，更实用）
# st.dataframe(players_data, use_container_width=True, height=280)

st.divider()
# 最简单写法
# 带参数的完整写法（推荐）
st.video(
    "抖音2026527-174196.mp4",
    start_time=0,       # 从第0秒开始播放
    loop=False,         # 不循环播放
    autoplay=False,     # 不自动播放
    muted=False,        # 不静音
    format="video/mp4"
)
st.image("IMG_20260511_222743.jpg", caption="ropz 三圈大满贯纪念")
# 3. 战队巅峰成就
st.subheader("🏆 历史巅峰成就")
st.markdown("""
- 🏅 **历史首个双大满贯战队**（2025+2026连续两季ESL大满贯，解锁100万美元金条大奖）
- 🏅 2025巴黎Major冠军（CSGO最后一届Major）
- 🏅 2025 IEM卡托维兹、BLAST里斯本冠军
- 🏅 2026 IEM克拉科夫、PGL纳波卡、IEM里约冠军
- 🏅 目前全球排名第一，建立CS2蜜蜂王朝
""")
