# 优选域名清单

优选域名用在节点的 SNI / Host 位置，地址栏填优选 IP。以下由用户 2026-10-06 验证可用。

## 三网通用

- `cloudflare.seeck.cn`：三网通用，首选

## 按运营商

- 电信：`ctcc.cloudflare.seeck.cn`
- 移动：`cmcc.cloudflare.seeck.cn`
- 联通：`cucc.cloudflare.seeck.cn`

## 备用

- `cf.090227.xyz`
- `cf.877774.xyz`

## 自动更新的域名列表

- 完整版：`https://raw.githubusercontent.com/LancelotRar/best-cf-domains/main/best-cf-domain.txt`
- 精简版：`https://raw.githubusercontent.com/LancelotRar/best-cf-domains/main/best-cf-domain-lite.txt`

## 使用建议

- 先用三网通用的 `cloudflare.seeck.cn`，连不上或慢再换对应运营商的域名。
- 长期最稳的方案是把自己的域名接入 Cloudflare，用自己的域名做 SNI，不依赖公共优选域名。
