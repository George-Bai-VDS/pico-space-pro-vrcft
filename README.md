# PICO Space Pro support for VRCFaceTracking

[简体中文](#简体中文) · [English](#english)

## 简体中文

此补丁基于 [PicoStreamingAssistantFTUDP 1.6.0](https://github.com/regzo2/PicoStreamingAssistantFTUDP/releases/tag/1.6.0)，已在 PICO Space Pro、PICO 互联（TMP）和 VRCFaceTracking 5.1.1 上测试。

1. 开始 PCVR 串流前，推荐在 **PICO 互联 → 面捕设置**选择 **VRCFT 兼容模式**。该模式使用旧版面捕协议，对应 `faceTrackingTransferProtocol = 2`。
2. 用 PICO 互联串流进入 SteamVR，再启动 VRCFaceTracking。
3. 在 VRChat 开启 OSC，换上支持 VRCFT 的角色。如果 VRCFT 重启后角色状态一直显示 `Loading`，切换一次角色即可重新发送 OSC 角色切换事件。

## English

This patch targets [PicoStreamingAssistantFTUDP 1.6.0](https://github.com/regzo2/PicoStreamingAssistantFTUDP/releases/tag/1.6.0). It was tested with PICO Space Pro, PICO Connect TMP, and VRCFaceTracking 5.1.1.

1. Before starting PCVR streaming, select **VRCFT Compatibility Mode** in the **PICO Connect** face tracking settings. This is the recommended mode for the patch. It uses the legacy transfer protocol (`faceTrackingTransferProtocol = 2`).
2. Connect through PICO Connect, enter SteamVR, then start VRCFaceTracking.
3. Enable OSC in VRChat and use a VRCFT-compatible avatar. If the avatar remains on `Loading` after a VRCFT restart, switch avatars to send a fresh OSC avatar-change event.

## Credits / 鸣谢

Space Pro patch: George-Bai-VDS. Original module: regzo2 and upstream contributors. [Official PICO product thumbnail](https://www.picoxr.com/cn/).
