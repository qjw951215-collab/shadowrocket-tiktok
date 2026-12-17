async function show(title, message) {
  const dialog = new Alert()
  dialog.title = title
  dialog.message = message
  dialog.addAction("好")
  await dialog.presentAlert()
}

async function generateOverride() {
  const intro = new Alert()
  intro.title = "TikTok · Stash"
  intro.message = "请选择已导出的完整 YAML 配置，包含其他覆写添加的策略组。文件只在本机解析。"
  intro.addAction("选择配置")
  intro.addCancelAction("取消")
  if (await intro.presentAlert() < 0) return
  const files = await DocumentPicker.open(["public.item"])
  if (!files || !files.length) return
  const fm = FileManager.local()
  if (fm.fileSize(files[0]) > 16000000) throw Error()
  const cfg = yaml.load(fm.readString(files[0]), {schema:yaml.JSON_SCHEMA})
  if (!cfg || !(cfg.proxies || cfg["proxy-providers"] || cfg["proxy-groups"])) throw Error()
  const names = (cfg["proxy-groups"] || []).map(g => g.name)
  if (names.some(n => typeof n !== "string" || !n.trim())) throw Error()
  const matches = names.filter(n => /tik[\s_-]*tok/i.test(n))
  let target = matches.find(n => n.trim().toLowerCase() === "tiktok")
  if (!target && matches.length > 1) {
    const choose = new Alert()
    choose.title = "选择已有策略组"
    matches.forEach(n => choose.addAction(n))
    choose.addCancelAction("取消")
    const i = await choose.presentSheet()
    if (i < 0) return
    target = matches[i]
  }
  target = target || matches[0] || "TikTok"
  if (/[,\r\n]/.test(target) || target.trim() !== target)
    return show("无法引用组名", "请先去掉英文逗号、换行或首尾空格。")
  if (!matches.length && (cfg.proxies || []).some(p => p.name === target))
    return show("名称冲突", "已有名为 TikTok 的节点，请先修改节点名。")
  let key = "qjw-tiktok-domains"
  while (Object.prototype.hasOwnProperty.call(cfg["rule-providers"] || {}, key)) key += "-tk"
  const out = {name:"TikTok 分流", desc:"TikTok → " + target}
  if (!matches.length) out["proxy-groups"] = [{name:target, type:"select", "include-all":true}]
  out["rule-providers"] = {[key]:{type:"http", behavior:"classical", format:"text",
    url:"https://raw.githubusercontent.com/qjw951215-collab/shadowrocket-tiktok/main/TikTok.list", interval:86400}}
  out.rules = ["RULE-SET," + key + "," + target]
  await show(matches.length ? "沿用 " + target : "新建 TikTok 手动组", "接下来请保存 TikTok.stoverride，然后在 Stash 的覆写中导入并启用。")
  await DocumentPicker.exportString(yaml.dump(out,{lineWidth:-1}), "TikTok.stoverride")
}

try { await generateOverride() }
catch { await show("未导出覆写", "请确认没有取消操作，且选择了可读取的完整 YAML 配置（最大 16 MB）。") }
Script.complete()
