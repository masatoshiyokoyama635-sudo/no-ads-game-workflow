# 工作流说明

本工作流适合授权 APK 分析、Unity IL2CPP 学习、自动化重打包和本地调试。

## 标准流程

### 1. 准备原始 APK

把你拥有授权的 APK 放到：

```text
original_apk/
```

不要把 APK 提交到 GitHub。

### 2. 反编译 APK

使用 apktool 反编译到 `work/` 目录。

示例：

```bash
java -jar tools/apktool.jar d original_apk/app.apk -o work/decompiled -f
```

### 3. 提取 IL2CPP 文件

Unity IL2CPP 项目通常需要分析：

```text
lib/arm64-v8a/libil2cpp.so
assets/bin/Data/Managed/Metadata/global-metadata.dat
```

### 4. 使用 Il2CppDumper

用 Il2CppDumper 生成：

```text
dump.cs
script.json
stringliteral.json
```

然后在 dump 结果中定位你有授权测试的目标方法。

### 5. 更新 offset 配置

不要直接修改示例文件。复制一份自己的配置：

```bash
cp config/offsets.example.json config/offsets.local.json
```

`offsets.local.json` 建议不要提交到公共仓库。

### 6. 执行补丁和重打包

普通构建：

```bash
python scripts/build.py original_apk/app.apk
```

共存包构建：

```bash
python scripts/build_clone.py original_apk/app.apk
```

带 Gadget 调试构建：

```bash
python scripts/build_clone.py original_apk/app.apk --with-gadget
```

### 7. 安装验证

```bash
adb install -r modded_apk/your_output.apk
adb logcat
```

## 版本更新原则

每次 APK 更新后，都应该重新执行：

1. 提取 `libil2cpp.so`
2. 提取 `global-metadata.dat`
3. 重新跑 Il2CppDumper
4. 重新确认 offset
5. 构建
6. 真机验证

不要假设新版本 offset 与旧版本相同。

## 上传 GitHub 前检查

上传前请确认：

- 没有 APK
- 没有 keystore
- 没有 jar/exe/so 第三方二进制
- 没有反编译产物
- 没有个人路径、账号、设备日志
- 没有商业应用资源

推荐先创建 private 仓库，确认无误后再公开。
