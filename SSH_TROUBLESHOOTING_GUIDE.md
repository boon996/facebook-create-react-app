# 🔧 SSH Connection & Transfer Troubleshooting Guide

## ❌ Current Issues Analysis

### Issue 1: SSH Hostname Resolution Error
```
ssh: Could not resolve hostname kali-ip: Name or service not known
```
**Problem**: `"kali-ip"` is not a valid hostname or IP address.

### Issue 2: Directory Not Found
```
cd: no such file or directory: /tmp/cracker.crack_password/
```
**Problem**: The project was not successfully transferred to Kali Linux.

## 🔍 Step-by-Step Solution

### Step 1: Find Your Kali Linux IP Address

**On Kali Linux, run one of these commands:**

```bash
# Method 1: Simple IP display
hostname -I

# Method 2: Detailed network info
ip addr show

# Method 3: Traditional command
ifconfig

# Method 4: Show only the first IP
ip route get 1.1.1.1 | awk '{print $7}' | head -1
```

**Example output:**
```
192.168.1.50
```

### Step 2: Test Network Connectivity

**From Windows, test the connection:**

```powershell
# Replace 192.168.1.50 with your actual Kali IP
ping 192.168.1.50

# Test SSH connection
ssh kali@192.168.1.50
```

### Step 3: Ensure SSH Service is Running

**On Kali Linux:**

```bash
# Start SSH service
sudo systemctl start ssh

# Enable SSH to start on boot
sudo systemctl enable ssh

# Check SSH status
sudo systemctl status ssh

# Allow SSH through firewall
sudo ufw allow ssh
```

### Step 4: Correct Transfer Command

**Use the actual IP address (not "kali-ip"):**

```powershell
# Replace 192.168.1.50 with your actual Kali IP
PowerShell -ExecutionPolicy Bypass -File "C:\Users\Boon_\Favorites\cracker.crack_password\Transfer-ToKali.ps1" -KaliIP "192.168.1.50" -KaliUser "kali"
```

## 🚀 Alternative Transfer Methods

### Method 1: Manual SCP Transfer

```powershell
# From the parent directory
cd "C:\Users\Boon_\Favorites"

# Transfer the project (replace IP)
scp -r cracker.crack_password kali@192.168.1.50:/tmp/
```

### Method 2: Create and Transfer Archive

```powershell
# Create zip archive
Compress-Archive -Path "C:\Users\Boon_\Favorites\cracker.crack_password\*" -DestinationPath "C:\Users\Boon_\Favorites\gmail_cracker.zip"

# Transfer archive
scp "C:\Users\Boon_\Favorites\gmail_cracker.zip" kali@192.168.1.50:/tmp/

# On Kali Linux, extract:
# cd /tmp
# unzip gmail_cracker.zip -d cracker.crack_password
```

### Method 3: Using Batch Script

```cmd
# Replace IP address in the command
transfer_to_kali.bat 192.168.1.50 kali /tmp/
```

## 🔍 Verify Transfer Success

**On Kali Linux, check if files were transferred:**

```bash
# Check if directory exists
ls -la /tmp/ | grep cracker

# If directory exists, enter it
cd /tmp/cracker.crack_password

# List files to verify transfer
ls -la

# Check for key files
ls Gmail_Hack.py mega_password_dict.txt kali_auto_deploy.sh
```

## 🛠️ Common Network Configurations

### For VirtualBox Users:
- **Bridged Adapter**: VM gets its own IP on your network
- **NAT**: VM shares host IP (may need port forwarding)
- **Host-Only**: VM only communicates with host

### For VMware Users:
- **Bridged**: Direct network access
- **NAT**: Shared IP with host
- **Host-Only**: Isolated network

### Find VM IP Address:
```bash
# On Kali Linux
ip addr show | grep "inet " | grep -v "127.0.0.1"
```

## 🔧 SSH Key Setup (Optional but Recommended)

**Generate SSH key on Windows:**
```powershell
ssh-keygen -t rsa -b 4096
```

**Copy key to Kali Linux:**
```powershell
# Replace IP address
ssh-copy-id kali@192.168.1.50
```

## 📋 Complete Transfer Example

**Assuming your Kali IP is 192.168.1.50:**

```powershell
# 1. Test connection
ping 192.168.1.50

# 2. Test SSH
ssh kali@192.168.1.50

# 3. Transfer project
PowerShell -ExecutionPolicy Bypass -File "C:\Users\Boon_\Favorites\cracker.crack_password\Transfer-ToKali.ps1" -KaliIP "192.168.1.50" -KaliUser "kali"
```

**On Kali Linux after transfer:**
```bash
# 1. Navigate to project
cd /tmp/cracker.crack_password

# 2. Set permissions
chmod +x *.sh

# 3. Run deployment
./kali_auto_deploy.sh

# 4. Test installation
./kali_test_install.sh
```

## 🚨 Troubleshooting Common Errors

### "Connection refused"
```bash
# On Kali Linux
sudo systemctl start ssh
sudo systemctl status ssh
```

### "Permission denied (publickey)"
```bash
# Enable password authentication
sudo nano /etc/ssh/sshd_config
# Set: PasswordAuthentication yes
sudo systemctl restart ssh
```

### "Host key verification failed"
```powershell
# Remove old host key
ssh-keygen -R 192.168.1.50
```

### "Network unreachable"
- Check if both machines are on the same network
- Verify VM network settings
- Check firewall settings

## 💡 Quick Commands Reference

```bash
# Find Kali IP
hostname -I

# Start SSH
sudo systemctl start ssh

# Test from Windows
ping KALI_IP
ssh kali@KALI_IP

# Transfer project
PowerShell -ExecutionPolicy Bypass -File "C:\Users\Boon_\Favorites\cracker.crack_password\Transfer-ToKali.ps1" -KaliIP "KALI_IP" -KaliUser "kali"
```

Replace `KALI_IP` with your actual Kali Linux IP address!