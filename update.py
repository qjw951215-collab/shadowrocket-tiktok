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
    Path("TikTok.sgmodule").write_text(
        "#!name=TikTok 分流\n#!desc=TikTok 相关域名使用当前代理，其他流量沿用原配置。\n" + body)
    Path("TikTok.conf").write_text(
        "#!name=TikTok 独立配置\n" + body + "FINAL,DIRECT\n")
    print(len(rules), "rules")
