# 公共订阅源清单

直接拿现成优选 IP 节点的订阅链接，导入客户端即用。状态为 Rio 2026-10-17 实测。

## gslege / CloudflareIP（推荐）

- 原始 VLESS 文本（2026-10-17 实测 HTTP 200，有内容）：
  `https://raw.githubusercontent.com/gslege/CloudflareIP/refs/heads/main/Vless.txt`
- 以下四个 2026-10-17 实测返回 HTTP 429（被限流，非永久失效，换个时间或网络再试）：
  - `https://free.cndyw.ggff.net/sub`
  - `https://misaka.cndyw.ggff.net/sub`
  - `https://suba.cndyw.ggff.net/suba?sub`
  - `https://subb.cndyw.ggff.net/subb?sub`

## cmliu 系订阅域名

- `Cm.Soso.Edu.Kg`
- `Sub.Cmliussss.Net`
- `Owo.O00o.Ooo`
- 按国家分流的 ProxyIP：`ProxyIP.{国家代码}.CMLiussss.Net`（如 `ProxyIP.SG.CMLiussss.Net`）

## 注意事项

- 免费公共订阅高峰期会挤爆当天的 Cloudflare 免费额度，表现为突然全慢或全挂，不是 IP 本身的问题。
- 长期用建议自部署：把 `gslege/CloudflareIP` 项目部署到自己的 Cloudflare Pages，得到专属订阅链接，做法是 Fork 仓库后在 Cloudflare 后台连 Pages 自动部署，全免费。
- 订阅里的 UUID 是公共的，仅适合测试和临时用。正式节点务必换成用户自己的 UUID。
