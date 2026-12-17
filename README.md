# hook-ai-detect 保活探针

定时（每 15 分钟）访问 WorkBuddy 发布链接，防止平台因闲置回收沙箱。

## 文件

- `probe.py`：探针脚本（Python 标准库，无需三方依赖）
- `.github/workflows/keepalive.yml`：GitHub Actions 定时工作流

## 怎么用（需要 GitHub 账号，免费即可）

1. 在 GitHub 新建一个仓库（公开或私有都行；公开仓库 Actions 免费额度不限）。
2. 把本目录下的 `probe.py` 和 `.github/workflows/keepalive.yml` 推送上去
   （注意 `.github` 是隐藏目录，要一起提交）。
3. 打开仓库的 `Actions` 页，启用 workflow。
4. 之后每 15 分钟 GitHub 会自动跑一次 `probe.py`；也可以在 Actions 页手动点
   `Run workflow` 立刻跑一次验证。

## 链接改了怎么办

`keepalive.yml` 里的 `KEEPALIVE_URL` 和 `probe.py` 里的默认 URL 都要改成新链接
（sharecode 参数别丢）。

## 注意

这是“提高存活概率”，不是平台承诺永不休眠。平台规则若变，保活可能失效——
正式长期对外展示仍建议迁到常驻服务器（把 `E:/hook_yolo/web_cloud` 拷过去跑
`python app.py`，加 systemd 自启即可）。
