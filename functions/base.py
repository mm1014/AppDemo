import time
from functions.base_find_element import BaseFindElement
from functions.assertion import Assert
from functions.mobile_operation import MobileOperation

from common.read_use_case import read_use_case_data_list
from common.image_processing import ImageProcessing
from common.info_log import AppiumLogger

import math


class Base(BaseFindElement, MobileOperation, Assert):
    """
    加载用例，根据关键字查找相应的方法:
    serial_number 序号
    case_list_key 数字关键字key
    case_list_function_key 函数关键字key
    use_case_description 用例描述
    parameter_list  参数列表，暂时支持配置5个参数

    # 1、加载的用例数据
    # 2、调用相应的封装的方法
    # 3、main函数执行的数据
    """
    # 全局变量
    case_list_num = 0  # 总用例数
    executions = 0   # 测试计数
    step_num = 1  # 执行步骤计数
    report_step_num = []  # 测试报告步骤
    report_step_data = []  # 测试报告数据
    report_pic_data = []  # 测试报告截图数据
    assert_fail_num = 0  # 断言失败次数

    def __init__(self, driver):
        super().__init__(driver)
        # 加载测试用例数据
        excel_case_data = read_use_case_data_list()
        self.case_list_key = excel_case_data[1]
        self.case_list_function_key = excel_case_data[2]
        self.parameters1 = excel_case_data[4][0]
        self.parameters2 = excel_case_data[4][1]
        self.parameters3 = excel_case_data[4][2]
        self.parameters4 = excel_case_data[4][3]
        self.parameters5 = excel_case_data[4][4]
        Base.case_list_num = len(self.case_list_key)
        Base.executions = len(self.case_list_key)
        print('测试用例总数：', Base.executions, '条')

    def selection_function(self):
        """根据用例list_key或者function_key，筛选相应的方法"""
        for list_key, function_key, parameter1, parameter2, parameter3, parameter4, parameter5 in zip(
                self.case_list_key, self.case_list_function_key, self.parameters1, self.parameters2, self.parameters3,
                self.parameters4, self.parameters5):

            # 输出控制台信息
            print('执行测试用例步骤：', Base.step_num)
            Base.step_num = Base.step_num + 1
            # 测试报告输出的步骤
            Base.report_step_num.append(Base.step_num - 1)

            # 打印日志
            obj_logger_base = AppiumLogger('../log/appium.log')
            #obj_logger_base = AppiumLogger('/AppDemo/log/appium.log')
            obj_logger_base.log('info', '加载EXCEL数据')

            # 强制等待模拟器组件显示后再截图
            time.sleep(1)
            # 调用图像处理类image_processing,每执行一个步骤就截一张图
            obj_pic = ImageProcessing(self.driver)
            obj_pic.screenshot('../pic/')
            #obj_pic.screenshot('/AppDemo/pic/')
            # 截图路径
            Base.report_pic_data.append(ImageProcessing.screenshot_path)

            # By.ID: 根据元素的 ID 查找 并输入参数
            if list_key == 1000 or function_key == 'find_element_by_id_send':
                print('元素定位法：根据元素的ID查找并输入参数')
                Base.report_step_data.append('元素定位法：根据元素的ID查找并输入参数')
                self.find_element_by_id_send(parameter1, parameter2)

            # By.NAME: 根据元素的名称查找 并输入参数
            if list_key == 1001 or function_key == 'find_element_by_name_send':
                print('元素定位法：根据元素的名称查找并输入参数')
                Base.report_step_data.append('元素定位法：根据元素的名称查找并输入参数')
                self.find_element_by_name_send(parameter1, parameter2)

            # By.XPATH: 根据元素的 XPath 查找 并输入参数
            if list_key == 1002 or function_key == 'find_element_by_xpath_send':
                print('根据元素的XPath查找并输入参数')
                Base.report_step_data.append('元素定位法：根据元素的XPath查找并输入参数')
                self.find_element_by_xpath_send(parameter1, parameter2)

            # By.LINK_TEXT: 根据元素的链接文本查找 并输入参数
            if list_key == 1003 or function_key == 'find_element_by_link_text_send':
                print('根据元素的链接文本查找并输入参数')
                Base.report_step_data.append('元素定位法：根据元素的链接文本查找并输入参数')
                self.find_element_by_link_text_send(parameter1, parameter2)

            # By.PARTIAL_LINK_TEXT: 根据元素的部分链接文本查找 并输入参数
            if list_key == 1004 or function_key == 'find_element_by_partial_link_text_send':
                print('根据元素的部分链接文本查找并输入参数')
                Base.report_step_data.append('元素定位法：根据元素的部分链接文本查找并输入参数')
                self.find_element_by_partial_link_text_send(parameter1, parameter2)

            # By.TAG_NAME: 根据元素的标签名称查找 并输入参数
            if list_key == 1005 or function_key == 'find_element_by_tag_name_send':
                print('根据元素的标签名称查找并输入参数')
                Base.report_step_data.append('元素定位法：根据元素的标签名称查找并输入参数')
                self.find_element_by_tag_name_send(parameter1, parameter2)

            # By.CLASS_NAME: 根据元素的类名查找 并输入参数
            if list_key == 1006 or function_key == 'find_element_by_class_name_send':
                print('根据元素的类名查找并输入参数')
                Base.report_step_data.append('元素定位法：根据元素的类名查找并输入参数')
                self.find_element_by_class_name_send(parameter1, parameter2)

            # By.CSS_SELECTOR: 根据元素的 CSS 选择器查找 并输入参数
            if list_key == 1007 or function_key == 'find_element_by_css_selector_send':
                print('根据元素的CSS选择器查找并输入参数')
                Base.report_step_data.append('元素定位法：根据元素的CSS选择器查找并输入参数')
                self.find_element_by_css_selector_send(parameter1, parameter2)

            # 2、查找定位元素方法并点击
            # By.ID: 根据元素的 ID 查找  并点击
            if list_key == 1008 or function_key == 'find_element_by_id_click':
                print('根据元素的ID查找并点击')
                Base.report_step_data.append('元素定位法：根据元素的ID查找并点击')
                self.find_element_by_id_click(parameter1)

            # By.NAME: 根据元素的名称查找  并点击
            if list_key == 1009 or function_key == 'find_element_by_name_click':
                print('根据元素的名称查找并点击')
                Base.report_step_data.append('元素定位法：根据元素的名称查找并点击')
                self.find_element_by_name_click(parameter1)

            # By.XPATH: 根据元素的 XPath 查找  并点击
            if list_key == 1010 or function_key == 'find_element_by_xpath_click':
                print('根据元素的XPath查找并点击')
                Base.report_step_data.append('元素定位法：根据元素的XPath查找并点击')
                self.find_element_by_xpath_click(parameter1)

            # By.LINK_TEXT: 根据元素的链接文本查找  并点击
            if list_key == 1011 or function_key == 'find_element_by_link_text_click':
                print('根据元素的链接文本查找并点击')
                Base.report_step_data.append('元素定位法：根据元素的链接文本查找并点击')
                self.find_element_by_link_text_click(parameter1)

            # By.PARTIAL_LINK_TEXT: 根据元素的部分链接文本查找  并点击
            if list_key == 1012 or function_key == 'find_element_by_partial_link_text_click':
                print('根据元素的部分链接文本查找并点击')
                Base.report_step_data.append('元素定位法：根据元素的部分链接文本查找并点击')
                self.find_element_by_partial_link_text_click(parameter1)

            # By.TAG_NAME: 根据元素的标签名称查找  并点击
            if list_key == 1013 or function_key == 'find_element_by_tag_name_click':
                print('根据元素的标签名称查找并点击')
                Base.report_step_data.append('元素定位法：根据元素的标签名称查找并点击')
                self.find_element_by_tag_name_click(parameter1)

            # By.CLASS_NAME: 根据元素的类名查找  并点击
            if list_key == 1014 or function_key == 'find_element_by_class_name_click':
                print('根据元素的类名查找并点击')
                Base.report_step_data.append('元素定位法：根据元素的类名查找并点击')
                self.find_element_by_class_name_click(parameter1)

            # By.CSS_SELECTOR: 根据元素的 CSS 选择器查找  并点击
            if list_key == 1015 or function_key == 'find_element_by_css_selector_click':
                print('根据元素的CSS选择器查找并点击')
                Base.report_step_data.append('元素定位法：根据元素的CSS选择器查找并点击')
                self.find_element_by_css_selector_click(parameter1)

            # 点击下拉列表并选定相应的列表元素:使用By.ID定位下拉列表
            if list_key == 1016 or function_key == 'select_dropdown_list_by_id':
                print('点击下拉列表并选定相应的列表元素,使用By.ID定位下拉列表')
                Base.report_step_data.append('元素定位法：点击下拉列表并选定相应的列表元素,使用By.ID定位下拉列表')
                self.select_dropdown_list_by_id(parameter1, parameter2)

            # 点击下拉列表并选定相应的列表元素:使用By.XPATH定位下拉列表
            if list_key == 1017 or function_key == 'select_dropdown_list_by_xpath':
                print('点击下拉列表并选定相应的列表元素,使用By.XPATH定位下拉列表')
                Base.report_step_data.append('元素定位法：点击下拉列表并选定相应的列表元素,使用By.XPATH定位下拉列表')
                self.select_dropdown_list_by_xpath(parameter1, parameter2)

            # 点击下拉列表并选定相应的列表元素:使用By.NAME定位下拉列表
            if list_key == 1018 or function_key == 'select_dropdown_list_by_name':
                print('点击下拉列表并选定相应的列表元素,使用By.NAME定位下拉列表')
                Base.report_step_data.append('元素定位法：点击下拉列表并选定相应的列表元素,使用By.NAME定位下拉列表')
                self.select_dropdown_list_by_name(parameter1, parameter2)

            # 点击下拉列表并选定相应的列表元素:使用By.CLASS_NAME定位下拉列表
            if list_key == 1019 or function_key == 'select_dropdown_list_by_class_name':
                print('点击下拉列表并选定相应的列表元素,使用By.CLASS_NAME定位下拉列表')
                Base.report_step_data.append('元素定位法：点击下拉列表并选定相应的列表元素,使用By.CLASS_NAME定位下拉列表')
                self.select_dropdown_list_by_class_name(parameter1, parameter2)

            # 点击下拉列表并选定相应的列表元素:使用By.TAG_NAME定位下拉列表
            if list_key == 1020 or function_key == 'select_dropdown_list_by_tag_name':
                print('点击下拉列表并选定相应的列表元素,使用By.TAG_NAME定位下拉列表')
                Base.report_step_data.append('元素定位法：点击下拉列表并选定相应的列表元素,使用By.TAG_NAME定位下拉列表')
                self.select_dropdown_list_by_tag_name(parameter1, parameter2)

            # 点击下拉列表并选定相应的列表元素:使用By.LINK_TEXT定位下拉列表
            if list_key == 1021 or function_key == 'select_dropdown_list_by_link_text':
                print('点击下拉列表并选定相应的列表元素,使用By.LINK_TEXT定位下拉列表')
                Base.report_step_data.append('元素定位法：点击下拉列表并选定相应的列表元素,使用By.LINK_TEXT定位下拉列表')
                self.select_dropdown_list_by_link_text(parameter1, parameter2)

            # 点击下拉列表并选定相应的列表元素:使用By.CSS_SELECTOR定位下拉列表
            if list_key == 1022 or function_key == 'select_dropdown_list_by_css_selector':
                print('点击下拉列表并选定相应的列表元素,使用By.CSS_SELECTOR定位下拉列表')
                Base.report_step_data.append('元素定位法：点击下拉列表并选定相应的列表元素,使用By.CSS_SELECTOR定位下拉列表')
                self.select_dropdown_list_by_css_selector(parameter1, parameter2)

            # 点击下拉列表并选定相应的列表元素:使用By.PARTIAL_LINK_TEXT定位下拉列表
            if list_key == 1023 or function_key == 'select_dropdown_list_by_partial_link_text':
                print('点击下拉列表并选定相应的列表元素,使用By.PARTIAL_LINK_TEXT定位下拉列表')
                Base.report_step_data.append('元素定位法：点击下拉列表并选定相应的列表元素,使用By.PARTIAL_LINK_TEXT定位下拉列表')
                self.select_dropdown_list_by_partial_link_text(parameter1, parameter2)

            # 向上滑动屏幕
            if list_key == 1024 or function_key == 'wipe_up':
                print('向上滑动屏幕')
                Base.report_step_data.append('硬件操作：向上滑动屏幕')
                self.wipe_up()

            # 向下滑动屏幕
            if list_key == 1025 or function_key == 'wipe_down':
                print('向下滑动屏幕')
                Base.report_step_data.append('硬件操作：向下滑动屏幕')
                self.wipe_down()

            # 向左滑动屏幕
            if list_key == 1026 or function_key == 'wipe_left':
                print('向左滑动屏幕')
                Base.report_step_data.append('硬件操作：向左滑动屏幕')
                self.wipe_left()

            # 向右滑动屏幕
            if list_key == 1027 or function_key == 'wipe_right':
                print('向右滑动屏幕')
                Base.report_step_data.append('硬件操作：向右滑动屏幕')
                self.wipe_right()

            # 自定义滑动屏幕
            if list_key == 1028 or function_key == 'wipe_custom':
                print('自定义滑动屏幕')
                Base.report_step_data.append('硬件操作：自定义滑动屏幕')
                parameter1 = int(parameter1)
                parameter2 = int(parameter2)
                parameter3 = int(parameter3)
                parameter4 = int(parameter4)
                parameter5 = int(parameter5)
                self.wipe_custom(parameter1, parameter2, parameter3, parameter4, parameter5)

            # 等待一段时间在运行 duration：时长/秒
            if list_key == 1029 or function_key == 'run_wait':
                parameter1 = float(parameter1)
                print('等待', parameter1, '秒，再执行测试用例')
                str_pr = '硬件操作：等待' + str(parameter1) + '秒，再执行测试用例'
                Base.report_step_data.append(str_pr)
                self.run_wait(int(parameter1))

            # 使用By.ID定位查找元素并长按duration秒
            if list_key == 1030 or function_key == 'find_element_long_press_by_id':
                print('使用By.ID定位查找元素并长按duration秒')
                Base.report_step_data.append('元素定位法：使用By.ID定位查找元素并长按duration秒')
                self.find_element_long_press_by_id(parameter1, parameter2)

            # 使用By.XPATH定位查找元素并长按duration秒
            if list_key == 1031 or function_key == 'find_element_long_press_by_xpath':
                print('使用By.XPATH定位查找元素并长按duration秒')
                Base.report_step_data.append('元素定位法：使用By.XPATH定位查找元素并长按duration秒')
                self.find_element_long_press_by_xpath(parameter1, parameter2)

            # 使用By.NAME定位查找元素并长按duration秒
            if list_key == 1032 or function_key == 'find_element_long_press_by_name':
                print('使用By.NAME定位查找元素并长按duration秒')
                Base.report_step_data.append('元素定位法：使用By.NAME定位查找元素并长按duration秒')
                self.find_element_long_press_by_name(parameter1, parameter2)

            # 使用By.CLASS_NAME定位查找元素并长按duration秒
            if list_key == 1033 or function_key == 'find_element_long_press_by_class_name':
                print('使用By.CLASS_NAME定位查找元素并长按duration秒')
                Base.report_step_data.append('元素定位法：使用By.CLASS_NAME定位查找元素并长按duration秒')
                self.find_element_long_press_by_class_name(parameter1, parameter2)

            # 使用By.TAG_NAME定位查找元素并长按duration秒
            if list_key == 1034 or function_key == 'find_element_long_press_by_tag_name':
                print('使用By.TAG_NAME定位查找元素并长按duration秒')
                Base.report_step_data.append('元素定位法：使用By.TAG_NAME定位查找元素并长按duration秒')
                self.find_element_long_press_by_tag_name(parameter1, parameter2)

            # 使用By.LINK_TEXT定位查找元素并长按duration秒
            if list_key == 1035 or function_key == 'find_element_long_press_by_link_text':
                print('使用By.LINK_TEXT定位查找元素并长按duration秒')
                Base.report_step_data.append('元素定位法：使用By.LINK_TEXT定位查找元素并长按duration秒')
                self.find_element_long_press_by_link_text(parameter1, parameter2)

            # 使用By.CSS_SELECTOR定位查找元素并长按duration秒
            if list_key == 1036 or function_key == 'find_element_long_press_by_css_selector':
                print('使用By.CSS_SELECTOR定位查找元素并长按duration秒')
                Base.report_step_data.append('元素定位法：使用By.CSS_SELECTOR定位查找元素并长按duration秒')
                self.find_element_long_press_by_css_selector(parameter1, parameter2)

            # 使用By.PARTIAL_LINK_TEXT定位查找元素并长按duration秒
            if list_key == 1037 or function_key == 'find_element_long_press_by_partial_link_text':
                print('使用By.PARTIAL_LINK_TEXT定位查找元素并长按duration秒')
                Base.report_step_data.append('元素定位法：使用By.PARTIAL_LINK_TEXT定位查找元素并长按duration秒')
                self.find_element_long_press_by_partial_link_text(parameter1, parameter2)

            # 使用By.ID定位元素并拖拽到目标坐标(target_x,target_y）位置
            if list_key == 1038 or function_key == 'find_element_drag_by_id':
                print('使用By.ID定位元素并拖拽到目标坐标(target_x,target_y）位置')
                Base.report_step_data.append('元素定位法：使用By.ID定位元素并拖拽到目标坐标(target_x,target_y）位置')
                self.find_element_drag_by_id(parameter1, parameter2, parameter3)

            # 使用by_xpath定位元素并拖拽到目标坐标(target_x,target_y）位置
            if list_key == 1039 or function_key == 'find_element_drag_by_xpath':
                print('使用by_xpath定位元素并拖拽到目标坐标(target_x,target_y）位置')
                Base.report_step_data.append('元素定位法：使用by_xpath定位元素并拖拽到目标坐标(target_x,target_y）位置')
                self.find_element_drag_by_xpath(parameter1, parameter2, parameter3)

            # 使用by_name定位元素并拖拽到目标坐标(target_x,target_y）位置
            if list_key == 1040 or function_key == 'find_element_drag_by_name':
                print('使用by_name定位元素并拖拽到目标坐标(target_x,target_y）位置')
                Base.report_step_data.append('元素定位法：使用by_name定位元素并拖拽到目标坐标(target_x,target_y）位置')
                self.find_element_drag_by_name(parameter1, parameter2, parameter3)

            # 使用by_class_name定位元素并拖拽到目标坐标(target_x,target_y）位置
            if list_key == 1041 or function_key == 'find_element_drag_by_class_name':
                print('使用by_class_name定位元素并拖拽到目标坐标(target_x,target_y）位置')
                Base.report_step_data.append('元素定位法：使用by_class_name定位元素并拖拽到目标坐标(target_x,target_y）位置')
                self.find_element_drag_by_class_name(parameter1, parameter2, parameter3)

            # 使用by_tag_name定位元素并拖拽到目标坐标(target_x,target_y）位置
            if list_key == 1042 or function_key == 'find_element_drag_by_tag_name':
                print('使用by_tag_name定位元素并拖拽到目标坐标(target_x,target_y）位置')
                Base.report_step_data.append('元素定位法：使用by_tag_name定位元素并拖拽到目标坐标(target_x,target_y）位置')
                self.find_element_drag_by_tag_name(parameter1, parameter2, parameter3)

            # 使用by_link_text定位元素并拖拽到目标坐标(target_x,target_y）位置
            if list_key == 1043 or function_key == 'find_element_drag_by_link_text':
                print('使用by_link_text定位元素并拖拽到目标坐标(target_x,target_y）位置')
                Base.report_step_data.append('元素定位法：使用by_link_text定位元素并拖拽到目标坐标(target_x,target_y）位置')
                self.find_element_drag_by_link_text(parameter1, parameter2, parameter3)

            # 使用by_css_selector定位元素并拖拽到目标坐标(target_x,target_y）位置
            if list_key == 1044 or function_key == 'find_element_drag_by_css_selector':
                print('使用by_css_selector定位元素并拖拽到目标坐标(target_x,target_y）位置')
                Base.report_step_data.append('元素定位法：使用by_css_selector定位元素并拖拽到目标坐标(target_x,target_y）位置')
                self.find_element_drag_by_css_selector(parameter1, parameter2, parameter3)

            # 使用by_partial_link_text定位元素并拖拽到目标坐标(target_x,target_y）位置
            if list_key == 1045 or function_key == 'find_element_drag_by_partial_link_text':
                print('使用by_partial_link_text定位元素并拖拽到目标坐标(target_x,target_y）位置')
                Base.report_step_data.append('元素定位法：使用by_partial_link_text定位元素并拖拽到目标坐标(target_x,target_y）位置')
                self.find_element_drag_by_partial_link_text(parameter1, parameter2, parameter3)

            # 把一个元素拖到另一个元素上面
            if list_key == 1046 or function_key == 'drag_element_onto_another_element':
                print('把一个元素拖到另一个元素上面')
                Base.report_step_data.append('元素定位法：把一个元素拖到另一个元素上面')
                self.drag_element_onto_another_element(parameter1, parameter2, parameter3, parameter4)

            # 通过图像对比来查找目标图像坐标并点击
            if list_key == 1047 or function_key == 'image_contrast_tap':
                print('通过图像对比来查找目标图像坐标并点击: 查找的来源图片资源：' + obj_pic.screenshot_path)
                Base.report_step_data.append('图像对比法：通过图像对比来查找目标图像坐标并点击')
                tap_point = obj_pic.image_contrast(obj_pic.screenshot_path, parameter1, parameter2)
                print('执行点击屏幕坐标点：' + str(tap_point))
                self.driver.tap([(tap_point[0], tap_point[1])])

            # 通过图像对比来查找目标图像中心点坐标并点击，然后输入数据（支持英文字符，发送给APP，备注输入焦点比较指定的APP上）
            if list_key == 1048 or function_key == 'keyboard_entry':
                print('通过图像对比来查找目标图像中心点坐标并点击，然后输入数据: 查找的来源图片资源：' + obj_pic.screenshot_path)
                Base.report_step_data.append('图像对比法：通过图像对比来查找目标图像中心点坐标并点击，然后输入数据（支持英文字符，发送给APP，备注输入焦点比较指定的APP上）')
                tap_point = obj_pic.image_contrast(obj_pic.screenshot_path, parameter1, parameter2, parameter3)
                print('执行点击屏幕坐标点：' + str(tap_point))
                self.driver.tap([(tap_point[0], tap_point[1])])
                print('模拟键盘输入英文')
                self.keyboard_entry(parameter2)

            # 通过图像对比来查找目标图像中心点坐标并点击，然后输入数据（支持中文，发送给APP，备注输入焦点比较指定的APP上）
            if list_key == 1049 or function_key == 'keyboard_entry_chinese':
                print('通过图像对比来查找目标图像中心点坐标并点击，然后输入数据: 查找的来源图片资源：' + obj_pic.screenshot_path)
                Base.report_step_data.append('图像对比法：通过图像对比来查找目标图像中心点坐标并点击，然后输入数据（支持中文，发送给APP，备注输入焦点比较指定的APP上）')
                tap_point = obj_pic.image_contrast(obj_pic.screenshot_path, parameter1, parameter2, parameter3)
                print('执行点击屏幕坐标点：' + str(tap_point))
                self.driver.tap([(tap_point[0], tap_point[1])])
                print('模拟键盘输入中文')
                self.keyboard_entry_chinese(parameter2)

            # 通过图像对比来查找目标图像并以150毫秒是速度向上滑动
            if list_key == 1050 or function_key == 'image_location_wipe_up':
                print('通过图像对比来查找目标图像并以150毫秒是速度向上滑动: 查找的来源图片资源：' + obj_pic.screenshot_path)
                Base.report_step_data.append('图像对比法：通过图像对比来查找目标图像并以150毫秒是速度向上滑动')
                tap_point = obj_pic.image_contrast(obj_pic.screenshot_path, parameter1, parameter2, parameter3)
                print('滑动起始坐标点：' + str(tap_point))
                self.wipe_custom(tap_point[0], tap_point[1], tap_point[0], tap_point[1] * 0.2, 150)

            # 通过图像对比来查找目标图像并以150毫秒是速度向下滑动
            if list_key == 1051 or function_key == 'image_location_wipe_down':
                print('通过图像对比来查找目标图像并以150毫秒是速度向下滑动: 查找的来源图片资源：' + obj_pic.screenshot_path)
                Base.report_step_data.append('图像对比法：通过图像对比来查找目标图像并以150毫秒是速度向下滑动')
                tap_point = obj_pic.image_contrast(obj_pic.screenshot_path, parameter1, parameter2, parameter3)
                print('滑动起始坐标点：' + str(tap_point))
                self.wipe_custom(tap_point[0], tap_point[1], tap_point[0], tap_point[1] * 3, 150)

            # 通过图像对比来查找目标图像并以150毫秒是速度向左滑动
            if list_key == 1052 or function_key == 'image_location_wipe_left':
                print('通过图像对比来查找目标图像并以150毫秒是速度向左滑动: 查找的来源图片资源：' + obj_pic.screenshot_path)
                Base.report_step_data.append('图像对比法：通过图像对比来查找目标图像并以150毫秒是速度向左滑动')
                tap_point = obj_pic.image_contrast(obj_pic.screenshot_path, parameter1, parameter2, parameter3)
                print('滑动起始坐标点：' + str(tap_point))
                self.wipe_custom(tap_point[0], tap_point[1], tap_point[0] * 0.2, tap_point[1], 150)

            # 通过图像对比来查找目标图像并以150毫秒是速度向右滑动
            if list_key == 1053 or function_key == 'image_location_wipe_right':
                print('通过图像对比来查找目标图像并以150毫秒是速度向右滑动: 查找的来源图片资源：' + obj_pic.screenshot_path)
                Base.report_step_data.append('图像对比法：通过图像对比来查找目标图像并以150毫秒是速度向右滑动')
                tap_point = obj_pic.image_contrast(obj_pic.screenshot_path, parameter1, parameter2, parameter3)
                print('滑动起始坐标点：' + str(tap_point))
                self.wipe_custom(tap_point[0], tap_point[1], tap_point[0] * 3, tap_point[1], 150)

            # 通过阈值对比判断是找到正确的图像区域(数值大于该阈值表示找到图像)
            if list_key == 5000 or function_key == 'assert_by_pic':
                print('通过图像对比阈值来判断是找到正确的图像区域(数值大于该阈值表示找到图像)，查找的来源图片资源：' + obj_pic.screenshot_path)
                Base.report_step_data.append('断言：通过图像对比阈值来判断是找到正确的图像区域(数值大于该阈值表示找到图像)')
                obj_pic.image_contrast(obj_pic.screenshot_path, parameter1, parameter2, parameter3)
                # if ImageProcessing.threshold >= float(parameter2):
                #     print('断言结果：阀值', ImageProcessing.threshold, '>=输入的判断值', float(parameter2), '，断言成功')
                # else:
                #     print('断言结果：阀值', ImageProcessing.threshold, '<输入的判断值', float(parameter2), '，断言失败')
                self.assert_by_pic(ImageProcessing.threshold, parameter2)
                Base.assert_fail_num = Base.assert_fail_num + self.fail_num

            # By.ID: 根据元素的 ID 查找元素是否存在
            if list_key == 5001 or function_key == 'assert_find_element_by_id':
                print('断言：根据元素的ID查找元素是否存在')
                Base.report_step_data.append('断言：根据元素的ID查找元素是否存在')
                self.assert_find_element_by_id(parameter1)
                Base.assert_fail_num = Base.assert_fail_num + self.fail_num

            # 断言：根据元素的名称NAME查找元素
            if list_key == 5002 or function_key == 'assert_find_element_by_name':
                print('断言：根据元素的名称NAME查找元素')
                Base.report_step_data.append('断言：根据元素的名称NAME查找元素')
                self.assert_find_element_by_name(parameter1)
                Base.assert_fail_num = Base.assert_fail_num + self.fail_num

            # 断言：根据元素的 XPath 查找元素
            if list_key == 5003 or function_key == 'assert_find_element_by_xpath':
                print('断言：根据元素的 XPath 查找元素')
                Base.report_step_data.append('断言：根据元素的 XPath 查找元素')
                self.assert_find_element_by_xpath(parameter1)
                Base.assert_fail_num = Base.assert_fail_num + self.fail_num

            # 断言：根据元素的 LINK_TEXT 查找元素
            if list_key == 5004 or function_key == 'assert_find_element_by_link_text':
                print('断言：根据元素的 LINK_TEXT 查找元素')
                Base.report_step_data.append('断言：根据元素的 LINK_TEXT 查找元素')
                self.assert_find_element_by_link_text(parameter1)
                Base.assert_fail_num = Base.assert_fail_num + self.fail_num

            # 断言：根据元素的 PARTIAL_LINK_TEXT 查找元素
            if list_key == 5005 or function_key == 'assert_find_element_by_partial_link_text':
                print('断言：根据元素的 PARTIAL_LINK_TEXT 查找元素')
                Base.report_step_data.append('断言：根据元素的 PARTIAL_LINK_TEXT 查找元素')
                self.assert_find_element_by_partial_link_text(parameter1)
                Base.assert_fail_num = Base.assert_fail_num + self.fail_num

            # 断言：根据元素的 TAG_NAME 查找元素
            if list_key == 5006 or function_key == 'assert_find_element_by_tag_name':
                print('断言：根据元素的 TAG_NAME 查找元素')
                Base.report_step_data.append('断言：根据元素的 TAG_NAME 查找元素')
                self.assert_find_element_by_tag_name(parameter1)
                Base.assert_fail_num = Base.assert_fail_num + self.fail_num

            # 断言：根据元素的 CLASS_NAME 查找元素
            if list_key == 5007 or function_key == 'assert_find_element_by_class_name':
                print('断言：根据元素的 CLASS_NAME 查找元素')
                Base.report_step_data.append('断言：根据元素的 CLASS_NAME 查找元素')
                self.assert_find_element_by_class_name(parameter1)
                Base.assert_fail_num = Base.assert_fail_num + self.fail_num

            # 断言：根据元素的 CSS_SELECTOR 查找元素
            if list_key == 5008 or function_key == 'assert_find_element_by_css_selector':
                print('断言：根据元素的 CSS_SELECTOR 查找元素')
                Base.report_step_data.append('断言：根据元素的 CSS_SELECTOR 查找元素')
                self.assert_find_element_by_css_selector(parameter1)
                Base.assert_fail_num = Base.assert_fail_num + self.fail_num

                # 截取最后一张图片
            Base.executions = Base.executions - 1
            if Base.executions == 0:
                # 强制等待模拟器组件显示后再截图
                time.sleep(2)
                # 调用图像处理类image_processing,每执行一个步骤就截一张图
                obj_pic = ImageProcessing(self.driver)
                obj_pic.screenshot('../main/pic/')
                #obj_pic.screenshot('/AppDemo/pic/')
                # 最后一张截图路径
                Base.report_pic_data.append(ImageProcessing.screenshot_path)

# if __name__ == '__main__':
#     app_test = Base(driver=1)
