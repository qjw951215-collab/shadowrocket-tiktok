# TikTok 固定出口

在 Shadowrocket「配置 → 模块」右上角点 ＋，只添加这一条链接。

```text
https://raw.githubusercontent.com/qjw951215-collab/shadowrocket-tiktok/main/TikTok.srmodule
```

1. 保留日常配置，停用重复的 TikTok 模块和旧 TikTok 规则。首页全局路由选「配置」。
2. 点「TikTok 固定出口」这一行 → 编辑参数 → 固定出口。把 PROXY 替换成本机的唯一节点全名（含旗帜、空格），或已选定单一节点的手动策略组名。不要填写订阅链接。参数是文本框，默认 PROXY 跟随首页。
3. 保存并启用模块，重新连接。手机端可用「更新模块」拉取新版。旧版 sgmodule 继续维护，无需同时安装。

## 验证

重新连接后彻底退出再打开 TikTok，测试首页、连续播放和直播。在连接记录中查看 tiktok.com、tiktokv.com 或 tiktokcdn.com 的子域名是否走所选节点。若全局代理也无法播放，先检查节点出口地区、IP 限制和账号状态。若只有分流模式失败，检查规则顺序及连接记录中漏掉的域名。

PROXY 使用当前代理，无需固定节点名。规则无法转换不受支持的订阅协议，也无法保证每个出口都能使用 TikTok。无需安装证书或上传订阅链接。

域名取自 [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/tiktok)，按 MIT 许可转换。已省略由上级域名覆盖的 analytics.tiktok.com 单独条目。

## 自动更新

[GitHub Actions](https://github.com/qjw951215-collab/shadowrocket-tiktok/actions/workflows/update.yml) 每天北京时间 03:17 计划检查上游，实际执行时间可能延后。校验通过后同步更新 TikTok.list、TikTok.srmodule、TikTok.sgmodule 和 TikTok.conf。下载失败、核心域名缺失、格式异常或规则数量降幅超过 20% 时保留上一版，次日重试。连续 40 天没有提交时会记录一次校验成功的空提交，降低公开仓库因长期无活动而停用定时任务的风险。

仅导入本地文件不会自动同步。
