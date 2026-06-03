# initialize_project.py
import os
import platform
import subprocess
import sys
import venv

def run_command(command, cwd=None):
    """运行命令并检查错误"""
    try:
        result = subprocess.run(command, shell=True, cwd=cwd, check=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return result.stdout.decode('utf-8')
    except subprocess.CalledProcessError as e:
        print(f"错误: 命令 '{command}' 执行失败")
        print(f"stderr: {e.stderr.decode('utf-8')}")
        sys.exit(1)

def remove_venv():
    """删除虚拟环境"""
    try:
        print("正在删除虚拟环境...")
        if os.path.exists(".venv"):
            if platform.system() == "Windows":
                subprocess.run(["rmdir", "/s", "/q", ".venv"], shell=True)
            else:
                subprocess.run(["rm", "-rf", ".venv"])
            print("虚拟环境删除成功。")
        else:
            print("虚拟环境不存在。")
    except Exception as e:
        print(f"错误：删除虚拟环境时发生异常 - {str(e)}")
        sys.exit(1)


def check_uv_installed():
    """检查 uv 是否已安装"""
    try:
        subprocess.run(["uv", "--version"], check=True, 
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False
    except Exception as e:
        print(f"警告：检查 uv 安装时发生异常 - {str(e)}")
        return False

def install_uv():
    """安装 uv 工具"""
    try:
        print("正在安装 uv...")
        if sys.platform.startswith("win"):
            install_cmd = "pip install uv"
        else:
            install_cmd = "pip3 install uv"
        
        run_command(install_cmd)
        print("uv 安装完成!")
    except Exception as e:
        print(f"错误：安装 uv 时发生异常 - {str(e)}")
        sys.exit(1)

def create_uv_env():
    """创建虚拟环境"""
    try:
        print("正在创建虚拟环境...")
        run_command("uv venv")
        print("虚拟环境创建完成!")
    except Exception as e:
        print(f"错误：创建虚拟环境时发生异常 - {str(e)}")
        sys.exit(1)

def install_dependencies():
    """安装项目依赖"""
    try:
        print("正在安装项目依赖...")
        run_command("uv pip install -r pyproject.toml")
        print("依赖安装完成!")
    except Exception as e:
        print(f"错误：安装依赖时发生异常 - {str(e)}")
        sys.exit(1)

def main():
    """主函数"""
    try:
        print("开始初始化项目...")

        # 删除虚拟环境
        remove_venv()
        
        # 检查 uv 是否已安装
        if not check_uv_installed():
            print("未检测到 uv，正在安装...")
            install_uv()
        
        # 创建虚拟环境
        create_uv_env()
        
        # 安装依赖
        install_dependencies()
        
        print("\n项目初始化完成!")
        input("按任意键退出：")
        sys.exit(0)
    except Exception as e:
        print(f"错误：项目初始化过程中发生异常 - {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
