---
type: note
---

# 命令行常用命令速查

日常终端操作中最常用的命令和参数，按用途分组，查到就能直接复制。需要更多示例时用 `tldr <命令>`；需要完整参数说明时用 `man <命令>`。

- **适用环境**：macOS + zsh。`ls`、`sed`、`date` 等系统自带命令是 BSD 版本，参数和 Linux 上的 GNU 版本有差异，差异处用「GNU：」标出。
- **第三方工具**：`eza`、`zoxide`、`fd`、`ncdu`、`unar`、`bat`、`rg`、`yq`、`fzf`、`htop`、`hyperfine`、`tmux`、`delta`、`gh`、`tldr`、`ffmpeg` 不是系统自带的，macOS 上用 `brew install <名字>` 安装（`rg` 的包名是 `ripgrep`，`delta` 的包名是 `git-delta`）。较新的 macOS 自带 `jq`（`/usr/bin/jq`），不用另装。
- **系统学习**：shell 和命令行环境的原理见 MIT 的公开课 [The Missing Semester of Your CS Education](https://missing.csail.mit.edu/)。

| 分类 | 命令 |
|---|---|
| 文件与目录 | ls, eza, cd, zoxide, cp, mv, rm, mkdir, ln, chmod, find, fd, du, df, ncdu |
| 打包与压缩 | tar, zip, unzip, unar, lsar |
| 查看文本 | cat, bat, less, head, tail, man |
| 文本搜索与处理 | grep, rg, sed, awk, cut, sort, uniq, wc, diff, tee, jq, yq, xargs, fzf |
| 进程与系统 | ps, top, htop, kill, nohup, jobs, lsof, which, env, export, date, hyperfine |
| 远程与传输 | ssh, scp, rsync, curl |
| 终端复用 | tmux |
| 其他 | git, delta, gh, bash, ffmpeg |

`<file>`、`URL`、`host` 等都是占位符，用的时候换成实际值。标「小心」的命令会删除或覆盖文件，先不带删除动作跑一遍，确认匹配结果再执行。

---

## 一、文件与目录

### ls：列出目录内容

```bash
ls -la            # 列出所有文件（含隐藏文件）及详细信息
ls -lh            # 文件大小以 K/M/G 显示
ls -lt            # 按修改时间排序，最新的在前
ls -lS            # 按文件大小排序
```

> 把 `ls` 设成 eza 的别名后，参数按 eza 解释：`-h` 变成显示表头，`-S` 变成多显示一列占用的块大小，`-t` 要求跟一个时间字段，所以 `ls -lt` 会直接报错。要用系统自带的 ls，写 `command ls -lt`；eza 的写法见下一节。

### eza：带 Git 状态的 ls

默认就以 K/M/G 显示大小，文件类型用颜色区分。

```bash
eza -l --git              # 详细信息，加一列 Git 状态（M 已修改，N 新文件）
eza -la                   # 含隐藏文件
eza -l -s modified        # 按修改时间排序，最旧的在前、最新的在最后（加 -r 反过来）
eza -l -s size -r         # 按大小排序，最大的在前
eza -T -L 2               # 树形显示，只展开两层（可以代替 tree）
eza -T --git-ignore       # 树形显示，跳过 .gitignore 忽略的文件
```

> Git 状态列的两个字符分别对应暂存区和工作区，如 `-M` 是改了还没暂存，`N-` 是新文件已暂存。

### cd：切换目录

```bash
cd ~/Projects     # 进入指定目录
cd ..             # 返回上一级
cd -              # 回到上一次所在的目录
cd                # 回到主目录
```

### zoxide：按关键字跳到去过的目录

zoxide 记下用 `cd` 进过的目录，按访问次数和最近访问时间打分；之后输入路径里的一部分，就跳到得分最高的匹配目录。安装后在 `~/.zshrc` 末尾加一行 `eval "$(zoxide init zsh)"`，新开的终端生效。

```bash
z notes                   # 跳到路径含 notes 的目录里得分最高的那个（不区分大小写）
z tiga know               # 多个关键字按顺序匹配路径
z -                       # 回到上一个目录
zi notes                  # 匹配不止一个时，用 fzf 交互选择
zoxide query -ls          # 列出所有记录及得分
zoxide remove <dir>       # 删掉一条记录
```

> 新目录要先用 `cd` 进去一次，`z` 才找得到。

### cp / mv：复制与移动

```bash
cp a.txt b.txt            # 复制文件
cp -r src/ backup/        # 递归复制目录
cp -i a.txt b.txt         # 目标已存在时先询问
mv old.txt new.txt        # 重命名
mv *.jpg images/          # 移动到目录
mv -n a.txt dir/          # 不覆盖已存在的文件
```

### rm / mkdir：删除与新建目录

```bash
mkdir -p a/b/c            # 逐级创建，已存在不报错
rm file.txt               # 删除文件
rm -i *.log               # 每个都先询问
rm -r dir/                # 删除目录及内容（小心）
rm -rf dir/               # 强制删除，不询问（非常小心）
rmdir empty_dir/          # 只删除空目录
```

### ln：创建链接

```bash
ln -s /path/to/target link_name   # 创建软链接（最常用）
ln -sf new_target link_name       # 覆盖已有软链接
ls -l link_name                   # 查看链接指向
readlink link_name                # 只输出链接指向
```

### chmod：修改权限

```bash
chmod +x script.sh        # 加上执行权限
chmod 644 file.txt        # 所有者读写，其他人只读
chmod 755 dir/            # 所有者全部权限，其他人读和执行
chmod -R u+w dir/         # 递归给所有者加写权限
```

> 记忆：r=4，w=2，x=1，三位数字依次是所有者、所属组、其他人。

### find：按条件查找文件（系统自带）

```bash
find . -name "*.py"               # 按文件名查找
find . -iname "*yolo*"            # 不区分大小写
find . -type d -name "runs"       # 只找目录
find . -size +100M                # 找大于 100MB 的文件
find . -mtime -7                  # 7 天内修改过的文件
find . -name "*.tmp" -delete      # 找到后直接删除（小心）
```

### fd：更快更简单的 find

默认跳过隐藏文件和 `.gitignore` 里忽略的文件。

```bash
fd best                   # 文件名包含 best
fd -e pt                  # 按扩展名查找
fd -e jpg . ~/Datasets    # 在指定目录中查找
fd -H .env                # 包含隐藏文件
fd -t d runs              # 只找目录
fd -e png -x rm           # 对每个结果执行命令（小心）
```

### du / df：磁盘占用

```bash
du -sh dir/               # 目录总大小
du -sh * | sort -h        # 当前目录各项大小，从小到大
du -d 1 -h .              # 只统计一层子目录
df -h                     # 各磁盘分区的剩余空间
```

### ncdu：交互式找出占空间的文件

扫描完显示一个能上下移动的列表，按占用空间从大到小排列，适合清理数据集、模型权重和缓存。Linux 服务器上用 `apt install ncdu` 安装。

```bash
ncdu                      # 扫描当前目录
ncdu ~/Datasets           # 扫描指定目录
ncdu -x /                 # 不跨文件系统，不进入挂载的其他磁盘
ncdu --exclude '*.log'    # 匹配的文件不扫描、不计入大小
ncdu -r ~/Datasets        # 只读模式，禁止删除
```

| 按键 | 作用 |
|---|---|
| 方向键、`j` / `k` | 上下移动 |
| `Enter` / `→` | 进入目录 |
| `←` | 返回上一级 |
| `s` / `n` | 按大小 / 名称排序，再按一次倒序 |
| `g` | 切换百分比和条形图 |
| `i` | 查看选中项的详细信息 |
| `d` | 删除选中的文件或目录，删前会确认（小心） |
| `q` | 退出 |

---

## 二、打包与压缩

### tar：打包与解包

```bash
tar -czvf out.tar.gz folder/      # 打包并用 gzip 压缩
tar -xzvf out.tar.gz              # 解压 .tar.gz
tar -xvf out.tar -C target/       # 解压到指定目录
tar -tvf out.tar.gz               # 只查看包内文件列表
```

> 记忆：c=create，x=extract，t=list，z=gzip，v=显示过程，f=指定文件。

### zip / unzip：zip 格式

```bash
zip -r out.zip folder/            # 递归压缩目录
zip -r out.zip folder/ -x "*.DS_Store"  # 排除某类文件
unzip out.zip                     # 解压到当前目录
unzip out.zip -d target/          # 解压到指定目录
unzip -l out.zip                  # 只查看包内文件列表
```

> Windows 上打的 zip 解压后中文文件名乱码时，改用 [unar](#unar--lsar解压几乎所有格式) 加 `-e GBK`。

### unar / lsar：解压几乎所有格式

The Unarchiver 的命令行版：同一个命令解开 zip、rar、7z、tar.gz 等格式，`.tar.gz` 一步解到底。只能解压，不能打包。

```bash
unar archive.rar                  # 解压到当前目录
unar -o target/ archive.7z        # 解压到指定目录
unar -e GBK archive.zip           # 指定文件名编码：Windows 上打的包中文文件名乱码时用
unar -p <password> archive.zip    # 解压加密的压缩包
unar -f archive.zip               # 遇到同名文件直接覆盖（-r 自动改名，-s 跳过）
unar -D archive.zip               # 不新建目录，直接解到当前目录
lsar archive.rar                  # 只看包内文件列表（lsar 随 unar 一起安装）
lsar -t archive.rar               # 检查压缩包是否损坏
```

- **自动建目录**：包里顶层不止一个文件或目录时，unar 新建一个和压缩包同名的目录装进去，不会把文件散落在当前目录；`-d` 总是新建，`-D` 从不新建。这个目录已存在时，默认另建 `archive-1/`，原目录不动；加 `-f` 则解进原目录并覆盖同名文件。
- **文件名编码**：unar 会自动识别编码，但对短文件名不一定准。实测一个 GBK 文件名的 zip 被认成了 Latin-1，解出来是乱码，加 `-e GBK` 才正常。

---

## 三、查看文本

### cat：输出文件内容

```bash
cat file.txt              # 输出整个文件
cat -n file.txt           # 带行号
cat a.txt b.txt > c.txt   # 合并文件
```

### bat：带语法高亮的 cat

```bash
bat train.py          # 高亮 + 行号
bat -p config.yaml    # 纯净模式（只保留高亮）
bat -A file.txt       # 显示空格、Tab、换行等不可见字符
bat -r 10:30 file.py  # 只看第 10–30 行
```

### less：分页查看（可前后翻页）

`more` 是只能往下翻的老版本，一般直接用 `less`。

```bash
less big.log          # 打开文件
# 空格/b 翻页，/关键字 向下搜索，n/N 下一个/上一个，G 到末尾，g 到开头，q 退出
less +F app.log       # 像 tail -f 一样实时跟踪，Ctrl+C 停止跟踪
```

### head：查看文件开头

```bash
head file.txt         # 前 10 行
head -n 20 file.txt   # 前 20 行
head -c 100 file.bin  # 前 100 个字节
```

### tail：查看文件结尾

```bash
tail file.txt         # 最后 10 行
tail -n 50 train.log  # 最后 50 行
tail -f train.log     # 实时跟踪新增内容（看训练日志很常用）
```

### man：查看完整手册

```bash
man ls                # 打开 ls 的手册（操作同 less）
man -k keyword        # 按关键字搜索手册
```

---

## 四、文本搜索与处理

### grep：按模式搜索文本（系统自带）

```bash
grep "error" app.log          # 输出包含 error 的行
grep -i "error" app.log       # 不区分大小写
grep -n "TODO" *.py           # 显示行号
grep -v "DEBUG" app.log       # 反向：不包含 DEBUG 的行
grep -rn "conf_thres" .       # 递归搜索目录
grep -E "err|warn" app.log    # 扩展正则，匹配多个关键字
ps aux | grep python          # 过滤其他命令的输出
```

### rg（ripgrep）：快速搜索文件内容

比 `grep -r` 快，默认跳过隐藏文件和被忽略的文件。

```bash
rg "conf_thres"           # 递归搜索关键字
rg -i yolo -t py          # 不区分大小写，只搜 Python 文件
rg -l "TODO"              # 只列出匹配的文件名
rg -C 3 "def train"       # 显示上下 3 行
rg -uu "api_key"          # 包括隐藏文件和被忽略的文件
```

### sed：流式编辑（查找替换）

```bash
sed 's/old/new/g' file.txt              # 替换后输出，不改原文件
sed -i '' 's/old/new/g' file.txt        # 直接修改原文件（GNU：sed -i 's/old/new/g'）
sed -n '10,20p' file.txt                # 只打印第 10–20 行
sed '/^$/d' file.txt                    # 删除空行
```

### awk：按列处理文本

```bash
awk '{print $1}' file.txt               # 打印第 1 列
awk -F',' '{print $2}' data.csv         # 以逗号分隔，打印第 2 列
awk '$3 > 0.5' result.txt               # 第 3 列大于 0.5 的行
awk '{sum += $2} END {print sum}' file  # 对第 2 列求和
```

### cut：按分隔符截取列

比 awk 简单，但只能按单个字符分隔。

```bash
cut -d',' -f2 data.csv        # 以逗号分隔，取第 2 列
cut -d',' -f1,3 data.csv      # 取第 1、3 列
cut -c1-10 file.txt           # 取每行第 1–10 个字符
```

### sort：排序

```bash
sort file.txt             # 按字母排序
sort -n nums.txt          # 按数字排序
sort -r file.txt          # 倒序
sort -h sizes.txt         # 按 1K、2M、3G 这类人类可读大小排序
sort -k2 -t',' data.csv   # 按逗号分隔的第 2 列排序
sort -u file.txt          # 排序并去重
```

### uniq：去重（只处理相邻重复行，通常先 sort）

```bash
sort file.txt | uniq              # 去重
sort file.txt | uniq -c           # 统计每行出现次数
sort file.txt | uniq -c | sort -rn  # 按出现次数从多到少排
sort file.txt | uniq -d           # 只显示重复的行
```

### wc：统计行数、字数

```bash
wc -l file.txt            # 行数
wc -w file.txt            # 单词数
wc -c file.bin            # 字节数
ls | wc -l                # 统计当前目录有多少项
```

### diff：比较两个文件

```bash
diff a.txt b.txt          # 逐行比较
diff -u a.txt b.txt       # 统一格式，和 git diff 一样
diff -r dir1/ dir2/       # 递归比较两个目录
```

### tee：输出到屏幕的同时写入文件

```bash
python train.py | tee train.log       # 边看边保存日志
python train.py | tee -a train.log    # 追加写入
echo "x" | sudo tee /etc/xxx          # 以 root 权限写文件
```

### jq：处理 JSON

```bash
jq . data.json                    # 格式化输出
jq '.images | length' coco.json   # 统计数组长度
jq '.categories[].name' coco.json # 取出所有类别名
jq -r '.key' data.json            # 输出原始字符串（不带引号）
curl -s URL | jq .                # 格式化接口返回结果
```

### yq：处理 YAML

写法和 jq 一样，用来查改 YAML 配置，也能读写 JSON、XML、CSV。`brew install yq` 装的是 [mikefarah/yq](https://github.com/mikefarah/yq)；pip 上同名的 yq 是另一个项目，语法不同。

```bash
yq '.names' data.yaml                   # 读取字段（如数据集配置里的类别表）
yq '.names[1]' data.yaml                # 按键取值
yq '.names | length' data.yaml          # 统计个数
yq -i '.epochs = 100' cfg.yaml          # 直接修改原文件，注释保留（对齐用的空格可能被压缩）
yq -o json cfg.yaml                     # YAML 转 JSON
yq -p json -o yaml hyp.json             # JSON 转 YAML
yq '.jobs[].steps[] | select(has("uses")) | .uses' .github/workflows/deploy.yml  # 列出工作流用到的 action
```

### xargs：把输入变成后一个命令的参数

```bash
fd -e tmp | xargs rm                          # 批量删除（小心）
find . -name "*.jpg" -print0 | xargs -0 rm    # 安全处理带空格的文件名（小心）
rg -l old | xargs sed -i '' 's/old/new/g'     # 批量替换（GNU：sed -i）
cat urls.txt | xargs -n 1 curl -O             # 一个一个执行
ls *.mp4 | xargs -P 4 -I {} ffmpeg -i {} {}.mp3  # 4 个并行
```

### fzf：模糊搜索选择器

```bash
fzf                               # 在当前目录模糊搜文件
vim $(fzf)                        # 选中后用 vim 打开
fd -e py | fzf --preview 'bat --color=always {}'  # 带预览
# Ctrl+R：模糊搜索历史命令；Ctrl+T：插入文件路径（需执行 fzf 的 shell 集成）
```

---

## 五、进程与系统

### ps：查看进程

```bash
ps aux                    # 所有进程
ps aux | grep python      # 找某个程序的进程
pgrep -fl train.py        # 按命令行匹配，直接给出 PID
```

### top / htop：实时查看资源占用

```bash
top -o cpu                # 按 CPU 排序（GNU：top，进入后按 P）
top -o mem                # 按内存排序（GNU：进入后按 M）
htop                      # 更好用的交互版：F6 排序，F9 结束进程，q 退出
```

### kill：结束进程

```bash
kill 12345                # 正常结束（发送 SIGTERM）
kill -9 12345             # 强制结束（SIGKILL，进程来不及清理）
pkill -f train.py         # 按命令行匹配结束（小心匹配范围）
```

### nohup / jobs：后台运行任务

```bash
nohup python train.py > train.log 2>&1 &   # 后台运行，退出终端后继续；输出写入日志
echo $!                   # 刚放到后台的进程的 PID
jobs -l                   # 当前 shell 的后台任务及 PID
fg %1                     # 把 1 号任务调回前台
# 前台运行中按 Ctrl+Z 暂停，再执行：
bg %1                     # 让暂停的任务在后台继续
disown %1                 # 让任务脱离当前 shell，退出终端也不会被结束
```

> 和 tmux 的区别：nohup 只保证进程在退出后继续运行，之后只能看日志或用 `ps`、`kill` 管理，回不到原来的交互界面；需要重新接入时用 [tmux](#tmux会话不随终端关闭而结束)。不写 `> train.log` 时，输出默认写入当前目录的 `nohup.out`。

### lsof：查看文件和端口被谁占用

```bash
lsof -i :8000             # 谁在占用 8000 端口
lsof -i -P -n | grep LISTEN   # 列出所有监听中的端口
lsof file.txt             # 哪些进程打开了这个文件
```

### which：查找命令的位置

```bash
which python              # 当前用的是哪个 python
which -a python           # PATH 里所有同名命令
type ll                   # 判断是别名、函数还是程序（zsh/bash 内置）
```

### env / export：环境变量

```bash
env                       # 列出所有环境变量
echo $PATH                # 查看单个变量
export CUDA_VISIBLE_DEVICES=0   # 在当前 shell 设置，子进程可见
DEBUG=1 python app.py     # 只对这一条命令生效
unset DEBUG               # 删除变量
```

想长期生效，就把 `export` 写进 `~/.zshrc`，再执行 `source ~/.zshrc`。

### date：显示或格式化时间

```bash
date                              # 当前时间
date +"%Y-%m-%d %H:%M:%S"         # 自定义格式
date +%s                          # Unix 时间戳
date -r <timestamp>               # 时间戳转日期（GNU：date -d @<timestamp>）
```

### hyperfine：给命令做基准测试

自动多次运行，给出均值和波动范围，比单次 `time` 可靠；同时测多条命令时，结果里标出相对快慢。2.0 版起还会报告内存占用。

```bash
hyperfine 'fd -e py' 'find . -name "*.py"'      # 对比两条命令
hyperfine --warmup 3 'python infer.py'          # 先预热 3 次（让文件缓存就位），再正式计时
hyperfine -r 20 'python infer.py'               # 固定运行 20 次
hyperfine -N 'echo hi'                          # 不经 shell 直接运行，适合几毫秒就结束的命令
hyperfine -P threads 1 8 'python bench.py --threads {threads}'  # 参数扫描：threads 从 1 到 8 各测一组
hyperfine --export-markdown result.md 'cmd1' 'cmd2'  # 结果导出成 Markdown 表格
```

---

## 六、远程与传输

### ssh：登录远程主机

```bash
ssh user@host                     # 登录
ssh -p 2222 user@host             # 指定端口
ssh -i ~/.ssh/key user@host       # 指定私钥
ssh user@host 'nvidia-smi'        # 只执行一条命令就退出
ssh -L 8888:localhost:8888 user@host  # 端口转发：本机 8888 访问远程的 8888
ssh-keygen -t ed25519             # 生成密钥对
ssh-copy-id user@host             # 把公钥装到远程，之后免密登录
```

> 常用主机可写进 `~/.ssh/config`，之后用 `ssh 别名` 登录。

### scp：复制文件到远程或从远程复制

```bash
scp file.txt user@host:~/dir/         # 上传
scp user@host:~/dir/file.txt .        # 下载
scp -r folder/ user@host:~/dir/       # 递归复制目录
```

### rsync：增量同步（大量文件优于 scp）

```bash
rsync -avh src/ user@host:~/dst/          # 同步目录，只传有变化的文件
rsync -avh --progress src/ dst/           # 显示进度，本机之间也能用
rsync -avh --exclude '*.pt' src/ dst/     # 排除某类文件
rsync -avhn --delete src/ dst/            # -n 演练：看看会删除哪些文件
rsync -avh --delete src/ dst/             # 让 dst 和 src 完全一致（小心）
```

> 注意：`src/` 带斜杠表示同步目录里的内容，`src` 不带斜杠表示连目录本身一起同步。

### curl：发送网络请求、下载文件

```bash
curl https://example.com              # 输出网页内容
curl -O URL                           # 下载并保留原文件名
curl -o out.zip URL                   # 下载并指定文件名
curl -L URL                           # 跟随重定向
curl -I URL                           # 只看响应头
curl -X POST -H "Content-Type: application/json" -d '{"a":1}' URL  # 发送 JSON
```

---

## 七、终端复用

### tmux：会话不随终端关闭而结束

在远程主机上跑长任务时尤其有用：SSH 断开后任务继续运行。

```bash
tmux new -s train         # 新建名为 train 的会话
tmux ls                   # 列出会话
tmux attach -t train      # 重新接入会话
tmux kill-session -t train  # 结束会话
```

会话内的快捷键都要先按前缀 `Ctrl+b`，再按：

| 按键 | 作用 |
|---|---|
| `d` | 脱离会话（后台继续运行） |
| `c` / `n` / `p` | 新建窗口 / 下一个 / 上一个 |
| `%` / `"` | 左右分屏 / 上下分屏 |
| 方向键 | 在分屏之间切换 |
| `[` | 进入滚动模式查看历史输出，`q` 退出 |

---

## 八、其他

### git：版本控制

```bash
git status                        # 查看工作区状态
git add <file>                    # 暂存改动
git commit -m "msg"               # 提交
git log --oneline --graph         # 简洁查看提交历史
git log -p <file>                 # 查看某个文件每次提交的改动
git diff                          # 查看未暂存的改动
git diff --staged                 # 查看已暂存的改动
git switch -c new-branch          # 新建并切换分支
git pull                          # 拉取并合并远程更新
git push                          # 推送到远程
git restore <file>                # 撤销对文件的修改（未暂存的改动会丢失）
git restore --staged <file>       # 取消暂存，保留改动
git stash / git stash pop         # 临时收起改动 / 恢复
git reset --soft HEAD~1           # 撤销最近一次提交，改动保留在暂存区
```

### delta：给 git diff 加语法高亮

在 `~/.gitconfig` 里设为 git 的分页器后，`git diff`、`git show`、`git log -p` 都经过 delta 显示：

```ini
[core]
	pager = delta
[interactive]
	# git add -p 也着色
	diffFilter = delta --color-only
[delta]
	# 按 n / N 跳到下一个 / 上一个文件
	navigate = true
```

```bash
git diff                                # 配置后自动用 delta 显示
git -c delta.side-by-side=true diff     # 临时左右并排对比
git diff | delta -s                     # 不改配置，在管道里直接用（-s 是并排）
delta a.txt b.txt                       # 直接比较两个文件
```

想一直并排显示，就在 `[delta]` 下加 `side-by-side = true`。

### gh：在命令行用 GitHub

```bash
gh auth login                                       # 登录，按提示在浏览器里授权
gh auth status                                      # 查看登录状态
gh repo clone owner/repo                            # 克隆仓库
gh repo create my-repo --private --source . --push  # 把当前目录（已有提交的 git 仓库）建成私有仓库并推送
gh repo view --web                                  # 在浏览器打开当前仓库
gh pr create --fill                                 # 用提交信息填好标题和描述，创建 PR
gh pr list                                          # 列出 PR
gh pr checkout 123                                  # 把 123 号 PR 拉到本地
gh run list --limit 5                               # 最近 5 次 Actions 运行
gh run watch                                        # 实时跟踪正在运行的工作流
gh run view --log-failed                            # 只看失败步骤的日志
```

### bash：运行 Bash 解释器或脚本

```bash
bash script.sh                    # 运行脚本
bash -c "echo hello"              # 执行一条命令
bash -x script.sh                 # 打印每一步，便于调试
```

### ffmpeg：音视频处理

```bash
ffmpeg -i in.mov out.mp4                          # 转换格式
ffmpeg -i in.mp4 -vn -c:a copy out.m4a            # 提取音频
ffmpeg -ss 00:01:00 -to 00:02:00 -i in.mp4 -c copy clip.mp4  # 截取片段
ffmpeg -i in.mp4 -vf scale=1280:-2 out.mp4        # 缩放到 1280 宽
ffmpeg -i in.mp4 -vf fps=1 frames/%04d.jpg        # 每秒抽一帧（做数据集常用）
ffmpeg -framerate 30 -i frames/%04d.jpg out.mp4   # 图片序列合成视频
```

---

## 附：tldr 自身用法

```bash
tldr <命令>       # 查看常用示例
tldr -u           # 更新本地缓存
tldr -v           # 查看版本
```
