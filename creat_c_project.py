import argparse
import os
import subprocess
import sys
from pathlib import Path

# =======================================================
# C++ 项目结构生成脚本 (Python 跨平台版)
# 功能：生成目录、CMakeLists.txt、.clang-format、main.cpp
#       自动初始化 CMake 并配置 LSP
# =======================================================


def create_file(path: Path, content: str):
    """辅助函数：写入文件"""
    try:
        path.write_text(content, encoding="utf-8")
        print(f"  [文件创建] {path.name}")
    except Exception as e:
        print(f"  [错误] 无法创建 {path.name}: {e}")


def main():
    # 1. 解析命令行参数
    parser = argparse.ArgumentParser(description="生成标准 C++ 工程结构 (CMake)")
    parser.add_argument("project_name", help="项目名称")
    args = parser.parse_args()

    project_name = args.project_name
    # 使用 pathlib 处理路径，自动适配 Windows/Linux
    base_dir = Path.cwd() / project_name

    # 2. 检查目录是否存在
    if base_dir.exists():
        print(f"❌ 错误: 目录 '{base_dir}' 已存在。请使用新的项目名称。")
        sys.exit(1)

    print(f"🚀 正在创建 C++ 项目: {project_name} ...")

    # 3. 创建目录结构
    dirs = ["src", "include", "build", "data"]
    for d in dirs:
        (base_dir / d).mkdir(parents=True, exist_ok=True)

    print("  [目录创建] src, include, build, data")

    # 4. 生成 .clang-format
    clang_format_content = """---
BasedOnStyle: LLVM
IndentWidth: 4
TabWidth: 4
UseTabs: Never
...
"""
    create_file(base_dir / ".clang-format", clang_format_content)

    # 5. 生成 CMakeLists.txt
    # 注意: Python f-string 中，{{ }} 表示字面量的花括号
    cmake_content = f"""cmake_minimum_required(VERSION 3.12)
project({project_name} LANGUAGES CXX)

# 1. 基础配置
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED True)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

# 2. 自动扫描源文件 (GLOB_RECURSE + CONFIGURE_DEPENDS)
file(GLOB_RECURSE SOURCE_FILES CONFIGURE_DEPENDS "src/*.cpp")

# 3. 创建可执行文件
add_executable({project_name} ${{SOURCE_FILES}})

# 4. 指定头文件路径
target_include_directories({project_name} PUBLIC ${{CMAKE_SOURCE_DIR}}/include)
"""
    create_file(base_dir / "CMakeLists.txt", cmake_content)

    # 6. 生成 src/main.cpp
    main_cpp_content = f"""#include <iostream>

int main() {{
    std::cout << "Starting {project_name}..." << std::endl;
    return 0;
}}
"""
    create_file(base_dir / "src/main.cpp", main_cpp_content)

    # 7. 自动初始化 CMake (跨平台调用)
    print("\n⚙️  正在初始化 CMake 环境 (生成 LSP 配置)...")

    build_dir = base_dir / "build"
    compile_commands_src = build_dir / "compile_commands.json"
    compile_commands_dst = base_dir / "compile_commands.json"

    try:
        # 跨平台调用 cmake，cwd 参数指定工作目录
        # subprocess.DEVNULL 用于隐藏输出
        subprocess.run(
            ["cmake", ".."],
            cwd=build_dir,
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        print("  [CMake] 配置成功")

        # 8. 处理 compile_commands.json 链接
        if compile_commands_src.exists():
            # 先删除旧的（如果有）
            if compile_commands_dst.exists():
                compile_commands_dst.unlink()

            try:
                # 尝试创建软链接
                compile_commands_dst.symlink_to(compile_commands_src)
                print("  [LSP] compile_commands.json 软链接已创建")
            except OSError:
                # Windows 上如果没有开发者模式权限，软链接可能会失败
                # 这里提供一个回退方案：直接复制文件，或者提示用户
                import shutil

                shutil.copy(compile_commands_src, compile_commands_dst)
                print("  [LSP] 软链接失败(权限不足)，已改为复制 compile_commands.json")
        else:
            print("  [警告] 未找到 compile_commands.json")

    except FileNotFoundError:
        print("  [错误] 未找到 'cmake' 命令。请确保已安装 CMake 并添加到环境变量。")
    except subprocess.CalledProcessError:
        print("  [错误] CMake 配置失败。请手动检查 build 目录。")
    except Exception as e:
        print(f"  [异常] {e}")

    # 9. 结束语
    print("\n✅ 项目已就绪！")
    print("-" * 50)
    print(f"1. cd {project_name}")
    print(f"2. nvim src/main.cpp")
    print("-" * 50)


if __name__ == "__main__":
    main()
