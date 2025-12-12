# ---

**C++ Project Generator (C++ 项目生成器)**

这是一个轻量级的 C++ 项目脚手架工具，旨在快速生成符合现代标准的 C++ 项目结构。

提供了 **Bash** (Linux/macOS) 和 **Python** (跨平台/Windows) 两个版本，均能自动配置 CMake 构建系统，并为 **Neovim (LSP)** 开发环境做好即开即用的准备。

## **✨ 主要功能**

* **标准目录结构**：自动创建 src, include, build, data 目录。  
* **现代 CMake 配置**：  
  * 默认使用 C++17 标准。  
  * 自动扫描 src 下的所有 .cpp 文件 (无需手动添加)。  
  * 正确分离头文件路径 (target\_include\_directories)。  
* **LSP/Neovim 开箱即用**：  
  * 自动生成 compile\_commands.json。  
  * 自动建立软链接到项目根目录，确保 clangd 或 ccls 能立即工作。  
* **代码格式化**：预设 .clang-format (基于 LLVM 风格)。

## **🚀 快速开始**

请根据你的操作系统或偏好选择脚本。

### **方式一：Bash 脚本 (Linux / macOS 推荐)**

适用于 Unix-like 系统，速度快，依赖少。

1. **添加执行权限**：  
   Bash  
   chmod \+x creat\_c\_project.sh

2. **运行脚本**：  
   Bash  
   ./creat\_c\_project.sh MyAwesomeProject

### **方式二：Python 脚本 (跨平台 / Windows)**

适用于 Windows 或希望保持跨平台兼容性的场景。Python 版会自动处理 Windows 下软链接权限不足的问题（自动回退为复制文件）。

1. **运行脚本**：  
   Bash  
   python creat\_c\_project.py MyAwesomeProject

## ---

**📂 生成的项目结构**

运行脚本后，将生成以下目录结构：

Plaintext

MyAwesomeProject/  
├── build/                  \# CMake 构建中间文件  
├── data/                   \# 存放项目数据文件  
├── include/                \# 头文件 (.h / .hpp)  
├── src/                    \# 源文件 (.cpp)  
│   └── main.cpp            \# 自动生成的入口文件  
├── .clang-format           \# 代码格式化配置  
├── CMakeLists.txt          \# 现代 CMake 配置文件  
└── compile\_commands.json   \# (软链接) 用于 LSP 跳转和补全

## **⚙️ 详细特性说明**

### **1\. CMake 自动配置**

生成的 CMakeLists.txt 使用了 GLOB\_RECURSE 和 CONFIGURE\_DEPENDS。这意味着当你向 src/ 目录添加新的 .cpp 文件时，无需修改 CMake 文件，只需重新编译即可被识别。

### **2\. LSP (Language Server Protocol) 支持**

脚本在创建项目后，会立即在 build 目录下运行一次 cmake ..，生成 compile\_commands.json，并将其**软链接**（Python 版在 Windows 下可能为复制）到项目根目录。

这意味着你用 **Neovim** (配合 coc.nvim, nvim-lspconfig 等) 或 VSCode 打开项目时，**代码补全和跳转功能是立即生效的**。

### **3\. 构建与运行**

进入生成的项目目录后，你可以直接开始开发：

Bash

cd MyAwesomeProject

\# 编译  
cmake \--build build

\# 运行  
./build/MyAwesomeProject  \# Linux/macOS  
\# .\\build\\Debug\\MyAwesomeProject.exe \# Windows

## ---

**📝 依赖要求**

* **CMake**: 3.10 或更高版本。  
* **C++ 编译器**: GCC, Clang 或 MSVC。  
* **Python**: (仅使用 Python 脚本时需要) Python 3.6+。

## **许可证**

MIT License