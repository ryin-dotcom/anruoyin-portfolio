# 安若愔 · 个人作品集

个人影像与三维设计作品展示网站，包含 10 个视频、1 张场景作品、封面海报和个人简历。

GitHub Actions 在构建时根据 `media-sources.json` 下载并校验媒体文件，随后将完整网站发布到 GitHub Pages。发布后的访问和播放使用本站相对路径，不依赖原网站运行。

入口和文案位于 `site/`。媒体的 SHA-256 校验值、原始下载地址及站内目标路径保存在 `media-sources.json`。原网站目前只作为构建素材来源；首次迁移完成前应保留该来源。

发布源应在仓库 Settings → Pages 中选择 GitHub Actions。后续提交会运行发布工作流，也可以手动运行 Publish portfolio。
