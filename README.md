# Personal Domain Rules

个人分流域名库。只保存域名、来源、逻辑策略和验证状态；不保存节点、密码、IP、订阅链接、完整客户端配置或手机原始日志。

## 维护顺序

1. 从官方资料、维护成熟的规则库或脱敏连接记录收集证据。
2. 先更新 data/domains.json；共享域名单独标记，不根据同一时刻出现就认定 App 归属。
3. 运行 python scripts/build.py，检查冲突、宽泛规则与优先级。
4. 人工查看差异，提交 Git 版本；再更新现有私人配置订阅。
5. 按 docs/OPERATIONS.md 的月度流程维护双订阅：低风险更新验证后可发布，涉及出口、DNS或共享验证服务的变更先确认。GitHub Actions 仅校验，不存放或发布私人订阅。

## 文件

- data/domains.json：自有补充规则及证据。
- data/upstreams.json：国内服务规则来源登记；不自动合并，不镜像未知许可全文。
- data/policies.json：逻辑策略，和客户端节点分离。
- dist/shadowrocket：无策略绑定的 RULE-SET 文件。
- dist/clash：classical YAML rule-provider 文件。
- docs/SOURCES.md：参考库与用途。
- docs/OPERATIONS.md：维护及回滚流程。

注意：这些是规则集片段，不是能直接接管网络的完整订阅。域名覆盖不证明实际出口、App 登录成功、地区可用或不会断线。尚无手机端完整验收。
