# 从 Tushare 下载 A 股日线

只想查看项目的 CSV 格式，可以先[下载合成样例](https://raw.githubusercontent.com/littlexy/quant-data-commons/refs/tags/v0.1.0/examples/synthetic-a-share-daily.csv)。

## 1. 获取代码和 Token

- 在 [GitHub 仓库首页](https://github.com/littlexy/quant-data-commons)点击 **Code → Download ZIP**，解压后在包含 `README.md` 和 `requirements.txt` 的目录打开终端。
- 安装 Python 3.10 或以上版本。
- 登录 Tushare，在 **个人中心 → 账号与 TOKEN** 复制 Token。参见 [Token 获取指南](https://tushare.pro/document/1?doc_id=39)。[日线接口文档](https://tushare.pro/document/2?doc_id=27)注明最低 120 积分可免费试用。

## 2. 安装依赖并下载

在刚打开的终端中依次运行以下两条命令。若系统用 `python3` 或 `py` 启动 Python，请在两条命令中都替换 `python`。

```text
python -m pip install -r requirements.txt
python scripts/fetch_tushare_daily.py --code 000001.SZ --start 2024-01-01 --end 2024-01-31 --output data/000001.SZ.csv
```

看到 `Tushare token:` 时粘贴 Token 并按回车。输入不会显示。如果终端已设置 `TUSHARE_TOKEN`，脚本会直接使用该值。

## 3. 查看输出

看到 `Saved ... rows` 后，在项目目录下打开 `data/000001.SZ.csv`。CSV 使用[统一日线字段](../datasets/a-share-daily.md)，价格为未复权价格，记录按交易日从早到晚排列。

如果终端提示找不到 `requirements.txt` 或脚本，先确认当前目录是解压后的项目根目录。如果 Tushare 返回权限错误，到个人中心核对 Token 和账号的日线接口权限。
