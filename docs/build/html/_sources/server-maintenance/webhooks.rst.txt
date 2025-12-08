Webhooks
===================

安装node
==========

.. code-block:: 

    cd ~
    wget https://nodejs.org/dist/v14.17.3/node-v14.17.3-linux-x64.tar.xz
    tar -xvf node-v14.17.3-linux-x64.tar.xz
    cd node-v14.17.3-linux-x64/bin
    ln -s /root/node-v14.17.3-linux-x64/bin/node /usr/bin/
    ln -s /root/node-v14.17.3-linux-x64/bin/npm /usr/bin/

.. tip:: 

    检查安装是否成功： ``node -v`` ``npm -v``

安装pm2
==============

.. code-block:: 

    npm install pm2@latest -g
    ln -s /root/node-v14.17.3-linux-x64/bin/pm2 /usr/bin/

.. tip:: 

    检查安装是否成功： ``pm2 -v``

安装第三方插件 gitee-webhook-handler
=========================================

.. code-block:: 

    npm install gitee-webhook-handler --save

Webhook javascript 脚本
==========================================

.. code-block:: js

    var http = require('http')
    var createHandler = require('gitee-webhook-handler')
    var exec = require('child_process').exec
    var handler = createHandler({ path: '/webhook', secret: '填写自己的密码' })

    http.createServer(function (req, res) {
    handler(req, res, function (err) {
        res.statusCode = 404
        res.end('no such location')
    })
    }).listen(填写端口号/云服务器需要设置防火墙开放端口)

    console.log("gitee Hook Server running at http://0.0.0.0:填写端口号/webhook-path");

    handler.on('error', function (err) {
    console.error('Error:', err.message)
    })

    handler.on('Push Hook', function (event) {
    console.log('Received a push event for %s to %s',
        event.payload.repository.name,
        event.payload.ref)
        exec('sh ./tsn-ns3-docs-deploy.sh', function (error, stdout, stderr) {
            if(error) {
                console.error('error:\n' + error);
                return;
            }
            console.log('stdout:\n' + stdout);
            console.log('stderr:\n' + stderr);
        });
    })


调试：

.. code-block:: 
    
    node gitee-webhook.js

pm2 启动 webhooks 脚本

.. code-block:: 

    pm2 start gitee-webhook.js
    pm2 startup

    pm2 restart gitee-webhook



