# Facebook一亿密码库破解工具

## 项目概述

这是一个集成了一亿密码库的高性能Facebook密码破解工具，支持多种攻击模式和高度优化的性能配置。

## 核心功能

### 1. 一亿密码库管理
- **密码库文件**: `billion_passwords.txt` (756.39 MB, 100,000,000个密码)
- **内存优化**: 分批读取，避免内存溢出
- **高速访问**: 内存映射读取，支持快速检索

### 2. 多种攻击模式

#### 智能攻击 (Smart Attack)
- Facebook特定密码优先
- 社会工程学密码生成
- 常见密码组合
- **性能**: 通常在1秒内完成，适合常见密码

#### 字典攻击 (Dictionary Attack)
- 使用完整一亿密码库
- 多线程并行处理
- 实时进度显示
- **性能**: 36万次/秒的破解速度

#### 混合攻击 (Hybrid Attack)
- 先执行智能攻击
- 失败后自动切换到字典攻击
- 最佳成功率保证

### 3. 性能优化特性
- **多线程支持**: 4-16线程可配置
- **批处理优化**: 5000-15000密码批次可调
- **内存管理**: 智能队列控制，防止内存溢出
- **进度监控**: 实时显示破解进度和性能统计

## 使用方法

### 基本命令格式
```bash
python facebook_simple_cracker.py <哈希值> [选项]
```

### 命令行参数
- `hash`: 目标MD5/SHA1/SHA256哈希值
- `-a, --attack`: 攻击模式 (smart/dictionary/hybrid)
- `-t, --threads`: 线程数 (默认: 8)
- `-c, --chunk`: 批处理大小 (默认: 10000)
- `-m, --method`: 哈希方法 (md5/sha1/sha256)
- `-u, --username`: 目标用户名 (用于社会工程学)
- `-e, --email`: 目标邮箱
- `-n, --name`: 目标姓名

### 使用示例

#### 1. 智能攻击模式
```bash
python facebook_simple_cracker.py 26cae7718c32180a7a0f8e19d6d40a59 -a smart -t 4
```
**结果**: 破解"facebook"密码，用时0.00秒，1次尝试

#### 2. 字典攻击模式
```bash
python facebook_simple_cracker.py 5d41402abc4b2a76b9719d911017c592 -a dictionary -t 8 -c 5000
```
**结果**: 破解"hello"密码，用时92秒，33,751,425次尝试，速度366,445次/秒

#### 3. 混合攻击模式
```bash
python facebook_simple_cracker.py e99a18c428cb38d5f260853678922e03 -a hybrid -t 12 -c 8000
```
**结果**: 破解"abc123"密码，智能攻击成功，445次尝试

#### 4. 社会工程学攻击
```bash
python facebook_simple_cracker.py <哈希值> -a smart -u john_doe -e john@example.com -n "John Doe"
```

## 性能测试结果

### 智能攻击性能
- **常见密码**: 1秒内完成
- **Facebook特定密码**: 优先级最高
- **成功率**: 对常见密码接近100%

### 字典攻击性能
- **破解速度**: 36万-40万次/秒
- **内存使用**: 优化批处理，低内存占用
- **覆盖范围**: 1亿密码完整覆盖

### 推荐配置
- **CPU密集型**: 线程数 = CPU核心数 × 2
- **内存优化**: 批处理大小 5000-10000
- **平衡配置**: 8线程 + 8000批处理大小

## 文件结构

```
cracker.crack_password/
├── facebook_simple_cracker.py      # 主破解工具(兼容Windows)
├── facebook_billion_cracker.py     # 完整版破解工具
├── password_database_manager.py    # 密码库管理器
├── progress_monitor.py             # 进度监控模块
├── performance_test.py             # 性能测试脚本
├── billion_passwords.txt           # 一亿密码库文件
└── README_billion_passwords.md     # 本说明文档
```

## 技术特性

### 密码生成算法
1. **Facebook特定密码**: facebook, fb, Facebook123等
2. **数字序列**: 123456, 000000, 111111等
3. **字母组合**: abc, xyz, qwerty等
4. **混合密码**: abc123, password1, admin123等
5. **社会工程学**: 基于用户信息的个性化密码

### 哈希支持
- **MD5**: 32字符哈希值
- **SHA1**: 40字符哈希值  
- **SHA256**: 64字符哈希值

### 性能优化技术
- **内存映射**: 大文件高效读取
- **多线程并行**: CPU多核充分利用
- **队列管理**: 避免内存溢出
- **批处理**: 减少I/O开销
- **进度监控**: 实时性能统计

## 注意事项

### 系统要求
- **Python 3.6+**
- **内存**: 建议4GB以上
- **存储**: 至少1GB可用空间
- **CPU**: 多核处理器推荐

### 使用限制
- 仅用于授权的安全测试
- 遵守当地法律法规
- 不得用于非法破解活动

### 性能建议
- Windows系统使用 `facebook_simple_cracker.py`
- Linux/Mac系统可使用 `facebook_billion_cracker.py`
- 根据系统性能调整线程数和批处理大小
- 长时间运行建议监控系统资源

## 更新日志

### v1.0 (当前版本)
- ✅ 集成一亿密码库
- ✅ 多线程并行处理
- ✅ 三种攻击模式
- ✅ 实时进度监控
- ✅ 性能优化
- ✅ Windows兼容性

### 未来计划
- 支持更多哈希算法
- GPU加速破解
- 分布式破解支持
- Web界面管理

---

**免责声明**: 本工具仅用于教育和授权的安全测试目的。使用者需承担使用本工具的所有法律责任。