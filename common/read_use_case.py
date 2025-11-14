# 导入xlwings，并起一个别名 xw，方便操作
import xlwings as xw

# ADDRESS = '../main/testcase/任务管理.xlsx'
ADDRESS = '../testcase/任务管理.xlsx'
SHEET = '任务管理'


def throw_error(str_error):  #创建error的Excel文档
    # 1、创建一个app应用，打开Excel程序
    # visible=True 表示打开操作Excel过程可见 初次接触可以设置为True，了解其过程
    # add_book=False 表示启动app后不用新建个工作簿
    app = xw.App(visible=False, add_book=False)
    app.display_alerts = False
    app.screen_updating = False
    # 2、新建一个工作簿
    wb = app.books.add()
    # 3、新建一个sheet，并操作
    # 3.1 新建sheet 起名为“执行用例”
    sht = wb.sheets.add('执行用例')
    # 3.2 在新建的sheet表中A1位置插入一个值
    sht.range('A1').value = '警告：Excel加载错误信息'
    sht.range('A2').value = str_error
    # 3.3 保存新建的工作簿，并起一个名字
    wb.save('../main/testcase/error.xlsx')
    #wb.save('/AppDemo/testcase/error.xlsx')
    # 4、关闭工作簿
    wb.close()
    # 5、程序运行结束，退出Excel程序
    app.quit()


def read_use_task(str1, nstr, arresss, sheet):
    """加载Excel数据，获取任务管理数据列表
    :return [[1.0, '登录', '模块1', '比如：登录模块功能'],
             [2.0, '入库', '执行用例', None],
             [3.0, '出库', '执行用例', None],
             [4.0, '条码调账', '执行用例', None],
             [5.0, '库存查询', '执行用例', None]]
    """
    # 'A2', 'D', ADDRESS, SHEET
    app = xw.App(visible=False, add_book=False)
    app.display_alerts = False
    app.screen_updating = False
    wb = app.books.open(arresss)
    sheet = wb.sheets(sheet)  # 选中已经存在的sheet
    nrow = sheet.used_range.last_cell.row  # 获取指定sheet中数据的行数
    str2 = nstr + str(nrow)
    use_task_list = sheet.range(str1, str2).value  # 在工作表中读取指定区域数据
    wb.close()
    app.quit()
    return use_task_list


def is_nested_list(lst):
    """用于判断是否是嵌套列表"""
    if isinstance(lst, list):
        if any(isinstance(elem, list) for elem in lst):
            return True
        else:
            return False
    else:
        return False


def read_module_data(str1, nstr):
    """加载EXCEL数据，获取模块数据"""
    try:
        #
        task_list = read_use_task('A2', 'D', ADDRESS, SHEET)
        print('加载任务管理数据：', task_list)  # 打印控制台信息
        read_module_list = []
        # 多个列表
        if is_nested_list(task_list):
            for x in task_list:
                # address = '../main/testcase/' + x[1] + '.xlsx'
                address = '../testcase/' + x[1] + '.xlsx'
                module_name = x[2]
                read_module_list.append(read_use_task(str1, nstr, address, module_name))
                print('加载用例数据', x[1], ':',  read_module_list)  # 打印控制台信息
        else:
            # address = '../main/testcase/' + task_list[1] + '.xlsx'
            address = '../testcase/' + task_list[1] + '.xlsx'
            module_name = task_list[2]
            read_module_list.append(read_use_task(str1, nstr, address, module_name))
            print('加载用例数据', task_list[1], ':',  read_module_list)  # 打印控制台信息

        return read_module_list

    except:
        throw_error('加载Excel文档异常，请检查：任务管理或者模块文档的-内容-格式是否正确')


def read_use_case_data_list():
    """加载EXEEL数据，获取测试用例数据，把每一列的数据都保存到相应的列表中，其中参数列，再进行切割分别存储到各个列表，暂定最多5个参数"""
    global serial_number, case_list_key, case_list_function_key, use_case_description, parameter_list
    try:
        excel_parameter_lists = read_module_data('A2', 'E')
        serial_number = []  # 序号
        case_list_key = []  # 数字关键字key
        case_list_function_key = []  # 函数关键字key
        parameter = []  # 参数
        use_case_description = []  # 用例描述
        # 加载Excel每一行的数据，分别存储起来
        for i in range(len(excel_parameter_lists)):
            # 每个库
            for j in range(len(excel_parameter_lists[i])):
                # 每个用例
                for k in range(len(excel_parameter_lists[i][j])):
                    if k == 0:
                        serial_number.append(excel_parameter_lists[i][j][k])
                    elif k == 1:
                        case_list_key.append(excel_parameter_lists[i][j][k])
                    elif k == 2:
                        case_list_function_key.append(excel_parameter_lists[i][j][k])
                    elif k == 3:
                        parameter.append(excel_parameter_lists[i][j][k])
                    else:
                        use_case_description.append(excel_parameter_lists[i][j][k])
        # 参数列表行的数据为None的修改为字符串none_parameter
        parameter = [elem if elem is not None else 'none_parameter' for elem in parameter]
        new_parameter = []
        for x in parameter:
            new_parameter.append(str(x).split(';'))  # 采用 ; 分割参数

        max_len = max(len(lst) for lst in new_parameter)  # 找到元素最多的子列表的长度
        for lst in new_parameter:
            if len(lst) < max_len:
                lst.extend(['none_parameter'] * (max_len - len(lst)))  # 用 none_parameter 来填充元素，直到和最多的子列表一样长

        parameter_list = [[] for _ in range(5)]  # 暂最多支持5个参数，后续根据需要再添加
        # 把参数按顺序保存到列表中
        for i in range(len(new_parameter)):
            for j in range(len(new_parameter[i])):
                if j == 0:
                    parameter_list[0].append(new_parameter[i][j])
                elif j == 1:
                    parameter_list[1].append(new_parameter[i][j])
                elif j == 2:
                    parameter_list[2].append(new_parameter[i][j])
                elif j == 3:
                    parameter_list[3].append(new_parameter[i][j])
                else:
                    parameter_list[4].append(new_parameter[i][j])

        max_parameter_list_len = max(len(lst) for lst in parameter_list)  # 找到元素最多的子列表的长度
        if len(parameter_list[0]) == 0:
            for x in range(max_parameter_list_len):
                parameter_list[0].append('none_parameter')

        if len(parameter_list[1]) == 0:
            for x in range(max_parameter_list_len):
                parameter_list[1].append('none_parameter')

        if len(parameter_list[2]) == 0:
            for x in range(max_parameter_list_len):
                parameter_list[2].append('none_parameter')

        if len(parameter_list[3]) == 0:
            for x in range(max_parameter_list_len):
                parameter_list[3].append('none_parameter')

        if len(parameter_list[4]) == 0:
            for x in range(max_parameter_list_len):
                parameter_list[4].append('none_parameter')
        print('加载用例数据完成')
    except:
        throw_error('加载EXEEL数据，获取测试用例数据报错')
    print(parameter_list)
    return serial_number, case_list_key, case_list_function_key, use_case_description, parameter_list


# print(read_use_case_data_list())
if __name__ == '__main__':
    read_use_case_data_list()