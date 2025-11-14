from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from appium.webdriver.common.touch_action import TouchAction


class BaseFindElement:
    """
    封装appium接口方法
    1、查找定位元素方法并输入参数
    2、查找定位元素方法并点击
    """

    def __init__(self, driver):
        self.driver = driver

    # 查找定位元素方法
    # By.ID: 根据元素的 ID 查找 并输入参数
    def find_element_by_id_send(self, element_id, element_str):
        return self.driver.find_element(by=By.ID, value=element_id).send_keys(element_str)

    # By.NAME: 根据元素的名称查找 并输入参数
    def find_element_by_name_send(self, element_id, element_str):
        return self.driver.find_element(by=By.NAME, value=element_id).send_keys(element_str)

    # By.XPATH: 根据元素的 XPath 查找 并输入参数
    def find_element_by_xpath_send(self, element_id, element_str):
        return self.driver.find_element(by=By.XPATH, value=element_id).send_keys(element_str)

    # By.LINK_TEXT: 根据元素的链接文本查找 并输入参数
    def find_element_by_link_text_send(self, element_id, element_str):
        return self.driver.find_element(by=By.LINK_TEXT, value=element_id).send_keys(element_str)

    # By.PARTIAL_LINK_TEXT: 根据元素的部分链接文本查找 并输入参数
    def find_element_by_partial_link_text_send(self, element_id, element_str):
        return self.driver.find_element(by=By.PARTIAL_LINK_TEXT, value=element_id).send_keys(element_str)

    # By.TAG_NAME: 根据元素的标签名称查找 并输入参数
    def find_element_by_tag_name_send(self, element_id, element_str):
        return self.driver.find_element(by=By.TAG_NAME, value=element_id).send_keys(element_str)

    # By.CLASS_NAME: 根据元素的类名查找 并输入参数
    def find_element_by_class_name_send(self, element_id, element_str):
        return self.driver.find_element(by=By.CLASS_NAME, value=element_id).send_keys(element_str)

    # By.CSS_SELECTOR: 根据元素的 CSS 选择器查找 并输入参数
    def find_element_by_css_selector_send(self, element_id, element_str):
        return self.driver.find_element(by=By.CSS_SELECTOR, value=element_id).send_keys(element_str)

    # 2、查找定位元素方法并点击
    # By.ID: 根据元素的 ID 查找  并点击
    def find_element_by_id_click(self, element_id):
        return self.driver.find_element(by=By.ID, value=element_id).click()

    # By.NAME: 根据元素的名称查找  并点击
    def find_element_by_name_click(self, element_id):
        return self.driver.find_element(by=By.NAME, value=element_id).click()

    # By.XPATH: 根据元素的 XPath 查找  并点击
    def find_element_by_xpath_click(self, element_id):
        return self.driver.find_element(by=By.XPATH, value=element_id).click()

    # By.LINK_TEXT: 根据元素的链接文本查找  并点击
    def find_element_by_link_text_click(self, element_id):
        return self.driver.find_element(by=By.LINK_TEXT, value=element_id).click()

    # By.PARTIAL_LINK_TEXT: 根据元素的部分链接文本查找  并点击
    def find_element_by_partial_link_text_click(self, element_id):
        return self.driver.find_element(by=By.PARTIAL_LINK_TEXT, value=element_id).click()

    # By.TAG_NAME: 根据元素的标签名称查找  并点击
    def find_element_by_tag_name_click(self, element_id):
        return self.driver.find_element(by=By.TAG_NAME, value=element_id).click()

    # By.CLASS_NAME: 根据元素的类名查找  并点击
    def find_element_by_class_name_click(self, element_id):
        return self.driver.find_element(by=By.CLASS_NAME, value=element_id).click()

    # By.CSS_SELECTOR: 根据元素的 CSS 选择器查找  并点击
    def find_element_by_css_selector_click(self, element_id):
        return self.driver.find_element(by=By.CSS_SELECTOR, value=element_id).click()

    # 点击下拉列表并选定相应的列表元素:使用By.ID定位下拉列表
    def select_dropdown_list_by_id(self, element_id, element_str):
        dropdown_list = self.driver.find_element(by=By.ID, value=element_id)
        select = Select(dropdown_list)
        select.select_by_visible_text(element_str)

    # 点击下拉列表并选定相应的列表元素:使用By.XPATH定位下拉列表
    def select_dropdown_list_by_xpath(self, element_id, element_str):
        dropdown_list = self.driver.find_element(by=By.XPATH, value=element_id)
        select = Select(dropdown_list)
        select.select_by_visible_text(element_str)

    # 点击下拉列表并选定相应的列表元素:使用By.NAME定位下拉列表
    def select_dropdown_list_by_name(self, element_id, element_str):
        dropdown_list = self.driver.find_element(by=By.NAME, value=element_id)
        select = Select(dropdown_list)
        select.select_by_visible_text(element_str)

    # 点击下拉列表并选定相应的列表元素:使用By.CLASS_NAME定位下拉列表
    def select_dropdown_list_by_class_name(self, element_id, element_str):
        dropdown_list = self.driver.find_element(by=By.CLASS_NAME, value=element_id)
        select = Select(dropdown_list)
        select.select_by_visible_text(element_str)

    # 点击下拉列表并选定相应的列表元素:使用By.TAG_NAME定位下拉列表
    def select_dropdown_list_by_tag_name(self, element_id, element_str):
        dropdown_list = self.driver.find_element(by=By.TAG_NAME, value=element_id)
        select = Select(dropdown_list)
        select.select_by_visible_text(element_str)

    # 点击下拉列表并选定相应的列表元素:使用By.LINK_TEXT定位下拉列表
    def select_dropdown_list_by_link_text(self, element_id, element_str):
        dropdown_list = self.driver.find_element(by=By.LINK_TEXT, value=element_id)
        select = Select(dropdown_list)
        select.select_by_visible_text(element_str)

    # 点击下拉列表并选定相应的列表元素:使用By.CSS_SELECTOR定位下拉列表
    def select_dropdown_list_by_css_selector(self, element_id, element_str):
        dropdown_list = self.driver.find_element(by=By.CSS_SELECTOR, value=element_id)
        select = Select(dropdown_list)
        select.select_by_visible_text(element_str)

    # 点击下拉列表并选定相应的列表元素:使用By.PARTIAL_LINK_TEXT定位下拉列表
    def select_dropdown_list_by_partial_link_text(self, element_id, element_str):
        dropdown_list = self.driver.find_element(by=By.PARTIAL_LINK_TEXT, value=element_id)
        select = Select(dropdown_list)
        select.select_by_visible_text(element_str)

    # 使用By.ID定位查找元素并长按duration秒
    def find_element_long_press_by_id(self, element_id, duration):
        # 查找元素
        element = self.driver.find_element(By.ID, value=element_id)
        # 长按元素3秒
        action = TouchAction(self.driver)
        action.long_press(element).wait(duration).release().perform()

    # 使用By.XPATH定位查找元素并长按duration秒
    def find_element_long_press_by_xpath(self, element_id, duration):
        # 查找元素
        element = self.driver.find_element(By.XPATH, value=element_id)
        # 长按元素3秒
        action = TouchAction(self.driver)
        action.long_press(element).wait(duration).release().perform()

    # 使用By.NAME定位查找元素并长按duration秒
    def find_element_long_press_by_name(self, element_id, duration):
        # 查找元素
        element = self.driver.find_element(By.NAME, value=element_id)
        # 长按元素3秒
        action = TouchAction(self.driver)
        action.long_press(element).wait(duration).release().perform()

    # 使用By.CLASS_NAME定位查找元素并长按duration秒
    def find_element_long_press_by_class_name(self, element_id, duration):
        # 查找元素
        element = self.driver.find_element(By.CLASS_NAME, value=element_id)
        # 长按元素3秒
        action = TouchAction(self.driver)
        action.long_press(element).wait(duration).release().perform()

    # 使用By.TAG_NAME定位查找元素并长按duration秒
    def find_element_long_press_by_tag_name(self, element_id, duration):
        # 查找元素
        element = self.driver.find_element(By.TAG_NAME, value=element_id)
        # 长按元素3秒
        action = TouchAction(self.driver)
        action.long_press(element).wait(duration).release().perform()

    # 使用By.LINK_TEXT定位查找元素并长按duration秒
    def find_element_long_press_by_link_text(self, element_id, duration):
        # 查找元素
        element = self.driver.find_element(By.LINK_TEXT, value=element_id)
        # 长按元素3秒
        action = TouchAction(self.driver)
        action.long_press(element).wait(duration).release().perform()

    # 使用By.CSS_SELECTOR定位查找元素并长按duration秒
    def find_element_long_press_by_css_selector(self, element_id, duration):
        # 查找元素
        element = self.driver.find_element(By.CSS_SELECTOR, value=element_id)
        # 长按元素3秒
        action = TouchAction(self.driver)
        action.long_press(element).wait(duration).release().perform()

    # 使用By.PARTIAL_LINK_TEXT定位查找元素并长按duration秒
    def find_element_long_press_by_partial_link_text(self, element_id, duration):
        # 查找元素
        element = self.driver.find_element(By.PARTIAL_LINK_TEXT, value=element_id)
        # 长按元素3秒
        action = TouchAction(self.driver)
        action.long_press(element).wait(duration).release().perform()

    # 使用By.ID定位元素并拖拽到目标坐标(target_x,target_y）位置
    def find_element_drag_by_id(self, element_id, target_x, target_y):
        # 查找要拖拽(来源source)的元素
        source = self.driver.find_element(By.ID, value=element_id)
        # 创建TouchAction对象
        action = TouchAction(self.driver)
        # 拖拽元素到新目标(target_x,target_y）位置
        action.long_press(source).move_to(x=target_x, y=target_y).release().perform()

    # 使用by_xpath定位元素并拖拽到目标坐标(target_x,target_y）位置
    def find_element_drag_by_xpath(self, element_id, target_x, target_y):
        # 查找要拖拽(来源source)的元素
        source = self.driver.find_element(By.XPATH, value=element_id)
        # 创建TouchAction对象
        action = TouchAction(self.driver)
        # 拖拽元素到新目标(target_x,target_y）位置
        action.long_press(source).move_to(x=target_x, y=target_y).release().perform()

    # 使用by_name定位元素并拖拽到目标坐标(target_x,target_y）位置
    def find_element_drag_by_name(self, element_id, target_x, target_y):
        # 查找要拖拽(来源source)的元素
        source = self.driver.find_element(By.NAME, value=element_id)
        # 创建TouchAction对象
        action = TouchAction(self.driver)
        # 拖拽元素到新目标(target_x,target_y）位置
        action.long_press(source).move_to(x=target_x, y=target_y).release().perform()

    # 使用by_class_name定位元素并拖拽到目标坐标(target_x,target_y）位置
    def find_element_drag_by_class_name(self, element_id, target_x, target_y):
        # 查找要拖拽(来源source)的元素
        source = self.driver.find_element(By.CLASS_NAME, value=element_id)
        # 创建TouchAction对象
        action = TouchAction(self.driver)
        # 拖拽元素到新目标(target_x,target_y）位置
        action.long_press(source).move_to(x=target_x, y=target_y).release().perform()

    # 使用by_tag_name定位元素并拖拽到目标坐标(target_x,target_y）位置
    def find_element_drag_by_tag_name(self, element_id, target_x, target_y):
        # 查找要拖拽(来源source)的元素
        source = self.driver.find_element(By.TAG_NAME, value=element_id)
        # 创建TouchAction对象
        action = TouchAction(self.driver)
        # 拖拽元素到新目标(target_x,target_y）位置
        action.long_press(source).move_to(x=target_x, y=target_y).release().perform()

    # 使用by_link_text定位元素并拖拽到目标坐标(target_x,target_y）位置
    def find_element_drag_by_link_text(self, element_id, target_x, target_y):
        # 查找要拖拽(来源source)的元素
        source = self.driver.find_element(By.LINK_TEXT, value=element_id)
        # 创建TouchAction对象
        action = TouchAction(self.driver)
        # 拖拽元素到新目标(target_x,target_y）位置
        action.long_press(source).move_to(x=target_x, y=target_y).release().perform()

    # 使用by_css_selector定位元素并拖拽到目标坐标(target_x,target_y）位置
    def find_element_drag_by_css_selector(self, element_id, target_x, target_y):
        # 查找要拖拽(来源source)的元素
        source = self.driver.find_element(By.CSS_SELECTOR, value=element_id)
        # 创建TouchAction对象
        action = TouchAction(self.driver)
        # 拖拽元素到新目标(target_x,target_y）位置
        action.long_press(source).move_to(x=target_x, y=target_y).release().perform()

    # 使用by_partial_link_text定位元素并拖拽到目标坐标(target_x,target_y）位置
    def find_element_drag_by_partial_link_text(self, element_id, target_x, target_y):
        # 查找要拖拽(来源source)的元素
        source = self.driver.find_element(By.PARTIAL_LINK_TEXT, value=element_id)
        # 创建TouchAction对象
        action = TouchAction(self.driver)
        # 拖拽元素到新目标(target_x,target_y）位置
        action.long_press(source).move_to(x=target_x, y=target_y).release().perform()

    # 把一个元素拖到另一个元素上面
    def drag_element_onto_another_element(self, start_usage_mode, start_element_str, end_usage_mode, end_element_str):
        """
        # start_usage_mode/end_usage_mode参数为（在查找元素APP上面标准的）：
        # By.PARTIAL_LINK_TEXT
        # By.CSS_SELECTOR
        # By.LINK_TEXT
        # By.TAG_NAME
        # By.CLASS_NAME
        # By.NAME
        # By.XPATH
        # By.ID
        """
        # 查找起始元素
        start_element = self.driver.find_element(start_usage_mode, value=start_element_str)
        # 查找目标元素
        end_element = self.driver.find_element(end_usage_mode, value=end_element_str)
        # 创建TouchAction对象
        touch_action = TouchAction(self.driver)
        # 执行拖拽操作
        touch_action.long_press(start_element).move_to(end_element).release().perform()


