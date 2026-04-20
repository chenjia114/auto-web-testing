# 输出格式约定

## 目标

日志的目标不是“看起来很多”，而是失败后能快速回答下面几个问题：
- 点没点到？
- 请求有没有发出去？
- 后端回了什么？
- 页面有没有弹提示？
- 当前页面到底显示了什么？

## 推荐前缀

- `REQ`：请求方法 + URL
- `REQ_BODY`：请求体片段
- `RES`：响应状态 + URL
- `RES_BODY`：响应体片段
- `CONSOLE`：浏览器控制台输出
- `DIALOG`：alert / confirm / prompt
- `SNAPSHOT`：页面文本或关键状态快照
- `ASSERT`：关键断言结果

## 示例

```text
REQ POST http://127.0.0.1:8081/api/posts
REQ_BODY {"title":"自测标题"}
RES 200 http://127.0.0.1:8081/api/posts
RES_BODY {"success":true,"id":"123"}
CONSOLE log publish started
SNAPSHOT 页面文本前500字: ...
ASSERT 发布成功文案已出现
```

## 建议规则

1. 响应体只截前几百到一千个字符，避免日志爆炸
2. 页面文本只保留前若干字，足够看状态即可
3. 关键请求一定要有 `REQ` 和 `RES` 成对记录
4. 如果脚本会操作删除、提交这类危险动作，日志里要写清是哪一步触发的

## 输出文件建议

可以按脚本名一一对应：
- `create_post_smoke_test_output.txt`
- `admin_smoke_test_output.txt`
- `admin_comment_delete_probe.txt`

这样回看时最直观。