import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei", "Noto Sans SC", "sans-serif"]
plt.rcParams["axes.unicode_minus"] = False

df = pd.read_csv("C:\\Users\\19\\Desktop\\guigang-facility-agriculture\\data.csv", parse_dates=["date"])
dates = df["date"]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 10), sharex=True)
fig.suptitle("贵港设施大棚温湿度年变化规律（模拟数据）", fontsize=18, fontweight="bold", y=0.98)

ax1.plot(dates, df["temperature"], color="#E74C3C", linewidth=0.6, alpha=0.6, label="逐日温度", zorder=3)

ax1.axhspan(25, 32, color="#2ECC71", alpha=0.12, label="甘蔗适宜区间 25–32°C")
ax1.axhspan(35, 40, color="#E74C3C", alpha=0.10, label="高温胁迫区 >35°C")
ax1.axhspan(0, 10, color="#3498DB", alpha=0.10, label="低温风险区 <10°C")

ax1.set_ylabel("温度 (°C)", fontsize=13)
ax1.set_ylim(0, 42)
ax1.set_yticks(range(0, 45, 5))
ax1.grid(axis="y", alpha=0.3, linestyle="--")
ax1.legend(loc="upper left", fontsize=11, framealpha=0.9)
ax1.set_title("(a) 逐日温度变化与甘蔗适宜区间", fontsize=13, loc="left", fontweight="bold")

ax2.plot(dates, df["humidity"], color="#3498DB", linewidth=0.6, alpha=0.6, label="逐日湿度", zorder=3)
ax2.set_ylabel("相对湿度 (%)", fontsize=13)
ax2.set_ylim(50, 100)
ax2.set_yticks(range(50, 105, 10))
ax2.grid(axis="y", alpha=0.3, linestyle="--")
ax2.legend(loc="upper left", fontsize=11, framealpha=0.9)
ax2.set_title("(b) 逐日相对湿度变化", fontsize=13, loc="left", fontweight="bold")

ax2.xaxis.set_major_locator(mdates.MonthLocator(interval=1))
ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha="right", fontsize=11)
ax2.set_xlabel("月份", fontsize=13)

heat = (df["temperature"] > 35).sum()
cold = (df["temperature"] < 10).sum()
opt = ((df["temperature"] >= 25) & (df["temperature"] <= 32)).sum()
total = len(df)

text_str = (
    "数据说明\n"
    f"├ 高温胁迫(>35°C)：{heat}天 ({heat/total*100:.1f}%)\n"
    f"├ 低温风险(<10°C)：{cold}天 ({cold/total*100:.1f}%)\n"
    f"├ 甘蔗适宜(25–32°C)：{opt}天 ({opt/total*100:.1f}%)\n"
    "├ 数据来源：模拟生成（基于贵港气象统计）\n"
    "├ 温度范围：5–38°C / 湿度范围：60–95%\n"
    "└ 设施效应：温室增温约 3–8°C（相对露地）"
)

props = dict(boxstyle="round,pad=0.6", facecolor="white", edgecolor="#7F8C8D", alpha=0.9)
ax1.text(0.99, 0.52, text_str, transform=ax1.transAxes, fontsize=9.5,
         verticalalignment="center", horizontalalignment="right", bbox=props)

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig("C:\\Users\\19\\Desktop\\guigang-facility-agriculture\\guigang_sugarcane.png", dpi=300, bbox_inches="tight")
print("Figure saved to guigang_sugarcane.png (300dpi)")
