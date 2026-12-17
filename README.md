# Shadowrocket 的 TikTok 分流规则

先更新节点订阅，手动选定一个能访问 TikTok 的节点。首页「全局路由」选择「配置」。以下方式任选一种。

## 模块安装

在 Shadowrocket 的「配置 → 模块」中添加并启用 [TikTok 分流](https://raw.githubusercontent.com/qjw951215-collab/shadowrocket-tiktok/main/TikTok.sgmodule)。模块随仓库每日检查更新，手机端需刷新模块或开启模块自动更新。

在「配置 → 模块 → TikTok 分流 → 编辑参数」中，将「TikTok节点」改成完整节点名称或已有代理分组名并保存。默认 PROXY 跟随首页。节点重名或含英文逗号时建议使用名称唯一且不含逗号的代理分组。更换节点后重新连接并检查连接记录。

## 保留现有分流

备份当前配置，在本地副本的 [Rule] 开头加入下面这行，放在其他直连、拒绝、GEOIP 和 FINAL 之前。链接需要在公开仓库发布后才能用。

```ini
RULE-SET,https://raw.githubusercontent.com/qjw951215-collab/shadowrocket-tiktok/main/TikTok.list,PROXY
```

保存并启用副本，更新远程规则集。若订阅会覆盖配置，请保留独立副本。也可直接复制 TikTok.conf 中以 DOMAIN 开头的全部行到原配置的 [Rule] 开头，保留原来的 FINAL。

## 独立使用

下载 TikTok.conf，在 Shadowrocket「配置」中从本地文件导入并启用。该文件内嵌规则，未命中的流量全部直连，原配置的代理、广告过滤和 DNS 设置不会沿用。切回原配置即可恢复。

## 验证

重新连接后彻底退出再打开 TikTok，测试首页、连续播放和直播。在连接记录中查看 tiktok.com、tiktokv.com 或 tiktokcdn.com 的子域名是否走所选节点。若全局代理也无法播放，先检查节点出口地区、IP 限制和账号状态。若只有分流模式失败，检查规则顺序及连接记录中漏掉的域名。

PROXY 使用当前代理，无需固定节点名。规则无法转换不受支持的订阅协议，也无法保证每个出口都能使用 TikTok。无需安装证书或上传订阅链接。

域名取自 [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/tiktok)，按 MIT 许可转换。已省略由上级域名覆盖的 analytics.tiktok.com 单独条目。

## 自动更新

[GitHub Actions](https://github.com/qjw951215-collab/shadowrocket-tiktok/actions/workflows/update.yml) 每天北京时间 03:17 计划检查上游，实际执行时间可能延后。校验通过后同步更新 TikTok.list、TikTok.sgmodule 和 TikTok.conf。下载失败、核心域名缺失、格式异常或规则数量降幅超过 20% 时保留上一版，次日重试。连续 40 天没有提交时会记录一次校验成功的空提交，降低公开仓库因长期无活动而停用定时任务的风险。

手机端建议使用上方 RULE-SET 并启用 Shadowrocket 的远程规则自动更新。仅导入本地文件不会自动同步。
