# 节目与文档的公开归档

[目录](../podcasts/README.md)链接到每期的中英文 Markdown。可以用 `rg -i -F '关键词' podcasts/` 全文搜索。

发布器只读取指定 pod2notion 机器人在指定群内成功送达的原稿与译稿。节目链接、音视频上传和文档都可以入档。每个文件都要与对应交付阶段的 BLAKE3 回执匹配。换声、重复发送和重试共用已有文稿。音频交付失败不会阻止已送达的双稿入档。

归档完整保留原文件的字节。如果两份稿件同语种，另用 HYMT 补齐另一种语言，保留原有的两份稿。语言标签优先取自记录的语言和自动翻译方向，旧记录缺少信息时按文字比例估计。每次发布按文稿内容确定目录，历史归档不随本地缓存清理而移除。发布过程不需要再次转录、配音或向群里重新发消息。

## 部署

**这个仓库公开可读。** 仅为已授权公开全文的群配置发布器。标题和 Markdown 中出现的内容也会公开。群号、机器人编号、回执、音频和本地日志不入库。

在运行 pod2notion 的用户下准备 Python 3.11 或以上、Git、已登录的 gh 和已配置的 hymt。将本仓库检出到 `~/rd/epistemic-radar`，另建专用的发布副本和环境。

```sh
cd ~/rd/epistemic-radar
v="$HOME/.local/share/epistemic-radar/podcasts-venv"
uv venv --python /usr/bin/python3 "$v"
uv pip install --python "$v/bin/python" blake3==1.0.12
"$v/bin/python" -m unittest discover -s tests -p 'test_*podcast*.py'
git clone --depth 1 --branch main https://github.com/RyderFreeman4Logos/epistemic-radar.git \
  ~/.local/state/epistemic-radar/podcasts-publish
```

创建仅本人可读写的 `~/.config/epistemic-radar/podcasts.toml`，将示例数字替换为实际的机器人编号和群号。机器人编号不需要附带令牌。

```toml
bot = 123456
chat = -123456
```

若希望转发文档时自动交付双稿和两份音频，在 pod2notion 的 `[telegram.doc]` 下将该群号加入 `full_delivery_chats`。默认自动中英互译。只交付一种文本的命令不会生成配对归档。

```sh
install -Dm644 -t ~/.config/systemd/user systemd/epistemic-radar-podcasts.{service,timer}
systemctl --user daemon-reload
systemctl --user enable --now epistemic-radar-podcasts.timer
journalctl --user -u epistemic-radar-podcasts.service -n 20
```

上次运行结束约两分钟后再次检查。仅当文件有变化时才提交。发布使用独立暂存区，与推文发布器共用推送锁。推送失败时保留现有公开版本，下次从 Git 与交付回执重新生成。无法核实的任务和补译失败的数量写入服务日志。
