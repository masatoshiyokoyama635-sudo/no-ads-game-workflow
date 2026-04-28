# 常见问题

## apktool 找不到或无法运行

确认 `tools/apktool.jar` 存在，并检查 Java：

```bash
java -version
java -jar tools/apktool.jar --version
```

## 回编译失败

可以尝试：

1. 删除 `work/` 临时目录后重试
2. 升级 apktool
3. 检查 APK 是否完整
4. 检查路径是否包含特殊权限问题

## 签名后无法安装

常见原因：

- 设备上已有同包名但不同签名的版本
- versionCode 比设备已安装版本低
- APK 签名方案不兼容
- 包名或 manifest 修改不完整

## 新版本启动崩溃

优先检查 native offset 是否变更。Unity IL2CPP 每次更新都可能移动方法地址。

## ADB 设备不可见

检查：

```bash
adb kill-server
adb start-server
adb devices
```

手机端需要打开 USB 调试，并确认授权弹窗。

## GitHub 上传后出现大文件警告

说明 `.gitignore` 没有提前生效，或者文件已经被加入 Git 历史。

推荐重新创建干净仓库，避免把 APK、工具包、反编译产物写入历史。
