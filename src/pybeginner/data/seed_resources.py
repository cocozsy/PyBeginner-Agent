from pybeginner.models.exercise import Exercise

# Re-export for convenience
Resource = Exercise  # placeholder type alias until Resource model is needed


class ResourceEntry:
    def __init__(self, id, title, provider, url, concept_ids, difficulty, type_, notes):
        self.id = id
        self.title = title
        self.provider = provider
        self.url = url
        self.concept_ids = concept_ids
        self.difficulty = difficulty
        self.type = type_
        self.notes = notes


RESOURCES: list[ResourceEntry] = [
    ResourceEntry("res_01", "Python 官方入门教程", "Python 官方文档", "https://docs.python.org/zh-cn/3/tutorial/", ["environment_setup", "print_input", "variables"], 1, "docs", "官方中文教程，权威且全面"),
    ResourceEntry("res_02", "菜鸟教程 Python3", "菜鸟教程", "https://www.runoob.com/python3/python3-tutorial.html", ["variables", "numeric_types", "strings", "conditionals", "loops_for"], 1, "course", "适合零基础，示例丰富"),
    ResourceEntry("res_03", "廖雪峰 Python 教程", "廖雪峰", "https://www.liaoxuefeng.com/wiki/1016959663602400", ["variables", "functions", "modules", "file_io", "exceptions"], 2, "course", "深入浅出，适合有一定基础后深入"),
    ResourceEntry("res_04", "Python 变量与数据类型", "菜鸟教程", "https://www.runoob.com/python3/python3-variable-types.html", ["variables", "numeric_types", "strings"], 1, "blog", "变量和类型专题"),
    ResourceEntry("res_05", "Python 条件语句", "菜鸟教程", "https://www.runoob.com/python3/python3-conditional-statements.html", ["conditionals", "boolean_logic"], 1, "blog", "if/elif/else 详解"),
    ResourceEntry("res_06", "Python for 循环", "菜鸟教程", "https://www.runoob.com/python3/python3-for-loop.html", ["loops_for"], 1, "blog", "for 循环和 range 详解"),
    ResourceEntry("res_07", "Python while 循环", "菜鸟教程", "https://www.runoob.com/python3/python3-while-loop.html", ["loops_while"], 1, "blog", "while 循环详解"),
    ResourceEntry("res_08", "Python 列表", "菜鸟教程", "https://www.runoob.com/python3/python3-list.html", ["lists"], 1, "blog", "列表操作全面介绍"),
    ResourceEntry("res_09", "Python 字典", "菜鸟教程", "https://www.runoob.com/python3/python3-dictionary.html", ["dictionaries"], 2, "blog", "字典操作详解"),
    ResourceEntry("res_10", "Python 函数", "菜鸟教程", "https://www.runoob.com/python3/python3-function.html", ["functions"], 2, "blog", "函数定义、参数和返回值"),
    ResourceEntry("res_11", "Python 模块", "菜鸟教程", "https://www.runoob.com/python3/python3-module.html", ["modules"], 2, "blog", "模块导入和标准库"),
    ResourceEntry("res_12", "Python 文件操作", "菜鸟教程", "https://www.runoob.com/python3/python3-file-methods.html", ["file_io"], 2, "blog", "文件读写操作"),
    ResourceEntry("res_13", "Python 异常处理", "菜鸟教程", "https://www.runoob.com/python3/python3-errors-execptions.html", ["exceptions"], 2, "blog", "try/except 详解"),
    ResourceEntry("res_14", "Python 字符串方法", "Python 官方文档", "https://docs.python.org/zh-cn/3/library/stdtypes.html#string-methods", ["strings"], 1, "docs", "字符串所有内置方法"),
    ResourceEntry("res_15", "牛客 Python 入门练习", "牛客网", "https://www.nowcoder.com/exam/oj?page=1&tab=Python&topicId=317", ["variables", "conditionals", "loops_for", "functions"], 1, "exercise", "在线练习题，适合巩固基础"),
    ResourceEntry("res_16", "Python 布尔运算", "菜鸟教程", "https://www.runoob.com/python3/python3-basic-operators.html", ["boolean_logic"], 1, "blog", "运算符和布尔逻辑"),
    ResourceEntry("res_17", "Python 调试技巧", "廖雪峰", "https://www.liaoxuefeng.com/wiki/1016959663602400/1017602696742912", ["basic_debugging"], 2, "blog", "print 调试和错误阅读"),
    ResourceEntry("res_18", "Python 列表推导式", "菜鸟教程", "https://www.runoob.com/python3/python3-comprehension.html", ["lists", "loops_for"], 2, "blog", "列表推导式进阶"),
    ResourceEntry("res_19", "Python 排序算法", "廖雪峰", "https://www.liaoxuefeng.com/wiki/1016959663602400/1017323698112640", ["simple_algorithms", "lists"], 3, "blog", "排序和查找算法入门"),
    ResourceEntry("res_20", "Python 环境配置指南", "Python 官方文档", "https://docs.python.org/zh-cn/3/using/index.html", ["environment_setup"], 1, "docs", "官方环境配置说明"),
]

RESOURCE_MAP = {r.id: r for r in RESOURCES}
