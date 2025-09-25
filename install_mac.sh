#!/bin/bash

# Mac EXE Runner 安装脚本
# 此脚本将安装必要的依赖并设置运行环境

echo "===================================="
echo "Mac运行EXE程序工具安装脚本"
echo "===================================="

# 检查是否为macOS
if [[ "$(uname)" != "Darwin" ]]; then
    echo "错误：此脚本仅适用于macOS系统。"
    exit 1
fi

# 检查Python是否已安装
if ! command -v python3 &> /dev/null; then
    echo "未检测到Python 3。正在安装..."
    
    # 检查Homebrew是否已安装
    if ! command -v brew &> /dev/null; then
        echo "未检测到Homebrew。正在安装Homebrew..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
        
        # 添加Homebrew到PATH
        echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
        eval "$(/opt/homebrew/bin/brew shellenv)"
    fi
    
    # 安装Python
    brew install python
else
    echo "Python 3 已安装: $(python3 --version)"
fi

# 检查Wine是否已安装
if ! command -v wine &> /dev/null; then
    echo "未检测到Wine。正在安装Wine Stable..."
    
    # 检查Homebrew是否已安装
    if ! command -v brew &> /dev/null; then
        echo "未检测到Homebrew。正在安装Homebrew..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
        
        # 添加Homebrew到PATH
        echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
        eval "$(/opt/homebrew/bin/brew shellenv)"
    fi
    
    # 安装Wine
    brew install --cask wine-stable
    
    if [ $? -ne 0 ]; then
        echo "Wine安装失败。请尝试手动安装："
        echo "1. 从 https://winebottler.kronenberg.org/ 下载WineBottler"
        echo "2. 按照安装向导进行安装"
    else
        echo "Wine已成功安装"
    fi
else
    echo "Wine 已安装: $(wine --version)"
fi

# 设置程序权限
echo "设置程序权限..."
chmod +x mac_exe_runner.py

# 创建桌面快捷方式
read -p "是否创建桌面快捷方式？(y/n): " create_shortcut
if [[ "$create_shortcut" == "y" || "$create_shortcut" == "Y" ]]; then
    # 创建AppleScript以运行Python程序
    cat > "Mac运行EXE程序.command" << 'EOF'
#!/bin/bash
cd "$(dirname "$0")"
python3 mac_exe_runner.py
EOF
    
    chmod +x "Mac运行EXE程序.command"
    
    # 复制到桌面
    cp "Mac运行EXE程序.command" "$HOME/Desktop/"
    
    echo "已在桌面创建快捷方式：Mac运行EXE程序.command"
    echo "注意：首次运行时，macOS可能会要求您授权。"
fi

echo "===================================="
echo "安装完成！"
echo "您可以通过以下方式运行程序："
echo "1. 双击桌面快捷方式（如果已创建）"
echo "2. 在终端中运行: python3 mac_exe_runner.py"
echo "===================================="

# 询问是否立即运行
read -p "是否立即运行程序？(y/n): " run_now
if [[ "$run_now" == "y" || "$run_now" == "Y" ]]; then
    python3 mac_exe_runner.py
fi