# Shadowrocket 的 TikTok 分流规则

## 指定 TikTok 节点

只需添加一个远程规则集。节点由 Shadowrocket 本地选择，仓库每天检查域名变化。

```text
https://raw.githubusercontent.com/qjw951215-collab/shadowrocket-tiktok/main/TikTok.list
```

1. 停用旧的「TikTok 分流」模块，避免模块优先匹配。若此前启用了 TikTok.conf，切回原来的日常配置。首页「全局路由」选「配置」。
2. 在「配置」里点当前配置旁的 ⓘ → 规则 → ＋。如果已有这条 RULE-SET，直接编辑即可。远程配置可能被覆盖，建议在本地副本中修改并启用副本。
3. 类型选 RULE-SET，粘贴上面的链接。点「策略」，从服务器列表选择目标节点，也可以选已有代理分组。PROXY 会跟随首页。
4. 保存并把规则移到其他可能匹配的规则之前。更新远程规则集并开启自动更新。
5. 重新连接并重启 TikTok，在连接记录中检查 tiktok.com 或 tiktokv.com 子域名的实际出口。以后换节点只需修改该规则的策略。

旧模块的参数是文本输入，无法弹出节点列表。不要同时启用旧模块和这条规则集。

## 验证

重新连接后彻底退出再打开 TikTok，测试首页、连续播放和直播。在连接记录中查看 tiktok.com、tiktokv.com 或 tiktokcdn.com 的子域名是否走所选节点。若全局代理也无法播放，先检查节点出口地区、IP 限制和账号状态。若只有分流模式失败，检查规则顺序及连接记录中漏掉的域名。

PROXY 使用当前代理，无需固定节点名。规则无法转换不受支持的订阅协议，也无法保证每个出口都能使用 TikTok。无需安装证书或上传订阅链接。

域名取自 [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/tiktok)，按 MIT 许可转换。已省略由上级域名覆盖的 analytics.tiktok.com 单独条目。

## 自动更新

[GitHub Actions](https://github.com/qjw951215-collab/shadowrocket-tiktok/actions/workflows/update.yml) 每天北京时间 03:17 计划检查上游，实际执行时间可能延后。校验通过后同步更新 TikTok.list、TikTok.sgmodule 和 TikTok.conf。下载失败、核心域名缺失、格式异常或规则数量降幅超过 20% 时保留上一版，次日重试。连续 40 天没有提交时会记录一次校验成功的空提交，降低公开仓库因长期无活动而停用定时任务的风险。

仅导入本地文件不会自动同步。
