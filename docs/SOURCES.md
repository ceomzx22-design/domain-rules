# 来源与边界

- https://github.com/blackmatrix7/ios_rule_script ：服务专用域名与客户端格式。
- https://github.com/MetaCubeX/meta-rules-dat ：Mihomo/sing-box 域名分类及二进制格式参考。
- https://github.com/Repcz/Tool ：客户端规则和配置结构参考。
- https://github.com/Loyalsoldier/clash-rules ：国内外基础分类参考；不直接覆盖金融定制。
- https://github.com/yonggekkk/argosbx ：节点部署与导出格式参考，不当作银行域名库。

第三方库的许可、变更与误分类须独立审查；不因项目著名就整库覆盖现有配置。

已发现案例：ChinaMax 的 DOMAIN-KEYWORD,stripe 可抢先匹配 Stripe 代理规则。
IBKR 官方资料：https://www.interactivebrokers.com/support/faq/content/1179651256
Capital One 社区线索：https://github.com/cyberhandyman/Surge-CapitalOne 。仅采纳经过补充核对的部分；CNAME 本身不证明客户端按 CNAME 路由。

共享服务（Stripe、Cloudflare、Amplitude 等）无法仅按域名区分发起 App；冲突不得默默合并。
