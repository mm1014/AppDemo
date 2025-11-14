# 主流程执行文件，非逻辑模块不要放到这里
from appium import webdriver
from functions.base import Base
from common.image_processing import ImageProcessing
from common.info_log import AppiumLogger
from common.report import Report
from common.server_config import serverIp, deviceName, platformName, platformVersion, appPackage, appActivity
import sys


class AppTest:
    """创建了一个AppTest执行main类，初始化方法__init__,执行测试用例方法execute_use_cases，关闭WebDriver实例end_program"""

    def __init__(self):
        # 读取配置文件(server_config类),设置Appium服务器的地址和端口
        self.server = serverIp
        # 设置被测试的App的相关信息
        self.desired_caps = {
            'deviceName': deviceName,  # 当前设备名称（随便填）
            'platformName': platformName,  # 系统（Android/ios）
            'platformVersion': platformVersion,  # 系统的版本
            'appPackage': appPackage,  # 启动的APP的名称-包名
            'appActivity': appActivity,  # 启动的APP的哪个界面-机电测试RF app
            "noReset": True,  # 不重置应用状态（避免重装）
        }

        # 创建WebDriver实例
        self.driver = webdriver.Remote(self.server, desired_capabilities=self.desired_caps)  #appinum地址以及desired_caps参数

        # # 获取Appium原始日志,打印到控制台
        # logs = self.driver.get_log('server')
        # for log in logs:
        #     print(log['message'])

        # 设置隐式等待时间为 10 秒
        self.driver.implicitly_wait(10)

        # 打印控制台信息
        print('加载客户端config.ini配置文件，初始化应用程序')

        # 创建测试报告
        self.ojb_report = Report()

    def execute_use_cases(self):
        """
        执行主流程的方法
        1、执行APP自动化前清除掉上次的截图
        2、调用 base.py 类，执行测试用例
        """

        # 打印日志
        print('加载日志信息模块')  # 打印控制台信息
        obj_logger = AppiumLogger('../log/appium.log')
        #obj_logger = AppiumLogger('/AppDemo/log/appium.log')
        obj_logger.log('info', '开始执行自动化脚本')

        # 执行APP自动化前清除掉上次的截图
        print('加载截图模块')  # 打印控制台信息
        obj_del_pic = ImageProcessing(self.driver)
        obj_del_pic.del_pic('../pic/')
        #obj_del_pic.del_pic('/AppDemo/pic/')

        # 生成测试报告
        print('创建Excel测试报告中，写入基础信息，请稍后……')
        self.ojb_report.create_test_report_base_part(self.ojb_report)

        try:
            # 调用 base.py 类，执行测试用例
            print('加载测试用例Excel数据')  # 打印控制台信息
            objA = Base(self.driver)
            # 运行启动
            objA.selection_function()
            # 执行成功的用例数
            if Base.case_list_num == Base.step_num - Base.assert_fail_num - 1:
                print('用例总数:', Base.case_list_num, '条', '  执行成功用例总数:', Base.step_num - Base.assert_fail_num
                      - 1, '条', '  本次测试结果：测试成功')
            else:
                print('用例总数:', Base.case_list_num, '条', '  执行成功用例总数:', Base.step_num - Base.assert_fail_num
                      - 1, '条', '  本次测试结果：测试失败')
            # 生成测试报告，计算测试结果部分
            self.ojb_report.create_test_result_part(self.ojb_report)
            # 生成测试报告，测试步骤部分
            self.ojb_report.create_testing_procedure(self.ojb_report)
            # 生成测试报告，插入图片部分
            self.ojb_report.create_test_report_insert_picture(self.ojb_report)
            self.ojb_report.close()
        except:
            # 生成测试报告,关闭Excel程序
            self.ojb_report.create_test_result_part(self.ojb_report)
            # 生成测试报告，测试步骤部分
            self.ojb_report.create_testing_procedure(self.ojb_report)
            # 生成测试报告，插入图片部分
            self.ojb_report.create_test_report_insert_picture(self.ojb_report)
            self.ojb_report.close()
            if Base.case_list_num > Base.step_num - Base.assert_fail_num - 1:
                print('用例总数:', Base.case_list_num, '条', '  执行成功用例总数:', Base.step_num - Base.assert_fail_num
                      - 1, '条', '  本次测试结果：测试失败')





        # 测试函数使用的使用实例，可作为后续编写使用文档作为例子
        # self.driver.find_element(by=By.ID, value='com.midea.wms_rf.debug:id/spinner_new').click()
        # self.driver.find_element(by=By.XPATH, value='//android.widget.LinearLayout[3]').click()
        # self.driver.find_element(by=By.ID, value='com.midea.wms_rf.debug:id/et_user_name').send_keys('oujb7')
        # # self.driver.find_element(By.XPATH, value="//android.widget.EditText[@text='请输入您的账号']").send_keys('oujb7')
        # self.driver.find_element(by=By.ID, value='com.midea.wms_rf.debug:id/et_pass_word').send_keys('ou-43882@@')
        # # self.driver.find_element(by=By.CLASS_NAME, value='android.widget.Button').click()
        # self.driver.find_element(By.XPATH, value="//android.widget.Button[@text='登      录']").click()
        # # 获取下拉列表元素
        # dropdown_list = self.driver.find_element(by=By.ID, value='com.midea.wms_rf.debug:id/spinner_new')
        # # 使用 Select 类来选择下拉列表中的元素
        # select = Select(dropdown_list)
        # select.select_by_visible_text('UAT')
        # # 或者您也可以使用 TouchAction 类来选择下拉列表中的元素
        # touch = TouchAction(self.driver)
        # touch.tap(x=dropdown_list.location['x'], y=dropdown_list.location['y'] + dropdown_list.size['height']).perform()
        # self.driver.find_element(by=By.XPATH, value='//android.widget.LinearLayout[3]').click()
        # self.driver.find_element(by=By.ID, value='com.midea.wms_rf.debug:id/et_user_name').send_keys('oujb7')
        # # 查找元素
        # element = self.driver.find_element(By.XPATH, value="//android.widget.TextView[@content-desc='机电RF-测试']")
        # # 长按元素3秒
        # action = TouchAction(self.driver)
        # action.long_press(element).wait(3000).release().perform()
        # # 查找要拖拽(来源source)的元素
        # source = self.driver.find_element(By.XPATH, value="//android.widget.TextView[@content-desc='机电RF-测试']")
        # # 创建TouchAction对象
        # action = TouchAction(self.driver)
        # # 拖拽元素到新目标(target_x,target_y）位置
        # action.long_press(source).move_to(x=500, y=500).release().perform()
        # # 查找起始元素
        # start_element = self.driver.find_element(By.XPATH, value="//android.widget.TextView[@content-desc='机电RF-测试']")
        # # 查找目标元素
        # end_element = self.driver.find_element(By.XPATH,
        #                                        value="//android.widget.TextView[@content-desc='Appium Settings']")
        # # 创建TouchAction对象
        # touch_action = TouchAction(self.driver)
        # # 执行拖拽操作
        # touch_action.long_press(start_element).move_to(end_element).release().perform()

        # 代码调试使用
        # self.driver.find_element(by=By.ID, value='com.midea.wms_rf.debug:id/spinner_new').click()
        # self.driver.find_element(by=By.XPATH, value='//android.widget.LinearLayout[3]').click()
        # self.driver.find_element(by=By.ID, value='com.midea.wms_rf.debug:id/et_user_name').send_keys('oujb7')
        # self.driver.find_element(by=By.ID, value='com.midea.wms_rf.debug:id/et_pass_word').send_keys('ou-43882@@')
        #
        # self.driver.tap([(334, 598)])
        # # 创建一个 TouchAction 实例
        # action = TouchAction(self.driver)
        #
        # # 点击屏幕上的某个坐标点
        # action.tap(x=291, y=780).perform()
        # print(11111111111111)

        # self.driver.find_element(By.XPATH, value="//android.widget.Button[@text='登      录']").click()
        # self.driver.find_element(by=By.ID, value='com.midea.wms_rf.debug:id/tv_dialog_conform').click()
        # self.driver.find_element(by=By.ID, value='com.midea.wms_rf.debug:id/tv_dialog_conform').click()
        # self.driver.find_element(by=By.ID, value='com.midea.wms_rf.debug:id/ll_wh').click()
        # obj_wipe = MobileOperation(self.driver)
        # obj_wipe.wipe_up()
        # obj_wipe.wipe_down()

        obj_logger.log('info', '自动化脚本运行结束')




    def end_program(self):
        # 关闭WebDriver实例,退出程序
        self.driver.close_app()
        self.driver.quit()
        sys.exit()

    def restart(self):
        # 重置相关数据
        Base.case_list_num = 0  # 总用例数
        Base.executions = 0  # 截图计数
        Base.step_num = 1  # 执行步骤计数
        Base.report_step_num = []  # 测试报告步骤
        Base.report_step_data = []  # 测试报告数据
        Base.report_pic_data = []  # 测试报告截图数据
        Base.assert_fail_num = 0  # 断言失败次数

        # 关闭WebDriver实例,退出程序
        self.driver.close_app()
        self.driver.quit()



if __name__ == '__main__':
    while True:
        app_test = AppTest()
        app_test.execute_use_cases()
        print('*' * 70)
        print('*****     1、测试用例执行的步骤截图位于 pic 目录下')
        print('*****     2、自动生成的测试报告位于 reports 目录下')
        print('*****     3、测试用例文件存放于 testcase 目录下')
        print('*****     4、图像对比查找的图片源文件存放于 target_pic 目录下')
        print('*****     5、配置文件存放于 config 目录下')
        print('*' * 70)
        user_input = input("运行完毕,输入字符 r，按 Enter 再次运行，输入任意字符，按Enter 退出程序：")
        if user_input == 'r':
            app_test.restart()
            continue
        else:
            app_test.end_program()
            break





