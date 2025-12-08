自动部署新文档脚本技术路线
====================================================

1. 客户端程序需要收集的信息/服务程序接收新文档指令所需消息

.. csv-table:: 
    :header: "字段名称", "数据类型", "备注"
    :widths: 30, 20, 20
    :width: 60%
    :align: center

    "服务器IP", 字符串, 技术文档公网IP
    "端口号", int, 技术文档服务器监听程序端口IP
    "WebHooks路径", 字符串, Git仓库与服务器js服务器WebHooks使用
    "仓库名称", 字符串, 仓库URL;项目名称
    "口令", 字符串, Webhooks使用

2. 客户端程序界面

可以是Web界面，就在服务器端开这个服务，省去了来回传输的麻烦，也可以检测端口。
手动放开端口或者设置不同的path路径来解决GiteeHandle的问题

3. 服务端脚本

a. 建立仓库 设置gitee地址
b. 拉取仓库功能脚本
c. nginx配置新增网页后缀以及目标文件夹路径 重新reload nginx
d. webhooks配置对新端口的检测处理或者对新的路径的检测处理





new_lines=('new line 1 with a tab'$'\t''value' "new line 2" "new line 3") #这样才可以输出制表符


var http = require('http')
var createHandler = require('gitee-webhook-handler')
var exec = require('child_process').exec
var handler = createHandler({ path: '/webhook', secret: 'mysecret' })
var handler_maintenance = createHandler({path: '/maintenance', secret: 'maintenance' })

http.createServer(function (req, res) {
  handler(req, res, function (err) {
    res.statusCode = 404
    res.end('no such location')
  })
}).listen(7777)

http.createServer(function(req,res){
        handler_maintenance(req, res, function(err){
                res.statusCode = 404
                res.end('no such location')
        })
}).listen(9110)

handler.on('error', function (err) {
  console.error('Error:', err.message)
})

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



success!!!!!