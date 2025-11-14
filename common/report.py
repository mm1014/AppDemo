import datetime
import os
import xlwings as xw
from functions.base import Base
from common.server_config import user, organization, serverIp, deviceName, platformName, platformVersion, \
    appPackage, appActivity


def generate_random_report_name():
    """生成随机名字：时间"""
    # 年月日时分秒
    now = datetime.datetime.now()
    formatted_date = now.strftime("%Y%m%d%H%M%S")
    # 随机名字
    random_name = '测试报告' + formatted_date + '.xlsx'

    return random_name


def path_conversion(relative_paths_list):
    """相对路径转换成绝对路径"""
    # 获取当前工作目录的绝对路径
    base_path = os.path.abspath('.')
    # 将相对路径转换为绝对路径
    absolute_paths = [os.path.join(base_path, path) for path in relative_paths_list]
    # 替换'/'和'\'
    relative_paths_list_new = []
    for path in absolute_paths:
        absolute_path = os.path.abspath(path)
        # 检查文件是否存在
        if not os.path.exists(absolute_path):
            print(f"警告: 文件不存在: {absolute_path}")
            continue
        relative_paths_list_new.append(absolute_path.replace('/', '\\'))

    return relative_paths_list_new


class Report:
    """自动生成测试报告"""

    def __init__(self):
        #self.report_path = '/AppDemo/reports/' + generate_random_report_name()
        self.report_path = '../reports/' + generate_random_report_name()
        self.app = xw.App(visible=False, add_book=False)
        self.app.display_alerts = False
        self.app.screen_updating = False
        self.wb = self.app.books.add()
        self.sheet = self.wb.sheets.add('测试报告')
        self.picture_counter = 0  # 添加图片计数器

    def read_cell(self, cell):
        """读取Excel数据"""
        return self.sheet.range(cell).value

    def write_cell(self, cell, value):
        """写入Excel数据"""
        self.sheet.range(cell).value = value

    def insert_picture(self, cell, img_path, width, height):
        """Excel插入图片"""
        try:
            # 生成唯一的图片名称
            self.picture_counter += 1
            name = f'picture_{self.picture_counter}'
            
            # 检查图片文件是否存在
            if not os.path.exists(img_path):
                print(f"错误: 图片文件不存在: {img_path}")
                return None
                
            return self.sheet.pictures.add(img_path, name=name, left=self.sheet.range(cell).left,
                                           top=self.sheet.range(cell).top, width=width, height=height)
        except Exception as e:
            print(f"插入图片失败: {e}, 图片路径: {img_path}")
            return None

    def close(self):
        self.wb.save(self.report_path)
        self.wb.close()
        self.app.quit()

    @staticmethod
    def create_test_report_base_part(class_obj):
        """测试报告中基础数据部分"""
        # 在新建的sheet表中进行报告的编写
        class_obj.write_cell('A1', '使用者：' + user)
        class_obj.sheet.range('A1').api.Font.Bold = True
        class_obj.write_cell('D1', '所属系统：' + organization)
        class_obj.sheet.range('D1').api.Font.Bold = True

        class_obj.write_cell('A6', '配置信息')
        class_obj.sheet.range('A6').api.Font.Bold = True
        class_obj.write_cell('A7', '地址和端口：' + serverIp)
        class_obj.write_cell('G7', '设备名称：' + deviceName)
        class_obj.write_cell('A8', '硬件系统：' + platformName)
        class_obj.write_cell('G8', '系统版本：' + platformVersion)
        class_obj.write_cell('A9', 'APP的名称：' + appPackage)
        class_obj.write_cell('G9', '启动界面名称：' + appActivity)

        class_obj.write_cell('A11', '用例执行情况')
        class_obj.sheet.range('A11').api.Font.Bold = True

    @staticmethod
    def create_test_result_part(class_obj):
        """测试报告中统计数据部分"""
        class_obj.write_cell('A3', '总用例数/条：' + str(Base.case_list_num))
        class_obj.sheet.range('A3').api.Font.Bold = True
        class_obj.write_cell('D3', '成功数/条：' + str(Base.step_num - Base.assert_fail_num - 1))
        class_obj.sheet.range('D3').api.Font.Bold = True
        class_obj.write_cell('G3', '失败数/条：' + str(Base.case_list_num - Base.step_num + Base.assert_fail_num + 1))
        class_obj.sheet.range('G3').api.Font.Bold = True
        if Base.case_list_num == Base.step_num - Base.assert_fail_num - 1:
            class_obj.write_cell('A4', '本次测试结果：测试通过')
            class_obj.sheet.range('A4').api.Font.Bold = True
            cell = class_obj.sheet.range('A4')
            cell.font.color = (0, 176, 80)
        else:
            class_obj.write_cell('A4', '本次测试结果：测试失败')
            class_obj.sheet.range('A4').api.Font.Bold = True
            cell = class_obj.sheet.range('A4')
            cell.font.color = (255, 0, 0)

    @staticmethod
    def create_testing_procedure(class_obj):
        """测试报告中测试步骤部分"""
        # 获取列表的长度
        s = len(Base.report_step_num)
        n = len(Base.report_step_data)
        # 将数据插入到工作表中
        for i in range(s):
            # 在 A 列中插入数据
            class_obj.write_cell(('A{}'.format(i + 12)), '步骤' + str(Base.report_step_num[i]) + ':')

        # 将数据插入到工作表中
        for i in range(n):
            # 在 B 列中插入数据
            class_obj.write_cell(('B{}'.format(i + 12)), Base.report_step_data[i])

    @staticmethod
    def create_test_report_insert_picture(class_obj):
        """Excel文档插入截图"""
        s = len(Base.report_step_num) + 14
        # 截图标题
        class_obj.write_cell(('A{}'.format(s-1)), '最后三个步骤截图：')
        class_obj.sheet.range(('A{}'.format(s-1))).api.Font.Bold = True
        
        # 获取图片路径列表
        pic_path_list = path_conversion(Base.report_pic_data)
        
        # 只处理实际存在的图片
        valid_pic_paths = [path for path in pic_path_list if os.path.exists(path)]
        
        if not valid_pic_paths:
            class_obj.write_cell(('A{}'.format(s)), '无有效截图数据')
            return

        # 插入最后三张有效的图片
        if len(valid_pic_paths) >= 3:
            class_obj.insert_picture(('A{}'.format(s)), valid_pic_paths[-3], 150, 267)
            class_obj.insert_picture(('D{}'.format(s)), valid_pic_paths[-2], 150, 267)
            class_obj.insert_picture(('G{}'.format(s)), valid_pic_paths[-1], 150, 267)
        elif len(valid_pic_paths) == 2:
            class_obj.insert_picture(('A{}'.format(s)), valid_pic_paths[-2], 150, 267)
            class_obj.insert_picture(('D{}'.format(s)), valid_pic_paths[-1], 150, 267)
        elif len(valid_pic_paths) == 1:
            class_obj.insert_picture(('A{}'.format(s)), valid_pic_paths[-1], 150, 267)