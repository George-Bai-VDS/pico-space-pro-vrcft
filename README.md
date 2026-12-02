# PICO Space Pro support for VRCFaceTracking

[简体中文](README.zh-CN.md)

A compatibility patch for [PicoStreamingAssistantFTUDP 1.6.0](https://github.com/regzo2/PicoStreamingAssistantFTUDP/releases/tag/1.6.0). Tested with PICO Space Pro, PICO Connect TMP, and VRCFaceTracking 5.1.1.

## Recommended PICO Connect setup

1. In **PICO Connect**, select **VRCFT Compatibility Mode** for face tracking before starting PCVR streaming. This is the recommended mode for this patch. It uses the legacy face-tracking transfer protocol, whose configuration value is `faceTrackingTransferProtocol = 2`.
2. Connect the headset through PICO Connect and enter SteamVR, then start VRCFaceTracking. The VRCFT home page should show **PICO Space Pro** with eye and face tracking active.
3. Enable OSC in VRChat and use an avatar with VRCFT support. If VRCFT stays on **Loading** for the avatar after a restart, switch avatars to send a fresh OSC avatar-change event.

## Apply and build

The full module source is included in this repository. [Download the installable ZIP](https://github.com/George-Bai-VDS/pico-space-pro-vrcft/releases/latest).

Build the project in `PicoStreamingAssistantFTUDP/PicoStreamingAssistantFTUDP` for .NET 7. Set the MSBuild property `VrcftDirectory` to the directory containing the VRCFaceTracking 5.1.1 assemblies. Set `ContinuousIntegrationBuild=true` to skip copying the build into AppData. Use a local module ID when packaging a build for an older VRCFT installation, so the official registry update does not replace it with a newer incompatible build.

To display the PICO website's product-menu thumbnail, download the official WebP and run `python make-space-pro-icon.py product.webp <module-directory>/Assets/space-pro-hmd.png` with Pillow installed. This image is optional. [PICO website](https://www.picoxr.com/cn/) · [Official thumbnail](https://p3-pico-cn-website.byteimg.com/tos-cn-i-y3bn5ald6o/pico_website_new/products/pico-space-pro-1201.png~tplv-y3bn5ald6o-webp.webp)

Redistribution terms for the combined module follow upstream **TBD**. The original module and PICO artwork remain subject to their respective owners' terms. See [LICENSE](LICENSE) for the original additions in this repository.

## Package the module

Put the built `Pico4SAFTExtTrackingModule.dll` and the included `module.json` at the root of a ZIP file. In VRCFaceTracking, open **Module Registry** and choose **Install Module from ZIP**.
