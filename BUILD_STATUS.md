# 免费个人签名测试版构建状态

- 已新增 `ios-unsigned-ipa` Codemagic 工作流：云端 macOS 生成未签名设备 IPA，后续由 Windows Sideloadly 使用用户自己的 Apple ID 签名安装。
- 免费编译 Target 仅包含主 App；已从该 Target 移除 ReplayKit Broadcast Extension、App Group entitlement 和共享容器读取代码。
- 主界面保留手动录牌、赖子设置、标准结构胡牌/听口分析。
- 原始 `BroadcastExtension/`、共享代码及原工程文档仍保留在 ZIP 中，供将来恢复完整签名版本。
- 未签名 IPA 不是可直接安装包；必须由 Sideloadly 等工具签名。
- 免费 Apple ID 的签名有效期通常 7 天，并有设备/App 数量限制；见 Apple Developer 官方说明。
- 未完成 Xcode 云端 archive、真机安装和功能测试；当前环境没有 macOS/Xcode。
- 自动识牌模型 `MahjongTileClassifier.mlmodel` 未提供，自动识牌尚不可用。
