from pybeginner.models.learner import Concept

CONCEPTS: list[Concept] = [
    Concept(id="environment_setup", name="环境配置", description="安装 Python 和配置开发环境", prerequisites=[], level=1, tags=["setup"]),
    Concept(id="print_input", name="输入输出", description="使用 print() 和 input() 进行基本 I/O", prerequisites=["environment_setup"], level=1, tags=["basics"]),
    Concept(id="variables", name="变量", description="变量声明、赋值和命名规则", prerequisites=["print_input"], level=1, tags=["basics"]),
    Concept(id="numeric_types", name="数值类型", description="int、float 及基本算术运算", prerequisites=["variables"], level=1, tags=["types"]),
    Concept(id="strings", name="字符串", description="字符串操作、格式化和常用方法", prerequisites=["variables"], level=1, tags=["types"]),
    Concept(id="boolean_logic", name="布尔逻辑", description="True/False、比较运算符和逻辑运算符", prerequisites=["variables"], level=2, tags=["logic"]),
    Concept(id="conditionals", name="条件语句", description="if/elif/else 控制流", prerequisites=["boolean_logic"], level=2, tags=["control_flow"]),
    Concept(id="loops_for", name="for 循环", description="for 循环和 range() 的使用", prerequisites=["conditionals"], level=2, tags=["control_flow"]),
    Concept(id="loops_while", name="while 循环", description="while 循环和循环控制", prerequisites=["conditionals"], level=2, tags=["control_flow"]),
    Concept(id="lists", name="列表", description="列表创建、索引、切片和常用方法", prerequisites=["loops_for"], level=2, tags=["data_structures"]),
    Concept(id="dictionaries", name="字典", description="字典创建、访问和常用方法", prerequisites=["lists"], level=3, tags=["data_structures"]),
    Concept(id="functions", name="函数", description="函数定义、参数、返回值和作用域", prerequisites=["loops_for", "lists"], level=3, tags=["abstraction"]),
    Concept(id="modules", name="模块", description="import 语句和标准库使用", prerequisites=["functions"], level=3, tags=["abstraction"]),
    Concept(id="file_io", name="文件读写", description="文件打开、读取、写入和关闭", prerequisites=["functions", "strings"], level=3, tags=["io"]),
    Concept(id="exceptions", name="异常处理", description="try/except/finally 和常见异常类型", prerequisites=["functions"], level=3, tags=["error_handling"]),
    Concept(id="basic_debugging", name="基础调试", description="阅读错误信息、使用 print 调试", prerequisites=["conditionals"], level=2, tags=["debugging"]),
    Concept(id="simple_algorithms", name="简单算法", description="排序、查找和基本算法思维", prerequisites=["functions", "lists"], level=4, tags=["algorithms"]),
]

CONCEPT_MAP: dict[str, Concept] = {c.id: c for c in CONCEPTS}
