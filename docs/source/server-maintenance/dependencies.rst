Python项目依赖管理
=======================

.. code-block::
    
    # 1. 生成仅包含项目实际使用的依赖（比 pip freeze 更精准）
    pip install pipreqs
    pipreqs /path/to/project --force  # 生成 requirements.txt

    # 2. 再用 poetry 添加
    poetry init
    poetry add $(cat requirements.txt)