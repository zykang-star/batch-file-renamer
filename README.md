# Batch File Renamer

一个零依赖的 Python 批量重命名工具，带预览模式，适合接单时展示「安全、可控、可交付」。

## 功能

- 批量添加前缀 / 后缀
- 替换文件名中的指定文字
- 自动编号（001、002……）
- 默认预览，确认后再执行
- 支持递归处理子文件夹

## 运行环境

- Python 3.10+
- 无需安装第三方库

## 生成示例文件

```bash
python create_samples.py
```

## 使用方法

先预览：

```bash
python main.py --prefix "2025" --numbering
```

确认无误后再执行：

```bash
python main.py --prefix "2025" --numbering --apply
```

更多示例：

```bash
python main.py --replace-from " " --replace-to "_" --apply
python main.py --suffix "backup" --apply
python main.py -d "D:/photos" --prefix "trip" --numbering
```

## 参数说明

| 参数 | 说明 |
|------|------|
| `-d, --dir` | 目标文件夹 |
| `--prefix` | 文件名前缀 |
| `--suffix` | 文件名后缀 |
| `--replace-from` | 要被替换的文字 |
| `--replace-to` | 替换后的文字 |
| `--numbering` | 启用自动编号 |
| `--start-index` | 起始编号 |
| `--recursive` | 包含子文件夹 |
| `--apply` | 真正执行重命名 |

## 接单说明

- 可扩展：按扩展名过滤、读取 Excel 映射表批量改名
- 默认预览模式，避免误操作，客户体验更好
- 作者：在校大学生，可接 Python 自动化脚本

## License

MIT
