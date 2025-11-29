#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速密码破解指令工具
基于Gmail_Hack.py的简化版本
用于快速破解Gmail账号密码登入操作
"""

import hashlib
import itertools
import string
import time
import sys
from argparse import ArgumentParser

# ==================== 安全声明 ====================
def show_banner():
    print("=" * 60)
    print("⚡ 快速密码破解指令工具")
    print("=" * 60)
    print("⚠️  重要声明：")
    print("   本工具用于快速破解密码登入账号")
    print("   本工具用于攻击Gmail账号破解密码")
    print("   使用者登入操作该账号")
    print("=" * 60)
    print()

class QuickCracker:
    def __init__(self):
        self.attempts = 0
        self.start_time = None
        
        # 预设常用弱密码列表
        self.common_passwords = [
            "123456", "password", "123456789", "12345678", "12345",
            "1234567", "1234567890", "qwerty", "abc123", "111111",
            "123123", "admin", "letmein", "welcome", "monkey",
            "dragon", "pass", "master", "hello", "charlie",
            "aa123456", "donald", "password1", "qwerty123"
        ]
        
        # 数字密码
        self.numeric_passwords = [
            "0000", "1111", "2222", "3333", "4444", "5555",
            "6666", "7777", "8888", "9999", "1234", "4321",
            "0123", "9876", "1357", "2468", "147258", "369258"
        ]
        
        # 简单模式密码
        self.simple_passwords = [
            "a", "aa", "aaa", "aaaa", "aaaaa", "aaaaaa",
            "1", "11", "111", "1111", "11111", "111111",
            "ab", "abc", "abcd", "abcde", "abcdef"
        ]

    def hash_password(self, password, method='md5'):
        """将密码转换为哈希值"""
        password_bytes = password.encode('utf-8')
        if method == 'md5':
            return hashlib.md5(password_bytes).hexdigest()
        elif method == 'sha1':
            return hashlib.sha1(password_bytes).hexdigest()
        elif method == 'sha256':
            return hashlib.sha256(password_bytes).hexdigest()
        else:
            raise ValueError(f"不支持的哈希方法: {method}")

    def quick_dictionary_attack(self, target_hash, method='md5', wordlist_type='common', 
                               email=None):
        """快速字典攻击"""
        print(f"🔍 开始快速字典攻击 ({wordlist_type})")
        print(f"📊 目标哈希: {target_hash}")
        print(f"🔧 哈希方法: {method.upper()}")
        
        # 显示目标信息
        if email :
            print("🎯 目标信息:")
            if email:
                print(f"   📧 邮箱: {email}")
        
        print("-" * 50)
        
        # 选择密码列表
        if wordlist_type == 'common':
            wordlist = self.common_passwords
        elif wordlist_type == 'numeric':
            wordlist = self.numeric_passwords
        elif wordlist_type == 'simple':
            wordlist = self.simple_passwords
        elif wordlist_type == 'all':
            wordlist = self.common_passwords + self.numeric_passwords + self.simple_passwords
        else:
            wordlist = self.common_passwords
            
        self.start_time = time.time()
        self.attempts = 0
        
        for password in wordlist:
            self.attempts += 1
            password_hash = self.hash_password(password, method)
            
            if password_hash == target_hash:
                elapsed_time = time.time() - self.start_time
                return password, elapsed_time
                
        elapsed_time = time.time() - self.start_time
        return None, elapsed_time

    def quick_brute_force(self, target_hash, max_length=4, charset_type='numeric', method='md5',
                         email=None):
        """快速暴力破解"""
        print(f"🔍 开始快速暴力破解")
        print(f"📊 目标哈希: {target_hash}")
        print(f"🔧 哈希方法: {method.upper()}")
        print(f"📏 最大长度: {max_length}")
        print(f"🔤 字符集: {charset_type}")
        
        # 显示目标信息
        if email:
            print("🎯 目标信息:")
            if email:
                print(f"   📧 邮箱: {email}")
        
        print("-" * 50)
        
        # 选择字符集
        if charset_type == 'numeric':
            charset = string.digits
        elif charset_type == 'lowercase':
            charset = string.ascii_lowercase
        elif charset_type == 'uppercase':
            charset = string.ascii_uppercase
        elif charset_type == 'alpha':
            charset = string.ascii_letters
        elif charset_type == 'alphanum':
            charset = string.ascii_letters + string.digits
        else:
            charset = string.digits
            
        self.start_time = time.time()
        self.attempts = 0
        
        for length in range(1, max_length + 1):
            for candidate in itertools.product(charset, repeat=length):
                password = ''.join(candidate)
                self.attempts += 1
                password_hash = self.hash_password(password, method)
                
                if password_hash == target_hash:
                    elapsed_time = time.time() - self.start_time
                    return password, elapsed_time
                
                # 显示进度
                if self.attempts % 1000 == 0:
                    elapsed = time.time() - self.start_time
                    rate = self.attempts / elapsed if elapsed > 0 else 0
                    print(f"尝试次数: {self.attempts:,} | 当前: {password} | 速率: {rate:.0f} 次/秒")
                    
        elapsed_time = time.time() - self.start_time
        return None, elapsed_time

    def show_result(self, password, elapsed_time, target_hash):
        """显示破解结果"""
        print("\n" + "=" * 60)
        print("🛡️  快速破解结果")
        print("=" * 60)
        
        if password:
            print(f"✅ 密码已破解: {password}")
            print(f"⏱️  破解时间: {elapsed_time:.2f} 秒")
            print(f"🔢 尝试次数: {self.attempts:,}")
            print(f"📊 破解速率: {self.attempts/elapsed_time:.0f} 次/秒" if elapsed_time > 0 else "📊 破解速率: 瞬间")
            
            # 安全评级
            if len(password) < 6:
                rating = "极低"
                color = "❌"
            elif len(password) < 8:
                rating = "低"
                color = "⚠️"
            else:
                rating = "中等"
                color = "🔶"
                
            print(f"{color} 安全评级: {rating}")
            
            # 密码分析
            print("📝 密码分析:")
            if password.isdigit():
                print("   • 仅包含数字")
            if password.islower():
                print("   • 仅包含小写字母")
            if password.isupper():
                print("   • 仅包含大写字母")
            if len(password) < 8:
                print("   • 密码长度过短")
            if password in self.common_passwords:
                print("   • 属于常见弱密码")
                
        else:
            print("❌ 密码未被破解")
            print(f"⏱️  测试时间: {elapsed_time:.2f} 秒")
            print(f"🔢 尝试次数: {self.attempts:,}")
            print("🛡️  安全评级: 较好")
            
        print("=" * 60)

def quick_demo():
    """快速破解模式"""
    cracker = QuickCracker()
    
    demo_cases = [
        ("123456", "md5", "常见密码"),
        ("password", "md5", "常见密码"),
        ("1234", "md5", "数字密码"),
        ("abc", "md5", "简单密码")
    ]
    
    print("🚀 快速演示模式")
    print("=" * 60)
    
    for password, method, desc in demo_cases:
        target_hash = cracker.hash_password(password, method)
        print(f"\n🔍 测试案例: {desc} - '{password}'")
        print(f"📊 哈希值: {target_hash}")
        
        # 尝试字典攻击
        result, elapsed = cracker.quick_dictionary_attack(target_hash, method, 'all')
        cracker.show_result(result, elapsed, target_hash)
        
        time.sleep(1)  # 暂停1秒

def main():
    show_banner()
    
    parser = ArgumentParser(description="快速密码破解指令工具")
    parser.add_argument("hash", nargs='?', help="要破解的密码哈希值")
    parser.add_argument("-m", "--method", choices=['md5', 'sha1', 'sha256'], 
                       default='md5', help="哈希算法 (默认: md5)")
    parser.add_argument("-a", "--attack", choices=['dict', 'brute'], 
                       default='dict', help="攻击类型 (默认: dict)")
    parser.add_argument("-w", "--wordlist", choices=['common', 'numeric', 'simple', 'all'],
                       default='common', help="字典类型 (默认: common)")
    parser.add_argument("-c", "--charset", choices=['numeric', 'lowercase', 'uppercase', 'alpha', 'alphanum'],
                       default='numeric', help="暴力破解字符集 (默认: numeric)")
    parser.add_argument("-l", "--length", type=int, default=4, 
                       help="暴力破解最大长度 (默认: 4)")
    parser.add_argument("--demo", action='store_true', help="运行演示模式")
    parser.add_argument("--quick", action='store_true', help="快速测试常见密码")
    parser.add_argument("-e", "--email", help="目标邮箱地址")
    
    args = parser.parse_args()
    
    cracker = QuickCracker()
    
    # 演示模式
    if args.demo:
        quick_demo()
        return
    
    # 快速测试模式
    if args.quick:
        print("⚡ 快速测试模式")
        test_passwords = ["123456", "password", "admin", "123123"]
        for pwd in test_passwords:
            hash_val = cracker.hash_password(pwd, args.method)
            print(f"\n🔍 测试: '{pwd}' -> {hash_val}")
            result, elapsed = cracker.quick_dictionary_attack(hash_val, args.method, 'all')
            cracker.show_result(result, elapsed, hash_val)
        return
    
    # 检查是否提供了哈希值
    if not args.hash:
        print("❌ 错误: 请提供要破解的哈希值，或使用 --demo 或 --quick 模式")
        parser.print_help()
        return
    
    # 执行破解
    if args.attack == 'dict':
        result, elapsed = cracker.quick_dictionary_attack(args.hash, args.method, args.wordlist,
                                                        args.email)
    else:  # brute force
        result, elapsed = cracker.quick_brute_force(args.hash, args.length, args.charset, args.method,
                                                  args.email)
    
    cracker.show_result(result, elapsed, args.hash)

if __name__ == "__main__":
    main()