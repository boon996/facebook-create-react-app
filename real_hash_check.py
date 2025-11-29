#!/usr/bin/env python3
import hashlib

def hash_password(password, method='md5'):
    """计算密码的哈希值"""
    if method.lower() == 'md5':
        return hashlib.md5(password.encode()).hexdigest()
    elif method.lower() == 'sha1':
        return hashlib.sha1(password.encode()).hexdigest()
    elif method.lower() == 'sha256':
        return hashlib.sha256(password.encode()).hexdigest()

def test_common_passwords():
    """测试常见密码"""
    target_hash = "26cae7718c32180a7a0f8e19d6d40a59"
    
    # 常见密码列表
    common_passwords = [
        "123456", "password", "123456789", "12345678", "12345",
        "1234567", "1234567890", "qwerty", "abc123", "111111",
        "123123", "admin", "letmein", "welcome", "monkey",
        "dragon", "master", "sunshine", "princess", "football",
        "charlie", "aa123456", "donald", "password1", "qwerty123",
        "facebook", "Facebook", "FACEBOOK", "face", "book",
        "social", "login", "user", "test", "demo",
        # 数字组合
        "0000", "1111", "2222", "3333", "4444", "5555",
        "6666", "7777", "8888", "9999", "0123", "1234",
        # 字母组合
        "a", "b", "c", "d", "e", "f", "g", "h", "i", "j",
        "aa", "bb", "cc", "dd", "ee", "ff", "gg", "hh",
        "aaa", "bbb", "ccc", "ddd", "eee", "fff",
        # 空密码
        "", " ",
        # 特殊字符
        "!", "@", "#", "$", "%", "^", "&", "*", "(", ")",
        "!@#", "123!", "abc!", "test123", "admin123"
    ]
    
    print(f"🎯 目标哈希: {target_hash}")
    print("🔍 测试常见密码...")
    print("=" * 50)
    
    for i, password in enumerate(common_passwords, 1):
        hash_result = hash_password(password)
        print(f"{i:3d}. '{password}' -> {hash_result}")
        
        if hash_result == target_hash:
            print(f"\n🎉 找到匹配！")
            print(f"🔑 密码: '{password}'")
            print(f"📍 位置: 第 {i} 个")
            return password
    
    print("\n❌ 在常见密码中未找到匹配")
    return None

def brute_force_short():
    """暴力破解短密码"""
    target_hash = "26cae7718c32180a7a0f8e19d6d40a59"
    
    print("\n🔨 开始暴力破解短密码...")
    
    # 单字符
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
    
    for char in chars:
        hash_result = hash_password(char)
        if hash_result == target_hash:
            print(f"🎉 找到匹配！密码: '{char}'")
            return char
    
    # 两字符组合（部分）
    for char1 in "abcdefghijklmnopqrstuvwxyz0123456789":
        for char2 in "abcdefghijklmnopqrstuvwxyz0123456789":
            password = char1 + char2
            hash_result = hash_password(password)
            if hash_result == target_hash:
                print(f"🎉 找到匹配！密码: '{password}'")
                return password
    
    print("❌ 暴力破解未找到匹配")
    return None

if __name__ == "__main__":
    print("🔍 真实哈希验证工具")
    print("=" * 50)
    
    # 首先验证 facebook 的哈希
    facebook_hash = hash_password("facebook")
    print(f"验证: 'facebook' -> {facebook_hash}")
    
    # 测试常见密码
    result = test_common_passwords()
    
    if not result:
        # 如果没找到，尝试暴力破解
        result = brute_force_short()
    
    if result:
        print(f"\n✅ 最终结果: 密码是 '{result}'")
    else:
        print("\n❌ 无法找到对应的密码")