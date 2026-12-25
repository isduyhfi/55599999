游金麻将 AI｜Windows + 免费 Apple ID 安装测试版

这份工程是“免费个人签名测试版”，不是原功能完整的 ReplayKit 版本。

免费版保留：
- 游金麻将 AI 主界面
- 34 种麻将牌手动录入
- 赖子牌面设置
- 标准四面子一雀头胡牌结构检查
- 13 张听口检查、14 张弃牌后听口比较

免费版暂时关闭：
- ReplayKit 屏幕广播扩展
- 主 App 与扩展之间的 App Group 画面共享
原因：当前原工程依赖 App Group 把广播帧从扩展传给主 App；免费个人签名的高级 capability 有限制，不能保证此功能可用。完整广播版仍保留在 BroadcastExtension/ 目录中，但不参与本免费测试版编译。

一、在 Codemagic 生成未签名 IPA
1. 把 ZIP 解压到 Windows。
2. 将 ZIP 内所有文件上传到 GitHub 仓库根目录（根目录直接看到 project.yml 和 codemagic.yaml）。
3. 在 Codemagic 连接该仓库。
4. 选择 ios-unsigned-ipa 工作流。
5. 输入一个 Bundle ID，例如 com.yourname.youjinmahjongai。这里不需要先购买 Apple Developer Program 会员；请保持同一个 ID 用于后续重装/更新。
6. 构建完成后下载 artifact：YoujinMahjongAI-unsigned.ipa。

注意：这是未签名 IPA，不可直接安装。云端构建的未签名包还没有 Apple 签名。

二、在 Windows 用 Sideloadly 免费签名并安装
1. 从官方站点 https://sideloadly.io/ 下载 Windows 版 Sideloadly。
2. 按 Sideloadly 官方说明安装 Apple 官网提供的 Windows 版 iTunes 和 iCloud 组件（不要使用 Microsoft Store 版本，如果官方说明仍要求此项）。
3. 安装并打开 Sideloadly。
4. 用 USB 连接 iPhone，解锁手机并点“信任此电脑”。
5. 把 YoujinMahjongAI-unsigned.ipa 拖入 Sideloadly。
6. 输入你自己的免费 Apple ID，点击 Start 完成签名和安装。不要把 Apple ID 密码发给任何人，也不要交给非官方网页。
7. iOS 16 及以上版本如提示，前往“设置 > 隐私与安全性 > 开发者模式”开启并重启。
8. 如提示未受信任开发者，前往“设置 > 通用 > VPN 与设备管理”信任对应开发者。

三、免费签名限制
- 免费签名的安装有效期通常为 7 天，到期需重新签名/安装或使用 Sideloadly 自动刷新。
- 免费 Apple 账号在设备上同时安装的此类 App 数量有限（Apple 当前说明为最多 3 个），App ID 和设备注册也有限额。
- 这是个人测试途径，不支持 TestFlight 或 App Store 发布。

四、功能边界
- 此免费测试版不能从其他麻将游戏自动抓取屏幕画面，因为屏幕广播扩展和 App Group 已从当前免费编译 Target 中移除。
- 自动识牌模型文件 MahjongTileClassifier.mlmodel 仍未提供，不能声称已有自动识牌能力。
- 原始完整工程和 ReplayKit 文件仍在 BroadcastExtension/ 等目录，未来有可用的 App Group 签名能力后，可恢复完整广播工作流。

五、验证状态
当前交付环境没有 Xcode/macOS，未实际执行云端 Xcode archive、Sideloadly 签名或真机安装。本 ZIP 只完成源码配置和静态预检；是否成功以 Codemagic 构建日志及 iPhone 实测为准。
