import re
from pathlib import Path
from urllib.request import urlopen

url = "https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/tiktok"


def generate(source):
    rules = {}
    for line in source.splitlines():
        fields = line.partition("#")[0].split()
        if not fields:
            continue
        name = fields[0].lower()
        domain = name.removeprefix("full:")
        labels = domain.split(".")
        if (len(domain) > 253 or len(labels) < 2 or not labels[-1].isalpha()
                or any(not re.fullmatch("[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", part)
                       for part in labels)
                or any(not tag.startswith("@") for tag in fields[1:])):
            raise ValueError(line)
        kind = "DOMAIN" if name.startswith("full:") else "DOMAIN-SUFFIX"
        rules[kind, domain] = None
    suffixes = {d for k, d in rules if k == "DOMAIN-SUFFIX"}
    if not {"tiktok.com", "tiktokcdn.com", "tiktokv.com"} <= suffixes:
        raise ValueError("Missing core domains")
    result = [f"{k},{d}" for k, d in rules
              if not any(d.endswith("." + parent) for parent in suffixes)]
    if not 25 <= len(result) <= 500:
        raise ValueError("Unexpected rule count")
    return result


if __name__ == "__main__":
    with urlopen(url, timeout=30) as response:
        rules = generate(response.read().decode())
    target = Path("TikTok.list")
    if len(rules) < 0.8 * len(target.read_text().splitlines()):
        raise ValueError("Unexpected drop in rule count")
    target.write_text("".join(rule + "\n" for rule in rules))
    body = "[Rule]\n" + "".join(rule + ",PROXY\n" for rule in rules)
    # International ByteDance endpoints shared with other apps. Keep Stash unchanged.
    extra = """byteoversea.com
byteoversea.net
ibytedtos.com
ibyteimg.com
byteintlapi.com
bytegecko-i18n.com
isnssdk.com
ipstatp.com
sgpstatp.com"""
    module_rules = generate("\n".join(
        ("full:" if r.startswith("DOMAIN,") else "") + r.split(",")[1]
        for r in rules) + "\n" + extra)
    module = (
        "#!name=TikTok 固定出口\n"
        "#!desc=含海外接口与图片分流。固定出口默认 PROXY，跟随首页。\n"
        "#!arguments=固定出口:PROXY\n"
        "#!arguments-desc=固定出口：填写完整节点名或已有代理分组名，默认 PROXY 跟随首页。\n\n"
        "[Rule]\n" + "".join(rule + ",{{{固定出口}}}\n" for rule in module_rules))
    for filename in ("TikTok.srmodule", "TikTok.sgmodule"):
        Path(filename).write_text(module)
    Path("TikTok.conf").write_text(
        "#!name=TikTok 独立配置\n" + body + "FINAL,DIRECT\n")
    print(len(rules), "rules")
