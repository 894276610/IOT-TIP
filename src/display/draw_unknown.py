import pandas as pd
import matplotlib.pyplot as plt
import utils

# 1. 原始数据（与用户提供的表格一致）
# data = pd.DataFrame({
#     'Accuracy': [0.4114, 0.9486, 0.96, 0.7714, 0.9371, 0.76, 0.96, 0.9714, 0.3657, 0.9771, 0.9371, 0.9714, 0.9486, 0.9543, 0.3943, 0.6857, 0.9657, 0.4286, 0.4, 0.4, 0.9314, 0.6914, 0.7486, 0.8514, 0.5314],
#     'Recall (Macro)': [0.6935, 0.7945, 0.9107, 0.5387, 0.9673, 0.8065, 0.9107, 0.9851, 0.6082, 0.6, 0.5565, 0.8482, 0.6994, 0.7708, 0.6845, 0.631, 0.9137, 0.6339, 0.6875, 0.4137, 0.8958, 0.7708, 0.5268, 0.9226, 0.6190],
#     'Precision (Macro)': [0.5318, 0.7181, 0.7469, 0.5089, 0.6944, 0.5599, 0.7469, 0.7917, 0.5213, 0.9885, 0.5656, 0.8065, 0.6755, 0.7132, 0.531, 0.5231, 0.7697, 0.5214, 0.5312, 0.4863, 0.6733, 0.5465, 0.5057, 0.6061, 0.5183],
#     'F1 Score (Macro)': [0.3388, 0.7496, 0.8052, 0.4801, 0.7631, 0.5402, 0.8052, 0.8609, 0.3093, 0.6609, 0.5606, 0.8259, 0.6866, 0.738, 0.3279, 0.4677, 0.8243, 0.3435, 0.3316, 0.3074, 0.7316, 0.4958, 0.4688, 0.6331, 0.3954],
#     'unknown device': ['EdimaxPlug2101W', 'WeMoInsightSwitch', 'EdimaxCam', 'TP-LinkPlugHS110', 'HueBridge', 'TP-LinkPlugHS100', 'Aria', 'Lightify', 'WeMoSwitch', 'EdnetCam', 'EdnetGateway', 'Withings', 'D-LinkCam', 'MAXGateway', 'EdimaxPlug1101W', 'WeMoLink', 'D-LinkDayCam', 'D-LinkSiren', 'D-LinkSensor', 'D-LinkWaterSensor', 'D-LinkDoorSensor', 'HueSwitch', 'D-LinkHomeHub', 'HomeMaticPlug', 'D-LinkSwitch']
# })

data = pd.read_csv(f"{utils.get_resultFolder()}/unknown-one-meanful-metric.csv")
# 2. 按设备名称字母顺序排序（关键：确保横坐标顺序与图表一致）
sorted_data = data.sort_values(by='unknown device').reset_index(drop=True)

# 3. 绘制柱状图
plt.figure(figsize=(15, 6))  # 设置画布大小（适应长标签）
bars = plt.bar(
    x=sorted_data['unknown device'],  # 横坐标：设备名称
    height=sorted_data['Accuracy'],   # 纵坐标：Accuracy值
    color='black',                     # 柱子颜色（与图表一致）
    width=0.6                         # 柱子宽度（调整为适中）
)

# 4. 图表美化

plt.xticks(rotation=90, fontsize=15)  # 横坐标标签旋转90度（避免重叠）
plt.yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0], fontsize=10)  # 纵坐标刻度（与图表一致）
plt.ylim(0, 1.0)  # 纵坐标范围（0到1）
plt.xlabel('Devices', fontsize=15)  # 横坐标标签
plt.ylabel('Accuracy', fontsize=15)  # 纵坐标标签
# plt.title('Accuracy by Device', fontsize=14, pad=15)  # 图表标题（可选，原图表未显式标题但可添加）
plt.tight_layout()  # 自动调整布局（避免标签截断）

# 5. 显示图表
plt.savefig(f"{utils.get_resultFolder()}/unknown_accuracy.png", dpi=300, bbox_inches='tight')