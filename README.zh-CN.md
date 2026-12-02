# PICO Space Pro 的 VRCFaceTracking 兼容补丁

[English](README.md)

此补丁基于 [PicoStreamingAssistantFTUDP 1.6.0](https://github.com/regzo2/PicoStreamingAssistantFTUDP/releases/tag/1.6.0)，已在 PICO Space Pro、PICO 互联（TMP）和 VRCFaceTracking 5.1.1 的组合下测试。

## PICO 互联推荐设置

1. 开始 PCVR 串流前，在 **PICO 互联**的面捕设置中选择 **VRCFT 兼容模式**。这是本补丁推荐使用的模式。它使用旧版面捕传输协议，对应配置值 `faceTrackingTransferProtocol = 2`。
2. 用 PICO 互联连接头显并进入 SteamVR，再启动 VRCFaceTracking。首页应显示 **PICO Space Pro**，并提示眼追和面捕已激活。
3. 在 VRChat 中开启 OSC，并使用支持 VRCFT 的角色。如果重启 VRCFT 后角色状态一直显示 **Loading**，切换一次角色，让 VRChat 重新发送 OSC 角色切换事件。

## 应用补丁与构建

仓库已包含完整模块源码。[下载可直接导入的 ZIP](https://github.com/George-Bai-VDS/pico-space-pro-vrcft/releases/latest)。

使用 .NET 7 构建 `PicoStreamingAssistantFTUDP/PicoStreamingAssistantFTUDP` 下的模块项目。将 MSBuild 属性 `VrcftDirectory` 设为 VRCFaceTracking 5.1.1 程序集所在的目录，并设置 `ContinuousIntegrationBuild=true`，跳过构建时复制到 AppData 的步骤。为较旧的 VRCFT 打包时，使用本地模块 ID，避免官方模块库自动将补丁替换为不兼容的新版本。

如需使用官网「产品」菜单里的缩略图，下载官方 WebP，安装 Pillow，然后运行 `python make-space-pro-icon.py product.webp <模块目录>/Assets/space-pro-hmd.png`。图片资源可选。[PICO 官网](https://www.picoxr.com/cn/) · [官方缩略图](https://p3-pico-cn-website.byteimg.com/tos-cn-i-y3bn5ald6o/pico_website_new/products/pico-space-pro-1201.png~tplv-y3bn5ald6o-webp.webp)

合并后模块的再分发说明沿用上游 **TBD**。原模块和 PICO 图片各自适用其权利方的条款。本仓库原创增量的授权见 [LICENSE](LICENSE)。

## 打包和导入

将构建好的 `Pico4SAFTExtTrackingModule.dll` 和本仓库的 `module.json` 放在 ZIP 根目录。在 VRCFaceTracking 的「官方模块库」中选择从 ZIP 安装模块。
