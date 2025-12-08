在 Linux 系统中挂载 VMware 共享文件夹
======================================

.. code-block::

    sudo mount -t fuse.vmhgfs-fuse .host:/ /mnt/hgfs -o allow_other

.. tip:: 

    指定文件系统类型为 fuse.vmhgfs-fuse，这是 VMware 提供的 FUSE（用户空间文件系统）驱动，用于访问宿主机（Host）的共享文件夹。

    表示挂载的来源路径：.host:/ 是 VMware 虚拟机中预定义的共享根路径，代表宿主机共享的所有文件夹。