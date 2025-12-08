技术文档网页快速搭建
==========================


下载模板-PC
~~~~~~~~~~~~~~~~~~~~~~

1. git clone 下载模板 ``git clone git@gitee.com:daikunling/sphinx-template.git``
2. 根据文档名称修改内容 ``conf.py`` 中

.. code-block:: text

    project = 'Your Project Name'
    html_logo = "your-logo.svg"

.. tip:: 

    vscode编辑时，打开根目录（例: web-maintenance-manual 目录）， ``.vscode`` 文件夹下有渲染的配置


代码托管
~~~~~~~~~~~~~~~~~~~~~~~~

1. Gitee新建代码仓库
2. 修改本地克隆模板的仓库地址 ``git remote set-url origin [new-remote-addr]`` 
3. 双击 upload_to_gitee.bat 上传
4. 设置仓库 Webhooks
   
.. code-block:: 

   URL: http://server-ip:listen-port/designated-path


服务器配置-Nginx-Webhook
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. 拉取仓库

.. code-block:: 

    cd /home/lighthouse
    sudo git clone git@gitee.com:daikunling/project-name.git

2. nginx配置修改

.. code-block::

    cd /etc/nginx/sites-enabled

加路径

.. code-block::

    location /your-path {
        alias /home/lighthouse/your-dir-name/build/html/;
    }
    
3. 应用nginx配置 ``sudo nginx -s reload``
4. gitee-webhook.js 添加对当前端口监测的处理

.. code-block:: js

    var handler_maintenance = createHandler({path: '/your-path', secret: 'your-secret' })
    http.createServer(function(req,res){
        handler_maintenance(req, res, function(err){
                res.statusCode = 404
                res.end('no such location')
        })
    }).listen(your-port)  

    handler_maintenance.on('error', function (err) {
    console.error('Error:', err.message)
    })

    handler_maintenance.on('Push Hook', function(event){
            console.log('Received a push event for %s to %s',
                    event.payload.repository.name,
                    event.payload.ref)
            exec('sh ./maintenance.sh', function(error,stdout,stderr) {
                    if(error){
                            console.error('error:\n '+ error);
                            return;
                    }
                    console.log('stdout:\n' + stdout);
                    console.log('stderr:\n' + stderr);
            });

    })

   
5. 重启pm2

.. code-block:: 

    cd /home/lighthouse/Webhooks
    sudo pm2 restart gitee-webhook

6. 放开防火墙

在腾讯云的管理界面放开相应端口的流量进入（手动）