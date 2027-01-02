# 节目与文档的公开归档

[目录](../podcasts/README.md)链接到每期的中英文 Markdown。可以用 `rg -i -F '关键词' podcasts/` 全文搜索。

双稿归档只读取指定 pod2notion 机器人在指定群内成功送达的原稿与译稿。节目链接、音视频上传和文档都可以入档。每个文件都要与对应交付阶段的 BLAKE3 回执匹配。换声、重复发送和重试共用已有文稿。音频交付失败不会阻止已送达的双稿入档。

归档完整保留原文件的字节。如果两份稿件同语种，另用 HYMT 补齐另一种语言，保留原有的两份稿。语言标签优先取自记录的语言和自动翻译方向，旧记录缺少信息时按文字比例估计。每次发布按文稿内容确定目录，历史归档不随本地缓存清理而移除。发布过程不需要再次转录、配音或向群里重新发消息。

## 分类文件

[文件目录](../podcast-files/README.md)按交付类型列出原稿、译稿、英文字幕、中文字幕、节目原声、文档原文朗读、译文配音、换声版和合成配音。分段顺序与机器人实际发送的顺序一致。每项附带 SHA-256 的前 12 位，方便区分同一标题的多个版本。已经归档的文稿直接复用，单独交付的 Markdown 和 SRT 按原字节保留。音频链接直接下载 GitHub Release 附件，克隆仓库无需下载音频。

定时任务从交付回执补齐历史版本。重发时机器人会重置当前交付标记，已完成任务里保留文件 ID 的历史交付仍按当时的校验值匹配。原文件已丢失且没有经核验的恢复副本时，日志中的 `unmatched` 计数会增加。已发布目录中的归档标记用于跳过已核验的条目。清理本机缓存不会删除已发布的历史文件。

音频先按内容命名，在 `podcast-audio-001` 等 Release 中按批上传。每个 Release 最多存放 990 个文件。上传后先核对 GitHub 返回的 SHA-256，再将链接写入目录。上传期间不持有共享的 Git 推送锁。网络中断时保留已核实的链接，下一轮继续补齐。请保留这些 Release 及附件。

## 部署

**这个仓库公开可读。** 仅为已获公开授权的群启用对应功能。标题与文件中的全部内容也会公开。群号、机器人编号、交付回执、处理中间文件与本地日志都不入库。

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
# 仅在允许公开该群的所有历史与未来交付文件时开启。
publish_files = true
```

不设置 `publish_files` 时只归档双稿。开启后，运行账户还需有创建 Release 并上传附件的权限。执行下列检查只会核对本地的交付文件。仅在需要单独预上传音频时才追加 `--preupload`，该选项会直接将已核验的群音频公开。正常部署只需安装原来的定时任务。

```sh
"$v/bin/python" -m tools.podcast_files
```

若希望转发文档时自动交付双稿和两份音频，在 pod2notion 的 `[telegram.doc]` 下将该群号加入 `full_delivery_chats`。默认自动中英互译。只交付一种文本的命令不会生成配对归档。

```sh
install -Dm644 -t ~/.config/systemd/user systemd/epistemic-radar-podcasts.{service,timer}
systemctl --user daemon-reload
systemctl --user enable --now epistemic-radar-podcasts.timer
journalctl --user -u epistemic-radar-podcasts.service -n 20
```

上次运行结束约两分钟后再次检查。仅当文件有变化时才提交。发布使用独立暂存区，与推文发布器共用推送锁。推送失败时保留现有公开版本，下次从 Git 与交付回执重新生成。无法核实的任务和补译失败的数量写入服务日志。
