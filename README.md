# Quant Data Commons｜个人量化数据共建

让个人投资者和研究者更容易找到、下载和复用数据。社区可以贡献一段历史记录、一个数据来源，或者一个可重复运行的数据适配器。维护者按数据类型统一字段和单位，整理成带版本的数据集，并记录每版的来源、覆盖范围和修订。

欢迎行情、宏观、基金和公司数据，也欢迎你在生活中发现的信号。**淘宝男士内裤月销量变化**、快递量、电影票房、搜索热度、天气、港口库存都可以。只有三个月也欢迎。告诉大家这个数据记录了什么、怎么来的、你想用它验证什么。比如一份淘宝销量样例应注明是某家店、某个类目样本还是平台统计，以及记录的是件数、订单数还是页面展示值。

## 下载和使用

| 数据 | 获取方式 | 内容 |
| --- | --- | --- |
| 合成 A 股日线样例 | 打开 [CSV](examples/synthetic-a-share-daily.csv)，点 **Download raw file** | 5 条虚构记录，演示字段和读取方法 |
| Tushare A 股日线 | 按下面的命令用自己的 Tushare Token 下载 | 真实、未复权日 K 线，按股票代码和日期区间获取 |
| 社区整理后的数据 | 从仓库首页 **Releases** 选择数据版本，再点 **Assets** 下载 | [数据目录](datasets/catalog.json)记录数据的来源、覆盖区间、获取方式和版本。当前首版提供合成样例及 Tushare 下载脚本 |

Python 3.10+。可以用标准库读取样例：

```bash
python -c "import csv; print(list(csv.DictReader(open('examples/synthetic-a-share-daily.csv', encoding='utf-8'))))"
```

### 从 Tushare 下载真实日线

[Tushare 官方 daily 文档](https://tushare.pro/document/2?doc_id=27)列出最低 120 积分可免费试用。注册后请在自己的终端环境中设置 `TUSHARE_TOKEN`，或运行脚本后在隐藏输入提示中输入 Token。PowerShell 使用同一条单行命令。

```bash
python -m pip install -r requirements.txt
python scripts/fetch_tushare_daily.py --code 000001.SZ --start 2024-01-01 --end 2024-01-31 --output data/000001.SZ.csv
```

脚本使用官方 Python SDK，输出 [统一的日线字段](datasets/a-share-daily.md)，按交易日升序排列。接口提供未复权价格，停牌期可能没有记录。真实行情由用户直接向 Tushare 获取，公开下载演示使用合成样例。行情的访问条件和分享权限由来源方确定。

## 怎么贡献

- **有一份数据**：在 Issues 新建 **数据贡献**，描述来源、时间段、字段、单位和分享权限。有合适的公开链接就贴链接。需要由项目托管时，先和维护者确认上传方式，完整文件可以由维护者作为 Release 附件发布。
- **只知道一个有用的来源**：也可以开 Issue，贴链接，写一句你想验证的问题。
- **想直接发 PR**：Fork 仓库，创建分支，更新 [数据目录](datasets/catalog.json)，按需附少量可分享的样例或适配脚本，再发 PR。详细步骤见 [贡献指南](CONTRIBUTING.md)。

代码使用 [MIT License](LICENSE)。数据集的许可在目录中逐项注明。
