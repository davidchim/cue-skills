# Cloudflare 优选节点 skill

给 chim 用的 Cloudflare 边缘节点（优选 IP）工具 skill：找延迟最低的 CF IP、生成 VLESS 节点和订阅、排查掉线变慢。

## 文件结构

- `SKILL.md`：主流程（诊断、获取候选 IP、测速、生成节点、导入、排查）
- `skill.yaml`：skill 描述信息
- `references/preferred-domains.md`：优选域名清单（用户 2026-10-06 验证过）
- `references/subscription-sources.md`：公共订阅源清单与可用状态
- `references/carrier-ip-ranges.md`：Cloudflare 官方 IP 段与常用端口
- `references/client-setup.md`：各客户端订阅导入步骤
- `references/troubleshooting.md`：掉线与慢速排查清单
- `templates/vless-node-template.txt`：VLESS 节点链接模板
- `scripts/test-latency.py`：本机 IP 延迟测试脚本（Python3，无依赖）

## 使用方式

在对话里提到优选 IP、CF 节点、订阅、掉线等关键词时，Muse 会自动按 `SKILL.md` 的流程走。

## 重要约束

- 测速脚本必须在用户本机运行，Rio 的机器测出来的延迟无意义。
- 只用公开免费资源，不碰用户真实账号，不收集密码 Token。
- 订阅源状态会变（免费源高峰期可能被限流），用之前先看 `subscription-sources.md` 里的状态备注，必要时重新实测。
