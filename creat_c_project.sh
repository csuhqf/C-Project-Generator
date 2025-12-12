#!/bin/bash

# =======================================================
# 极简 C++ 项目结构生成脚本 (修复 CMake 顺序 + 自动 LSP 配置)
# 用法: ./create_cpp_project_min.sh <ProjectName>
# =======================================================

if [ -z "$1" ]; then
    echo "使用方法: $0 <ProjectName>"
    exit 1
fi

PROJECT_NAME=$1
PROJECT_DIR="./$PROJECT_NAME"

if [ -d "$PROJECT_DIR" ]; then
    echo "错误: 目录 $PROJECT_DIR 已存在。"
    exit 1
fi

echo "🚀 正在创建 C++ 项目: $PROJECT_NAME"

# 1. 创建目录
mkdir -p "$PROJECT_DIR/src"
mkdir -p "$PROJECT_DIR/include"
mkdir -p "$PROJECT_DIR/build"
mkdir -p "$PROJECT_DIR/data"

# 2. 创建 .clang-format
echo -e '---
BasedOnStyle: LLVM
IndentWidth: 4
TabWidth: 4
UseTabs: Never
...
' > "$PROJECT_DIR/.clang-format"

# 3. 创建 CMakeLists.txt (使用你提供的最佳顺序)
# 注意: 下面的 \${} 是为了在生成的文件中保留变量原样，不被 shell 解析
cat << EOF > "$PROJECT_DIR/CMakeLists.txt"
cmake_minimum_required(VERSION 3.10)
project(${PROJECT_NAME} LANGUAGES CXX)

# 1. 基础设置放在最前面
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED True)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON) # 确保一开始就生效

# 2. 定义源文件
#set(SOURCE_FILES
#    src/main.cpp
#    # src/InSARPixel.cpp # <--- 等你创建了类文件后，取消这行的注释
#)
file(GLOB_RECURSE SOURCE_FILES CONFIGURE_DEPENDS "src/*.cpp")

# 3. 【关键】先创建可执行文件 (先出生)
add_executable(${PROJECT_NAME} \${SOURCE_FILES})

# 4. 【关键】再给它指定头文件路径 (后穿衣)
# 使用 \${CMAKE_SOURCE_DIR} 确保指向项目根目录下的 include
target_include_directories(${PROJECT_NAME} PUBLIC \${CMAKE_SOURCE_DIR}/include)
EOF

# 4. 创建 main.cpp
cat << EOF > "$PROJECT_DIR/src/main.cpp"
#include <iostream>
// #include "InSARPixel.hpp" 

int main() {
    std::cout << "Starting ${PROJECT_NAME}..." << std::endl;
    return 0;
}
EOF

# =======================================================
# 5. 自动初始化构建环境 (生成 compile_commands.json)
# =======================================================
echo "⚙️  正在初始化 CMake 环境 (为了 Neovim LSP)..."

cd "$PROJECT_DIR"
cd build

if cmake .. > /dev/null 2>&1; then
    echo "  [CMake 配置成功]"
else
    echo "  [警告: CMake 配置有误，请进入 build 目录手动检查]"
fi

cd ..

# 建立软链接，让 clangd 能找到配置
if [ -f "build/compile_commands.json" ]; then
    ln -sf build/compile_commands.json compile_commands.json
    echo "  [LSP 就绪: compile_commands.json 已链接]"
else
    echo "  [警告: 未生成 compile_commands.json]"
fi

echo ""
echo "✅ 项目 $PROJECT_NAME 已就绪！"
echo "-----------------------------------------------------------"
echo "1. cd $PROJECT_DIR"
echo "2. nvim src/main.cpp"
echo "-----------------------------------------------------------"