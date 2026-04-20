# auto web testing

这是一个把 **Chrome for Testing + Playwright Web 自测方法** 沉淀成可复用 skill 的独立仓库。

它不是某一个项目的私有脚本备份，而是一套可迁移的方法：
- 什么时候该写 smoke test
- 什么时候该写 probe script
- 脚本里该记录哪些日志
- 怎样把项目私有选择器和通用测试骨架拆开

## 仓库内容

- `SKILL.md`：真正给 Claude / agent 读取的 skill 主文件
- `docs/script-types.md`：脚本类型和使用场景
- `docs/output-format.md`：日志与输出规范
- `docs/adapting-to-a-project.md`：如何把方法接到你的项目
- `examples/create-post-smoke-test.py`：发帖 happy path 示例
- `examples/admin-smoke-test.py`：管理后台 happy path 示例
- `examples/admin-comment-delete-probe.py`：删除评论探针示例

## 适用场景

适合这类 Web 回归验证：
- 表单提交
- 图片上传
- 管理后台操作
- 浏览器里“点了像没反应”的交互问题
- 回归测试时需要同时抓请求、响应、控制台和页面文本

## 依赖前提

- 本地 dev server 已启动
- Python 可用
- Playwright 已安装
- 本机能访问 Chrome for Testing 二进制路径

## 推荐做法

1. 先为关键 happy path 写 smoke test
2. 对顽固问题单独补 probe script
3. 统一日志格式，保证每次失败都能留下证据
4. 把项目特有选择器、密码、URL 都放到脚本顶部配置区

## 输出约定

建议统一输出：
- `REQ` / `REQ_BODY`
- `RES` / `RES_BODY`
- `CONSOLE`
- `DIALOG`
- `SNAPSHOT`
- `ASSERT`

这样失败后不用靠回忆排查，而是直接看日志文件。

## 安装说明

这个仓库用于**托管与分享** skill 源文件。

如果以后要正式安装 skill，必须安装到**全局目录**，不能装进业务项目目录。
请使用带 `--global` 的安装方式，而不是放到某个项目里本地使用。

## 来源说明

本仓库的示例来自真实项目里已经验证过的三类资产：
- 发帖 smoke test
- 管理后台 smoke test
- 评论删除 probe script

它们已经做过整理，保留方法论与脚本结构，不直接绑定某个私有业务仓库。
