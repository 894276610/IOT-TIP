Docker复现指南
==========================

+ 构建本项目 ``Docker`` 镜像环境

.. code-block:: bash

    # 安装 docker
    apt install docker.io

    # 构建镜像
    sudo docker build -t iot-tip-app .

    # 运行并进入容器
    sudo docker run -it --entrypoint /bin/bash iot-tip-app

    # 容器内运行程序
    poetry run python main.py                  

    # 退出
    exit

+ 国内 docker 源添加方法 （2025.12可用）

.. code-block::

    sudo tee /etc/docker/daemon.json <<-'EOF'
    {
        "registry-mirrors": [
            "https://docker.m.daocloud.io",
            "https://docker.imgdb.de",
            "https://docker-0.unsee.tech",
            "https://docker.hlmirror.com",
            "https://docker.1ms.run",
            "https://func.ink",
            "https://lispy.org",
            "https://docker.xiaogenban1993.com"
        ]
    }
    EOF

    sudo systemctl restart docker

