源码复现指南
==========================

本教程以Ubuntu 24.03 LTS系统为例进行操作说明。

+ 安装 ``git, tshark, python, poetry``

.. code-block:: bash

    sudo apt update
    sudo apt install git
    sudo apt install tshark  # 用于解析数据集中的 pcap 报文
    sudo apt install -y python3 python3-pip

    curl -sSL https://install.python-poetry.org | python3 -

    # 临时生效（当前会话）
    export PATH=$HOME/.local/bin:$PATH

    # 永久生效（添加到 ~/.bashrc 或 ~/.zshrc）
    echo 'export PATH=$HOME/.local/bin:$PATH' >> ~/.bashrc
    source ~/.bashrc

+ 克隆项目代码

.. code-block:: bash

    git clone https://github.com/894276610/IOT-TIP.git

    # 如果无法访问GitHub,可以使用Gitee进行克隆

    git clone https://gitee.com/daikunling/IOT-TIP.git 

+ 通过 poetry 安装项目依赖

.. code-block:: bash

    poetry install --no-root
    

+ 启动项目

.. code-block:: bash

    poetry run python3 main.py


.. tip::

    源代码中已经集成了Aalto大学的数据集,无需额外下载。

    原Aalto数据集地址: https://github.com/andypitcher/IoT_Sentinel.git