# 游金麻将 AI — 免费个人签名测试版

Windows 用户请先阅读 [`免费安装说明_Windows.txt`](免费安装说明_Windows.txt) 或 [`START_HERE_CN.md`](START_HERE_CN.md)。

本版本通过 Codemagic 云端 macOS 生成未签名 IPA，再由 Windows Sideloadly 使用用户自己的免费 Apple ID 签名安装。免费测试版暂不编译 ReplayKit 广播扩展，也不使用 App Group，因此不能自动读取其他 App 的屏幕画面；手动录牌和牌型结构分析保留。

原始扩展代码仍保留在 `BroadcastExtension/` 和 `Shared/`，但不属于免费测试版的编译 Target。
