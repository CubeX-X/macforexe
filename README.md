# Mac运行EXE程序工具

这是一个简单的工具，允许用户在Mac系统上通过Wine运行Windows的EXE程序。它提供了一个图形界面，方便用户选择EXE文件并运行它们。

## 功能特点

- 简单直观的图形界面
- 自动检测Wine安装状态
- 提供Wine安装指南
- 支持自定义Wine前缀目录
- 运行日志实时显示

## 系统要求

- macOS操作系统
- Python 3.6 或更高版本
- Wine（程序会检查并提供安装指导）

## 安装步骤

### 1. 安装Python（如果尚未安装）

可以从[Python官网](https://www.python.org/downloads/mac-osx/)下载并安装Python，或者使用Homebrew安装：

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install python
```

### 2. 安装Wine（必需）

通过Homebrew安装Wine：

```bash
brew install --cask wine-stable
```

或者从[WineBottler官网](https://winebottler.kronenberg.org/)下载并安装。

### 3. 运行程序

打开终端，导航到程序所在目录，然后运行：

```bash
python3 mac_exe_runner.py
```

或者直接双击Python文件（如果您的系统已正确配置Python文件的打开方式）。

## 使用方法

1. 确保已安装Wine（程序会自动检测）
2. 点击"浏览"按钮选择要运行的EXE文件
3. 可选：设置自定义Wine前缀目录（默认为`~/.wine`）
4. 点击"运行程序"按钮启动EXE文件
5. 在下方日志窗口查看运行状态

## 注意事项

- 并非所有Windows程序都能在Wine下完美运行
- 某些程序可能需要特定版本的Wine或额外配置
- 对于复杂程序，可能需要安装特定的Windows组件（如.NET Framework）
- 程序运行时产生的日志保存在`mac_exe_runner.log`文件中

## 故障排除

### 程序无法启动

- 确保已正确安装Wine
- 尝试使用不同版本的Wine
- 检查EXE文件是否完整且未损坏

### Wine安装失败

- 确保您的Mac系统版本与Wine兼容
- 尝试使用官方WineBottler安装包
- 查看Homebrew的错误信息以获取更多帮助

### 程序运行出错

- 检查日志窗口中的错误信息
- 尝试使用不同的Wine前缀目录
- 某些程序可能需要在终端中使用特定参数运行

## 许可证

本项目采用MIT许可证。

## 免责声明

本工具仅提供Wine的图形界面包装，不对Wine本身的功能或兼容性提供保证。使用本工具时请遵守相关软件的许可协议。