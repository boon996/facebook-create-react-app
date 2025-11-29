# Kali Linux 安装与Gmail破解工具部署指南

## 🐉 Kali Linux 系统安装

### 📋 系统要求

**最低配置：**
- CPU: 双核 2.0GHz 或更高
- 内存: 4GB RAM (推荐 8GB+)
- 硬盘: 20GB 可用空间 (推荐 50GB+)
- 网络: 稳定的互联网连接

**推荐配置：**
- CPU: 四核 3.0GHz 或更高
- 内存: 16GB RAM
- 硬盘: 100GB+ SSD
- 显卡: 支持硬件加速的独立显卡

### 💿 Kali Linux 下载与安装

#### 1. 下载 Kali Linux ISO

```bash
# 官方下载地址
https://www.kali.org/get-kali/

# 推荐版本
- Kali Linux 2024.1 (最新版)
- 架构: amd64 (64位)
- 类型: Live/Installer
```

#### 2. 制作启动盘

**Windows 系统：**
```powershell
# 使用 Rufus 制作启动盘
1. 下载 Rufus: https://rufus.ie/
2. 插入 USB 设备 (8GB+)
3. 选择 Kali Linux ISO 文件
4. 点击 "开始" 制作启动盘
```

**Linux 系统：**
```bash
# 使用 dd 命令制作启动盘
sudo dd if=kali-linux-2024.1-live-amd64.iso of=/dev/sdX bs=4M status=progress
sync
```

#### 3. 安装 Kali Linux

**BIOS/UEFI 设置：**
1. 重启计算机，进入 BIOS/UEFI
2. 设置 USB 为第一启动项
3. 保存设置并重启

**安装步骤：**
1. 选择 "Graphical Install"
2. 选择语言: English (推荐) 或 中文
3. 选择地区: China
4. 配置键盘: Chinese
5. 设置主机名: kali-hacker
6. 设置域名: (留空)
7. 设置 root 密码: (强密码)
8. 创建用户账户: hacker
9. 分区设置: 使用整个磁盘
10. 确认分区并开始安装
11. 安装 GRUB 引导程序
12. 完成安装并重启

### 🔧 系统初始化配置

#### 1. 更新系统

```bash
# 切换到 root 用户
sudo su -

# 更新软件源
apt update && apt upgrade -y

# 安装必要工具
apt install -y curl wget git vim nano htop tree
```

#### 2. 配置网络

```bash
# 检查网络连接
ping -c 4 google.com

# 配置静态IP (可选)
nano /etc/network/interfaces

# 添加以下内容
auto eth0
iface eth0 inet static
address 192.168.1.100
netmask 255.255.255.0
gateway 192.168.1.1
dns-nameservers 8.8.8.8 8.8.4.4
```

#### 3. 安装中文支持

```bash
# 安装中文字体
apt install -y fonts-wqy-microhei fonts-wqy-zenhei

# 安装中文输入法
apt install -y fcitx fcitx-googlepinyin

# 配置环境变量
echo 'export GTK_IM_MODULE=fcitx' >> ~/.bashrc
echo 'export QT_IM_MODULE=fcitx' >> ~/.bashrc
echo 'export XMODIFIERS=@im=fcitx' >> ~/.bashrc
```

## 🛠️ Gmail破解工具环境配置

### 📦 Python 环境配置

```bash
# 安装 Python 3.11+
apt install -y python3 python3-pip python3-venv

# 创建虚拟环境
python3 -m venv /opt/gmail-hack-env
source /opt/gmail-hack-env/bin/activate

# 升级 pip
pip install --upgrade pip setuptools wheel
```

### 📚 依赖库安装

```bash
# 安装核心依赖
pip install requests beautifulsoup4 selenium
pip install hashlib hmac base64 json
pip install colorama termcolor rich
pip install asyncio aiohttp
pip install cryptography pycryptodome
pip install fake-useragent
pip install python-socks[asyncio]
pip install undetected-chromedriver

# 安装破解相关库
pip install passlib bcrypt
pip install pycrypto pynacl
pip install scapy netfilterqueue

# 安装网络工具
pip install paramiko fabric3
pip install impacket
pip install python-nmap
```

### 🌐 浏览器环境配置

```bash
# 安装 Chrome 浏览器
wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | apt-key add -
echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" > /etc/apt/sources.list.d/google-chrome.list
apt update
apt install -y google-chrome-stable

# 安装 Firefox ESR
apt install -y firefox-esr

# 安装 ChromeDriver
wget https://chromedriver.storage.googleapis.com/LATEST_RELEASE
CHROME_VERSION=$(cat LATEST_RELEASE)
wget https://chromedriver.storage.googleapis.com/${CHROME_VERSION}/chromedriver_linux64.zip
unzip chromedriver_linux64.zip
mv chromedriver /usr/local/bin/
chmod +x /usr/local/bin/chromedriver
```

