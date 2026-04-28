# APK Patch Workflow Template

这是一个用于学习 Android APK 反编译、Unity IL2CPP 分析、脚本化重打包与本地调试的工作流模板。

> 本仓库不包含任何原始 APK、修改后 APK、商业游戏资源、签名密钥、反编译产物或第三方二进制工具。请仅在你拥有合法授权的应用、测试样本或自有项目上使用。

## 这个仓库提供什么

- 标准化 APK 分析与重打包目录结构
- apktool / uber-apk-signer / Il2CppDumper 的工作流说明
- Python 自动化脚本占位模板
- Unity IL2CPP offset 管理示例
- 可选 Frida Gadget 调试工作流说明
- GitHub 上传前的安全 `.gitignore`

## 不提供什么

- 不提供任何 APK 文件
- 不提供任何修改后的 APK
- 不提供商业应用资源
- 不提供签名 keystore
- 不提供第三方 jar/exe/so 二进制文件
- 不提供可直接侵犯第三方权益的成品包

## 开发环境要求

推荐环境：

- Windows 10 / Windows 11
- Git Bash 或 PowerShell
- Python 3.10+
- Java JDK 17 或 JDK 21
- Android Platform Tools，包含 `adb`
- Git
- GitHub CLI，包含 `gh`

检查命令：

```bash
java -version
python --version
adb version
git --version
gh --version
```

详细配置见：[`docs/environment.md`](docs/environment.md)

## 目录结构

```text
.
├── README.md
├── .gitignore
├── LICENSE
├── scripts/              # 构建、分析、同步脚本模板
├── tools/                # 外部工具放这里，但不提交到 Git
├── docs/                 # 使用文档
├── config/               # 示例配置
├── original_apk/         # 用户自行放入原始 APK，不提交到 Git
├── modded_apk/           # 构建输出目录，不提交到 Git
└── work/                 # 临时工作目录，不提交到 Git
```

## 快速开始

### 1. 克隆仓库

```bash
git clone <your-repo-url>
cd no-ads-game-workflow
```

### 2. 准备工具

请自行下载并放入 `tools/`：

```text
tools/
├── apktool.jar
├── uber-apk-signer.jar
└── il2cppdumper/
    └── Il2CppDumper.exe
```

如需 Frida Gadget，请自行下载目标架构版本并放入：

```text
tools/frida-gadget-android-arm64.so
```

### 3. 准备 APK

把你拥有授权的 APK 放入：

```text
original_apk/
```

例如：

```text
original_apk/app_v1.0.0.apk
```

### 4. 分析 IL2CPP offset

Unity IL2CPP 应用每个版本的 native offset 都可能变化。请不要直接复用旧版本 offset。

推荐流程：

1. 从 APK 中提取 `lib/arm64-v8a/libil2cpp.so`
2. 从 APK 中提取 `assets/bin/Data/Managed/Metadata/global-metadata.dat`
3. 使用 Il2CppDumper 生成 `dump.cs` 和 `script.json`
4. 定位你有授权测试的目标方法
5. 更新 `config/offsets.example.json` 的副本
6. 构建并真机验证

### 5. 运行构建脚本

普通构建模板：

```bash
python scripts/build.py original_apk/app_v1.0.0.apk
```

共存包构建模板：

```bash
python scripts/build_clone.py original_apk/app_v1.0.0.apk
```

带调试 Gadget 的共存包模板：

```bash
python scripts/build_clone.py original_apk/app_v1.0.0.apk --with-gadget
```

输出目录：

```text
modded_apk/
```

## 真机测试

```bash
adb devices
adb install -r modded_apk/your_output.apk
adb logcat
```

## 常见问题

### apktool 回编译失败

请检查：

- Java 版本是否正常
- apktool 版本是否足够新
- APK 是否完整
- `work/` 临时目录是否需要清理后重试

### 签名失败

请检查：

- `uber-apk-signer.jar` 是否存在
- Java 是否可运行
- 输出目录是否可写
- 是否误提交或误删除了 keystore

### 安装失败

常见原因：

- 包名冲突
- 签名不一致
- versionCode 降级
- ABI 不匹配
- 设备已有同包名但不同签名的旧版本

### 新版本闪退

最常见原因是 offset 变了。每次 APK 更新后，都应重新 dump、重新定位、重新验证。

## GitHub 上传

首次上传示例：

```bash
git init
git add README.md .gitignore LICENSE scripts docs config original_apk/.gitkeep modded_apk/.gitkeep work/.gitkeep tools/.gitkeep
git commit -m "docs: add APK workflow template"
gh auth login
gh repo create no-ads-game-workflow --private --source=. --remote=origin --push
```

确认没有敏感文件后，可以再改为公开仓库。

## 法律与使用限制

本项目仅用于学习、研究、自动化构建流程和授权测试。请勿用于绕过付费机制、侵犯版权、分发修改版商业应用或违反目标应用服务条款。

使用者需自行确保拥有目标 APK、资源、调试环境和测试行为的合法授权。

## License

本仓库中的脚本模板和文档按 `LICENSE` 授权。第三方工具请遵守各自项目的许可证。
