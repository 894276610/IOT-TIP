import matplotlib.pyplot as plt
import numpy as np
import utils

# 设置字体微软雅黑
plt.rcParams["font.sans-serif"] = ["Noto Serif CJK JP"]
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 数据准备
train_rates = [0.9, 0.8, 0.75, 0.67, 0.5, 0.33, 0.25, 0.2, 0.1]
train_rates_percent = [rate * 100 for rate in train_rates]
accuracies = [0.95244, 0.93466, 0.9304, 0.93263, 0.92455, 0.92233, 0.91415, 0.89156, 0.89002]
accuracies_percent = [acc * 100 for acc in accuracies]
f1_scores = [0.94239, 0.92986, 0.929125, 0.9359, 0.92535, 0.92417, 0.913375, 0.89362, 0.89029]
f1_scores_percent = [f1 * 100 for f1 in f1_scores]

# 排序数据（按TrainRate降序）
sorted_indices = np.argsort(train_rates_percent)[::-1]
sorted_rates = [train_rates_percent[i] for i in sorted_indices]
sorted_acc = [accuracies_percent[i] for i in sorted_indices]
sorted_f1 = [f1_scores_percent[i] for i in sorted_indices]

# 设置柱状图宽度和位置
bar_width = 0.4
index = np.arange(len(sorted_rates))

# 创建图
plt.figure(figsize=(12, 6))

# 绘制柱状图 - 使用不同的灰度和图案
bars1 = plt.bar(index - bar_width/2, sorted_acc, bar_width, 
                label='准确率', color='white', edgecolor='black', hatch='////', linewidth=1)
bars2 = plt.bar(index + bar_width/2, sorted_f1, bar_width, 
                label='F1值', color='#888888', edgecolor='black', linewidth=1)

# 添加数值标签
def add_labels(bars):
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}',
                ha='center', va='bottom', fontsize=12)

add_labels(bars1)
add_labels(bars2)

# 设置图表标题和标签
plt.xlabel('训练集比例 (%)', fontsize=15)
plt.ylabel('分数 (%)', fontsize=15)
plt.xticks(index, [f'{rate:.0f}' for rate in sorted_rates], fontsize=12)
plt.yticks(fontsize=12)
plt.ylim(85, 100)  # 设置Y轴范围，突出数据差异
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend(fontsize=14, loc='upper right')

# 优化布局并显示
plt.tight_layout()
plt.savefig(f"{utils.get_resultFolder()}/trainrate_whiteblack.png", dpi=300, bbox_inches='tight')