# hello-tool

一个用来演示「**改代码 → 同步 GitHub → 自动编译 → 别人下载**」完整流程的小项目。

- 语言：Python 3.12
- 本地开发：VS Code
- 图形化同步：GitHub Desktop
- 自动编译 / 发布：GitHub Actions
- 产物：Windows 单文件 `hello-tool.exe`

## 现在就能用

```powershell
# 打招呼
python app.py --name 小明

# 加法
python app.py add 1 2

# 查看版本
python app.py --version
```

## 目录结构

```
hello-tool/
├─ app.py                     # 主程序
├─ tests/test_app.py          # 自动测试
├─ build.ps1                  # 本地一键编译
├─ release.ps1                # 一键发版（打标签 + 推送）
├─ .github/workflows/build.yml# 云端自动编译 + 发布
├─ .gitignore
├─ LICENSE
└─ README.md
```

## 日常开发流程

1. **改代码**：在 VS Code 里打开这个文件夹，改完保存。
2. **本地试运行**：终端执行 `python app.py --name 测试`，或在 VS Code 里按 `Ctrl+Shift+`` ` `` 打开终端。
3. **提交**：打开 GitHub Desktop，左下角填写 `Summary`（例如「修改问候语」），点 **Commit to main**。
4. **同步**：点右上角 **Push origin**，代码就上 GitHub 了。
5. **自动编译**：GitHub 上的 Actions 会自动跑测试并编译出 exe。

> 日常只需要记住两个按钮：**Commit to main** 和 **Push origin**。

## 本地编译 exe

```powershell
.\build.ps1
```

生成结果在 `dist\hello-tool.exe`，可以直接发给别人，双击就能运行（不需要装 Python）。

加 `-SkipTests` 可以跳过测试：

```powershell
.\build.ps1 -SkipTests
```

## 发布一个版本，给别人下载

1. 确认代码已经 Push 到 GitHub。
2. 打一个版本标签，例如 `v0.1.0`：
   - 最简单：在项目目录运行 `.\release.ps1 0.1.0`（自动推送 main 和标签）。
   - 图形界面：GitHub Desktop → 左侧 **History** → 右键最新提交 → **Create Tag…** → 输入 `v0.1.0` → 然后 **Push origin**（标签会一起推上去）。
   - 或命令行：`git tag v0.1.0`，然后 `git push origin v0.1.0`。
3. 推送标签后，GitHub Actions 会自动：
   - 运行测试
   - 用 PyInstaller 编译 `hello-tool.exe`
   - 创建 Release 并把 exe 挂上去
4. 别人打开 **Releases** 页面就能下载：

   `https://github.com/wenfuture2023/hello-tool/releases`

> 每次发版换一个新标签号（`v0.1.1`、`v0.2.0`……）即可。

## 第一次在这台电脑上使用

GitHub Desktop 已经装好，仓库也已经添加。以后打开 GitHub Desktop，在左侧选中 `hello-tool` 就能看到改动。

VS Code 打开仓库：

```powershell
code C:\Users\温雪汉\source\repos\hello-tool
```

## 许可

MIT，见 [LICENSE](LICENSE)。

## 新建项目（自动化）

这台电脑上已经准备好一个模板仓库。以后新建项目：

1. 双击桌面上的 **「新建 GitHub 项目」**
2. 输入项目名称，回车
3. 脚本会自动完成：复制模板 → 替换项目名 → 初始化 Git → 创建 GitHub 仓库 → 推送 → 打开 VS Code 和 GitHub Desktop

脚本位置：`C:\Users\温雪汉\bin\new-github-project.ps1`