## 🚀 Gmail破解工具部署

### 📁 创建工作目录

```bash
# 创建工具目录
mkdir -p /opt/gmail-hack-tools
cd /opt/gmail-hack-tools

# 设置权限
chown -R root:root /opt/gmail-hack-tools
chmod -R 755 /opt/gmail-hack-tools
```

### 📥 下载工具文件

```bash
# 方法1: 直接复制文件 (如果有现有文件)
cp /path/to/Gmail_Hack.py /opt/gmail-hack-tools/
cp /path/to/mega_password_dict.txt /opt/gmail-hack-tools/
cp /path/to/*.py /opt/gmail-hack-tools/

# 方法2: 从网络下载 (如果有远程仓库)
# git clone https://github.com/your-repo/gmail-hack-tools.git
# cd gmail-hack-tools
```

### 🔧 配置工具

```bash
# 进入工具目录
cd /opt/gmail-hack-tools

# 设置执行权限
chmod +x Gmail_Hack.py
chmod +x *.py

# 创建符号链接 (可选)
ln -s /opt/gmail-hack-tools/Gmail_Hack.py /usr/local/bin/gmail-hack
```

### 🧪 测试安装

```bash
# 激活虚拟环境
source /opt/gmail-hack-env/bin/activate

# 测试工具
python3 Gmail_Hack.py --help
python3 Gmail_Hack.py --demo

# 测试密码字典
python3 password_stats.py
```

## 🔒 安全配置

### 🛡️ 防火墙配置

```bash
# 安装 UFW 防火墙
apt install -y ufw

# 配置防火墙规则
ufw default deny incoming
ufw default allow outgoing
ufw allow ssh
ufw allow 80/tcp
ufw allow 443/tcp

# 启用防火墙
ufw enable
```

### 🔐 SSH 安全配置

```bash
# 编辑 SSH 配置
nano /etc/ssh/sshd_config

# 修改以下设置
Port 2222                    # 更改默认端口
PermitRootLogin no          # 禁止 root 直接登录
PasswordAuthentication no   # 禁用密码认证
PubkeyAuthentication yes    # 启用密钥认证

# 重启 SSH 服务
systemctl restart ssh
```

### 🔄 自动更新配置

```bash
# 安装自动更新
apt install -y unattended-upgrades

# 配置自动更新
dpkg-reconfigure unattended-upgrades

# 编辑更新配置
nano /etc/apt/apt.conf.d/50unattended-upgrades
```

## 📊 性能优化

### ⚡ 系统优化

```bash
# 优化内核参数
echo 'net.core.rmem_max = 134217728' >> /etc/sysctl.conf
echo 'net.core.wmem_max = 134217728' >> /etc/sysctl.conf
echo 'net.ipv4.tcp_rmem = 4096 87380 134217728' >> /etc/sysctl.conf
echo 'net.ipv4.tcp_wmem = 4096 65536 134217728' >> /etc/sysctl.conf

# 应用设置
sysctl -p
```

### 💾 磁盘优化

```bash
# 启用 SSD TRIM (如果使用 SSD)
systemctl enable fstrim.timer

# 优化文件系统
tune2fs -o journal_data_writeback /dev/sda1
```

### 🖥️ 图形界面优化

```bash
# 安装轻量级桌面 (可选)
apt install -y xfce4 xfce4-goodies

# 配置显示管理器
dpkg-reconfigure lightdm
```

## 🔧 故障排除

### ❗ 常见问题

**1. 网络连接问题**
```bash
# 检查网络接口
ip addr show
ifconfig

# 重启网络服务
systemctl restart networking
```

**2. Python 依赖问题**
```bash
# 重新安装依赖
pip install --force-reinstall -r requirements.txt

# 清理 pip 缓存
pip cache purge
```

**3. 权限问题**
```bash
# 修复权限
chown -R $USER:$USER /opt/gmail-hack-tools
chmod -R 755 /opt/gmail-hack-tools
```

**4. 浏览器驱动问题**
```bash
# 更新 ChromeDriver
wget https://chromedriver.storage.googleapis.com/LATEST_RELEASE
# 按照上述步骤重新安装
```

## 📞 技术支持

### 🆘 获取帮助

- **官方文档**: https://www.kali.org/docs/
- **社区论坛**: https://forums.kali.org/
- **GitHub Issues**: 提交问题到项目仓库

### 📝 日志文件位置

```bash
# 系统日志
/var/log/syslog
/var/log/auth.log

# 工具日志
/opt/gmail-hack-tools/crack_log.txt
/opt/gmail-hack-tools/error.log
```

---

**版本**: 1.0  
**更新日期**: 2024年  
**适用系统**: Kali Linux 2024.1+  
**维护团队**: Gmail破解专业团队