# 开发环境配置

本文档说明使用本工作流前需要准备的本地环境。

## 1. 系统

推荐使用：

- Windows 10 / Windows 11
- Git Bash 或 PowerShell

## 2. Java JDK

apktool 和签名工具都需要 Java。

推荐安装：

- JDK 17
- JDK 21

检查：

```bash
java -version
```

## 3. Python

推荐 Python 3.10 或更高版本。

检查：

```bash
python --version
```

## 4. Android Platform Tools

需要 `adb` 连接真机、安装 APK、查看日志。

检查：

```bash
adb version
adb devices
```

## 5. Git 与 GitHub CLI

用于版本管理和上传 GitHub。

检查：

```bash
git --version
gh --version
```

首次登录 GitHub CLI：

```bash
gh auth login
```

## 6. APK 工具

请自行下载并放入 `tools/` 目录：

```text
tools/
├── apktool.jar
├── uber-apk-signer.jar
└── il2cppdumper/
    └── Il2CppDumper.exe
```

## 7. 可选：Frida Gadget

如果需要在 APK 内嵌调试脚本，请自行下载对应 CPU 架构的 Frida Gadget。

常见 Android 设备使用：

```text
tools/frida-gadget-android-arm64.so
```

## 8. 路径建议

建议把项目和工具放在非系统盘，例如：

```text
E:\vis project\no-ads-game-workflow
```

这样可以避免 C 盘缓存和临时文件过大。
