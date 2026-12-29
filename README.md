# TikTok 分流 · Stash 与 Shadowrocket

[项目与订阅总目录](https://github.com/qjw951215-collab/OpenClash-Loon-Rules#项目与订阅总目录) / 单项规则 · TikTok

TikTok routing rules for Stash and Shadowrocket, with configurable outbound policy and a local Stash override generator.

**快速入口 / Quick links：** [Stash 生成器下载](https://github.com/qjw951215-collab/shadowrocket-tiktok/releases/tag/stash-v1.0.1) · [Shadowrocket 模块](https://raw.githubusercontent.com/qjw951215-collab/shadowrocket-tiktok/main/TikTok.srmodule)


## Stash 下载与订阅

| 适用场景 | 下载入口 |
| --- | --- |
| iPhone / iPad 自动检查策略组 | [下载 iOS 生成器 · TikTok.scriptable](https://github.com/qjw951215-collab/shadowrocket-tiktok/releases/download/stash-v1.0.1/TikTok.scriptable) |
| 电脑自动检查策略组 | [下载电脑版生成器 · Stash.html](https://github.com/qjw951215-collab/shadowrocket-tiktok/releases/download/stash-v1.0.1/Stash.html) |
| 确认没有 TikTok 组，直接新增 | [Stash 覆写订阅 · TikTok.stoverride](https://raw.githubusercontent.com/qjw951215-collab/shadowrocket-tiktok/main/TikTok.stoverride) |

### Stash 覆写订阅链接

仅在确认没有同名组和同名节点时使用以下链接。它会直接添加一个 TikTok 组，**不要和生成器的输出同时启用**。

```text
https://raw.githubusercontent.com/qjw951215-collab/shadowrocket-tiktok/main/TikTok.stoverride
```

### iPhone 和 iPad 安装

安装 [Scriptable](https://apps.apple.com/app/id1405459188)，用 Safari 下载上方 iOS 脚本。在「文件」中点开或分享给 Scriptable，确认导入后运行 TikTok Stash。脚本需要 Scriptable，已通过模拟测试，尚未在 iOS 真机验证。

### 电脑安装

下载 Stash.html，用浏览器打开即可。两个版本都在本机解析文件。

### 生成并导入覆写

1. 选择从 Stash 导出的完整 YAML 配置。请使用包含已启用覆写所加策略组的配置。文件仅在本机解析，不要把配置、订阅地址或密码发到 GitHub。
2. 工具优先复用名称为 TikTok 的策略组，忽略大小写，也识别 🎵 TikTok 等名称。多个候选且没有精确命中时，请选择一个。未找到时创建 TikTok 手动组，通过 include-all 引入节点，建议使用 Stash 5.1 或更新版本。
3. 下载 TikTok.stoverride，在 Stash 的覆写中从文件导入并启用。使用规则模式，打开对应策略组选择节点。生成器不会更改已有组的类型或成员。
4. 规则集每 86400 秒从本仓库更新。换订阅、组名变化或其他覆写改变分组后，请重新生成，替换旧文件。

[Stash 的覆写合并规则](https://stash.wiki/configuration/override) 只能对数组进行前插、追加或替换。自动检查发生在生成时，静态链接无法读取设备上的策略组。

## Shadowrocket 固定出口


在 Shadowrocket「配置 → 模块」右上角点 ＋，只添加这一条链接。

```text
https://raw.githubusercontent.com/qjw951215-collab/shadowrocket-tiktok/main/TikTok.srmodule
```

1. 保留日常配置，停用重复的 TikTok 模块和旧 TikTok 规则。首页全局路由选「配置」。
2. 点「TikTok 固定出口」这一行 → 编辑参数 → 固定出口。把 PROXY 替换成本机的唯一节点全名（含旗帜、空格），或已选定单一节点的手动策略组名。不要填写订阅链接。参数是文本框，默认 PROXY 跟随首页。
3. 保存并启用模块，重新连接。手机端可用「更新模块」拉取新版。旧版 sgmodule 继续维护，无需同时安装。

### 全局代理可用，但配置模式失败

更新模块后，首页选用全局测试成功的同一节点，将「固定出口」临时设为 PROXY。将模块移到国内直连和去广告模块之前，切回配置模式并重连。若仍失败，查看连接记录中的域名、匹配规则和实际策略。分享记录时请遮住 IP、账号和订阅地址。

Shadowrocket 模块额外覆盖字节海外接口和图片域名，参考 [v2fly](https://github.com/v2fly/domain-list-community/blob/master/data/bytedance) 与 [blackmatrix7](https://github.com/blackmatrix7/ios_rule_script/blob/master/rule/Surge/TikTok/TikTok.list)。其他应用访问这些共享域名时也会使用指定出口。

## 验证

重新连接后彻底退出再打开 TikTok，测试首页、连续播放和直播。在连接记录中查看 tiktok.com、tiktokv.com 或 tiktokcdn.com 的子域名是否走所选节点。若全局代理也无法播放，先检查节点出口地区、IP 限制和账号状态。若只有分流模式失败，检查规则顺序及连接记录中漏掉的域名。

PROXY 使用当前代理，无需固定节点名。规则无法转换不受支持的订阅协议，也无法保证每个出口都能使用 TikTok。无需安装证书或上传订阅链接。

域名取自 [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/tiktok)，按 MIT 许可转换。已省略由上级域名覆盖的 analytics.tiktok.com 单独条目。

## 自动更新

[GitHub Actions](https://github.com/qjw951215-collab/shadowrocket-tiktok/actions/workflows/update.yml) 每 4 小时计划检查上游（北京时间 00:37、04:37、08:37、12:37、16:37、20:37），实际执行时间可能延后。校验通过后同步更新 TikTok.list、TikTok.srmodule、TikTok.sgmodule 和 TikTok.conf。下载失败、核心域名缺失、格式异常或规则数量降幅超过 20% 时保留上一版，下次计划运行时重试。连续 40 天没有提交时会记录一次校验成功的空提交，降低公开仓库因长期无活动而停用定时任务的风险。

仅导入本地文件不会自动同步。


## 支持项目 / Support this project

如果这个项目为你节省了时间、解决了实际问题，欢迎自愿请维护者喝杯咖啡，支持项目后续工作，包括TikTok 分流规则与本地生成器维护。每一份鼓励都能让持续维护多一份动力。

| 支付宝 | 微信支付 |
| :---: | :---: |
| <a href="https://raw.githubusercontent.com/qjw951215-collab/Solar-Multi-Model-MCP/main/docs/assets/support/alipay.jpg"><img src="https://raw.githubusercontent.com/qjw951215-collab/Solar-Multi-Model-MCP/main/docs/assets/support/alipay.jpg" alt="支付宝自愿赞赏二维码" width="180"></a> | <a href="https://raw.githubusercontent.com/qjw951215-collab/Solar-Multi-Model-MCP/main/docs/assets/support/wechat.jpg"><img src="https://raw.githubusercontent.com/qjw951215-collab/Solar-Multi-Model-MCP/main/docs/assets/support/wechat.jpg" alt="微信自愿赞赏二维码" width="180"></a> |
| [查看原图](https://raw.githubusercontent.com/qjw951215-collab/Solar-Multi-Model-MCP/main/docs/assets/support/alipay.jpg) | [查看原图](https://raw.githubusercontent.com/qjw951215-collab/Solar-Multi-Model-MCP/main/docs/assets/support/wechat.jpg) |

**赞赏完全自愿。** 本仓库现有免费功能和使用方式保持不变，是否赞赏不影响下载、订阅或更新，也不承诺额外服务。感谢每一位使用、反馈和支持此项目的朋友！

### 反馈与 Star / Feedback

如果项目对你有帮助，欢迎在仓库右上角点击 ⭐ Star，方便之后找到更新。If this project helps, consider starring it. [反馈问题 / Issues](https://github.com/qjw951215-collab/shadowrocket-tiktok/issues) 时请不要附上账号、密码或私有订阅地址。

**相关项目 / Related projects：** [Shadowrocket-Stash-AdBlock](https://github.com/qjw951215-collab/Shadowrocket-Stash-AdBlock) · [Stash-Cards](https://github.com/qjw951215-collab/Stash-Cards)
