# 🔧 PowerShell参数绑定错误修复指南

## ❌ 当前错误
```
无法绑定参数，因为参数"KaliIP"被指定了多次
```

## 🎯 问题原因
这个错误通常由以下原因引起：
1. 在命令中重复指定了`-KaliIP`参数
2. 参数值包含特殊字符或空格
3. 命令语法不正确

## ✅ 正确的命令格式

### 标准格式
```powershell
PowerShell -ExecutionPolicy Bypass -File "C:\Users\Boon_\Favorites\cracker.crack_password\Transfer-ToKali.ps1" -KaliIP "你的IP地址" -KaliUser "kali"
```

### 示例命令
```powershell
# 示例1：使用192.168.1.50作为IP
PowerShell -ExecutionPolicy Bypass -File "C:\Users\Boon_\Favorites\cracker.crack_password\Transfer-ToKali.ps1" -KaliIP "192.168.1.50" -KaliUser "kali"

# 示例2：使用10.0.2.15作为IP
PowerShell -ExecutionPolicy Bypass -File "C:\Users\Boon_\Favorites\cracker.crack_password\Transfer-ToKali.ps1" -KaliIP "10.0.2.15" -KaliUser "kali"
```

## 🚨 常见错误示例

### ❌ 错误1：重复参数
```powershell
# 错误 - 不要这样做
PowerShell -File Transfer-ToKali.ps1 -KaliIP 192.168.1.50 -KaliIP 192.168.1.50 -KaliUser kali
```

### ❌ 错误2：缺少引号
```powershell
# 错误 - IP地址应该用引号包围
PowerShell -File Transfer-ToKali.ps1 -KaliIP 192.168.1.50 -KaliUser kali
```

### ❌ 错误3：参数顺序错误
```powershell
# 错误 - 参数位置不正确
PowerShell -KaliIP "192.168.1.50" -File Transfer-ToKali.ps1 -KaliUser "kali"
```

## 🔍 调试步骤

### 步骤1：检查你的命令
确保你的命令格式完全匹配以下模板：
```powershell
PowerShell -ExecutionPolicy Bypass -File "完整路径\Transfer-ToKali.ps1" -KaliIP "IP地址" -KaliUser "用户名"
```

### 步骤2：验证IP地址
在Kali Linux上运行以下命令获取正确的IP：
```bash
hostname -I
```

### 步骤3：测试连接
```powershell
# 替换为你的实际IP地址
ping 你的IP地址
```

## 🎯 快速修复命令

### 方法1：直接在PowerShell中运行
```powershell
# 进入项目目录
cd "C:\Users\Boon_\Favorites\cracker.crack_password"

# 运行传输脚本（替换IP地址）
.\Transfer-ToKali.ps1 -KaliIP "你的IP地址" -KaliUser "kali"
```

### 方法2：使用完整路径
```powershell
# 一行命令（替换IP地址）
& "C:\Users\Boon_\Favorites\cracker.crack_password\Transfer-ToKali.ps1" -KaliIP "你的IP地址" -KaliUser "kali"
```

### 方法3：使用PowerShell.exe
```powershell
# 完整命令（替换IP地址）
PowerShell.exe -ExecutionPolicy Bypass -File "C:\Users\Boon_\Favorites\cracker.crack_password\Transfer-ToKali.ps1" -KaliIP "你的IP地址" -KaliUser "kali"
```

## 📋 检查清单

在运行命令前，确保：
- [ ] 你有Kali Linux的正确IP地址
- [ ] Kali Linux上SSH服务正在运行
- [ ] 命令中只指定了一次每个参数
- [ ] 所有参数值都用引号包围
- [ ] 文件路径是正确的

## 🔧 替代传输方法

如果PowerShell脚本继续出现问题，可以使用手动SCP传输：

```powershell
# 进入父目录
cd "C:\Users\Boon_\Favorites"

# 手动传输项目（替换IP地址）
scp -r cracker.crack_password kali@你的IP地址:/tmp/
```

## 💡 提示
- 确保IP地址格式正确（例如：192.168.1.50）
- 不要在IP地址中包含端口号
- 如果使用VM，确保网络设置为桥接模式
- 检查Windows防火墙设置

---
**记住**：用你从Kali Linux获取的实际IP地址替换"你的IP地址"！