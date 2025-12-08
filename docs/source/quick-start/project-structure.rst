IOT-TIP项目目录与程序入口
=============================


.. code-block:: text

    ├─dataset # 数据集
    │  └─Aalto # Aalto数据集
    │      └─RAW # 原始的 pcap 记录
    ├─Result # 实验结果
    └─src # 代码
        ├─display # 可视化展示代码
        ├─lab  # 实验模块（调用模型进行实验）
        ├─model  # 本项目核心的分类模型
        ├─preprocessing # 预处理代码
        ├─getter.py # 辅助获取项目路径等的文件
        └─main.py # 主程序


下方图片是主程序入口代码解释，具体功能可阅读源码或者阅读论文。

.. image:: ../_static/main-illustration.png