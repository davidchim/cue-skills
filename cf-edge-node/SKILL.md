---
name: cf-edge-node
description: 当用户提到优选 IP、CF 节点、Cloudflare 测速、订阅更新、代理掉线或变慢时使用本 skill。
---
# Cloudflare 优选节点

- 当用户提到优选 IP、CF 节点、Cloudflare 测速、订阅更新、代理掉线或变慢时使用本 skill。

- 本 skill 只用公开免费资源。不碰用户的任何真实账号，不索取密码或 Token，不把用户的私有 UUID 发到任何公开地方。

- 测速必须在用户自己的网络上跑（手机或电脑）。Rio 这台机器的网络和用户不在同一个运营商，测出来的延迟没有参考意义。

## 诊断与准备

- 先问清三件事：用户用哪家运营商（电信、联通、移动），用哪个客户端（v2rayN、Karing、FlClash、Shadowrocket 等），症状是连不上、掉线还是慢。

- 用户没说运营商时按三网通用流程走，在测速阶段再按结果分组。

- 优选域名清单见 [preferred-domains.md](references/preferred-domains.md)。地址栏填优选 IP 时，SNI 填优选域名。

## 获取候选 IP

- 首选订阅源直接拿现成节点。清单与可用状态见 [subscription-sources.md](references/subscription-sources.md)。

- 需要自己测时，用社区 IP 段做候选池。三网 IP 段与常用端口见 [carrier-ip-ranges.md](references/carrier-ip-ranges.md)。

- 提醒用户：免费公共订阅高峰期会挤爆当天的免费额度。长期用建议把 CloudflareIP 项目自部署到 Cloudflare Pages，做法见 subscription-sources.md。

## 测速与筛选

- 让用户在本机运行 [scripts/test-latency.py](scripts/test-latency.py)。用法：`python3 test-latency.py -f ips.txt -p 443,8443,2053`，输出按平均延迟排序。

- 每个 IP 至少测 3 次取平均。丢包高、或单次超时超过 2 秒的直接淘汰。

- 每个运营商至少保留 3 个可用 IP，分别记下延迟最低的和最稳定的（抖动小的）。

- 进阶用户可用 CloudflareSpeedTest 图形工具全段扫描，见 carrier-ip-ranges.md。

## 生成节点与订阅

- 按 [templates/vless-node-template.txt](templates/vless-node-template.txt) 生成 VLESS 节点。地址填优选 IP，SNI 填优选域名，UUID 用用户自己的，端口从 443、8443、2053、2083、2096 里选。

- 把同一运营商的 3 到 5 个节点拼成一份订阅文本（每行一个链接），保存为文件发给用户导入。

- 节点备注写清运营商和端口，例如 `CF-电信-443`，方便用户在客户端里分组。

## 客户端导入

- 各客户端的订阅导入步骤见 [client-setup.md](references/client-setup.md)。

- 导入后建一个 url-test 类型的自动选择组，把同运营商节点放进去，检测间隔设 300 秒，掉线自动切换。

- 让用户实测：打开测速、刷视频、待机 10 分钟，确认不掉线再收工。

## 掉线与慢速排查

- 按 [troubleshooting.md](references/troubleshooting.md) 的顺序排查：先换端口，再换优选域名做 SNI，再开 TLS fragment，最后换自建订阅。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Cloudflare IP Ranges](https://www.cloudflare.com/ips/) for the official IPv4 and IPv6 ranges to build scan lists from. Carry nothing into a browser task. The ranges are also copied in references/carrier-ip-ranges.md.

- [CloudflareSpeedTest releases](https://github.com/XIU2/CloudflareSpeedTest) for the community speed test tool when the user wants a full range scan on their own PC. Verify the release page shows a recent version before recommending a download.

## Alternatives for better results

- 如果优选 IP 长期不稳定，建议用户把自有域名接入 Cloudflare 后用自己的域名做 SNI，比公共优选域名更稳。

- 如果用户有面板（如 x-ui），可在 VPS 端按运营商分组做分流，而不只依赖客户端的 url-test。
