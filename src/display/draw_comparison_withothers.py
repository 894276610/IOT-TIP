import matplotlib.pyplot as plt
import utils

plt.rcParams["font.sans-serif"] = ["Noto Serif CJK JP"]
methods = ['IoTSentinel', 'IOT-TIP', 'IOT-TIP(Non-trival)', 'TrustCom', 'IoTDevID']
accuracy = [81.5, 92, 95.2, 90.5, 74.5]
patterns = ['////', '....', 'xxxx', '++++', '***']  # 不同填充图案
grayscale = ['0.9', '0.7', '0.5', '0.3', '0.1']    # 从浅到深的灰度

# Create plot
plt.figure(figsize=(10, 3))
bars = plt.bar(methods, accuracy, color=grayscale, edgecolor='black', linewidth=1)

# 添加图案和数值标签
for bar, pattern in zip(bars, patterns):
    bar.set_hatch(pattern)
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{height}%',
             ha='center', va='bottom',
             fontweight='bold')  # 加粗数值标签

# 黑白风格定制
# plt.title('Accuracy Comparison of Different Methods', fontsize=14, pad=20)
plt.xlabel('方法名称', fontsize=12, labelpad=10)
plt.ylabel('准确率 (%)', fontsize=12, labelpad=10)
plt.ylim(70, 100)
plt.grid(axis='y', linestyle='--', alpha=0.5, color='gray')

# 图例说明图案含义
legend_labels = [plt.Rectangle((0,0),1,1, fc='white', ec='black', hatch=p) 
                 for p in patterns]
plt.legend(legend_labels, methods, title='Methods', 
           bbox_to_anchor=(1.05, 1), loc='upper left')

plt.tight_layout()
plt.savefig(f"{utils.get_resultFolder()}/accuracy_comparison_bw.png", dpi=300, bbox_inches='tight')