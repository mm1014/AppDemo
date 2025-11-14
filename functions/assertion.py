from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By


class Assert:
    """断言类"""

    def __init__(self, driver):
        self.driver = driver
        self.fail_num = 0

    def assert_find_element_by_id(self, element_id):
        """断言：根据ID查找相应的元素是否存在"""
        try:
            element = self.driver.find_element(by=By.ID, value=element_id)
            print('断言结果：找到元素ID为', str(element), '的元素，断言成功')
            self.fail_num = 0
        except NoSuchElementException:
            self.fail_num = 1
            print("断言结果：未找到相应ID的元素，断言失败'")

    def assert_find_element_by_name(self, element_name):
        """断言：根据元素的名称查找元素"""
        try:
            element = self.driver.find_element(by=By.NAME, value=element_name)
            print('断言结果：找到元素name为', str(element), '的元素，断言成功')
            self.fail_num = 0
        except NoSuchElementException:
            self.fail_num = 1
            print("断言结果：未找到相应name的元素，断言失败'")

    def assert_find_element_by_xpath(self, element_xpath):
        """断言：根据元素的 XPath 查找元素"""
        try:
            element = self.driver.find_element(by=By.XPATH, value=element_xpath)
            print('断言结果：找到元素XPath为', str(element), '的元素，断言成功')
            self.fail_num = 0
        except NoSuchElementException:
            self.fail_num = 1
            print("断言结果：未找到相应XPath的元素，断言失败'")

    def assert_find_element_by_link_text(self, element_link_text):
        """断言：根据元素的 LINK_TEXT 查找元素"""
        try:
            element = self.driver.find_element(by=By.LINK_TEXT, value=element_link_text)
            print('断言结果：找到元素LINK_TEXT为', str(element), '的元素，断言成功')
            self.fail_num = 0
        except NoSuchElementException:
            self.fail_num = 1
            print("断言结果：未找到相应LINK_TEXT的元素，断言失败'")

    def assert_find_element_by_partial_link_text(self, element_partial_link_text):
        """断言：根据元素的 PARTIAL_LINK_TEXT 查找元素"""
        try:
            element = self.driver.find_element(by=By.PARTIAL_LINK_TEXT, value=element_partial_link_text)
            print('断言结果：找到元素PARTIAL_LINK_TEXT为', str(element), '的元素，断言成功')
            self.fail_num = 0
        except NoSuchElementException:
            self.fail_num = 1
            print("断言结果：未找到相应PARTIAL_LINK_TEXT的元素，断言失败'")

    def assert_find_element_by_tag_name(self, element_tag_name):
        """断言：根据元素的 TAG_NAME 查找元素"""
        try:
            element = self.driver.find_element(by=By.TAG_NAME, value=element_tag_name)
            print('断言结果：找到元素TAG_NAME为', str(element), '的元素，断言成功')
            self.fail_num = 0
        except NoSuchElementException:
            self.fail_num = 1
            print("断言结果：未找到相应TAG_NAME的元素，断言失败'")

    def assert_find_element_by_class_name(self, element_class_name):
        """断言：根据元素的 CLASS_NAME 查找元素"""
        try:
            element = self.driver.find_element(by=By.CLASS_NAME, value=element_class_name)
            print('断言结果：找到元素CLASS_NAME为', str(element), '的元素，断言成功')
            self.fail_num = 0
        except NoSuchElementException:
            self.fail_num = 1
            print("断言结果：未找到相应CLASS_NAME的元素，断言失败'")

    def assert_find_element_by_css_selector(self, element_css_selector):
        """断言：根据元素的 CSS_SELECTOR 查找元素"""
        try:
            element = self.driver.find_element(by=By.CSS_SELECTOR, value=element_css_selector)
            print('断言结果：找到元素CSS_SELECTOR为', str(element), '的元素，断言成功')
            self.fail_num = 0
        except NoSuchElementException:
            self.fail_num = 1
            print("断言结果：未找到相应CSS_SELECTOR的元素，断言失败'")

    def assert_by_pic(self, value_1, value_2):
        """根据图像对比阀值判断是否找到目标图"""
        if value_1 >= float(value_2):
            print('断言结果：阀值', value_1, '>=输入的判断值', float(value_2), '，断言成功')
            self.fail_num = 0
        else:
            print('断言结果：阀值', value_1, '<输入的判断值', float(value_2), '，断言失败')
            self.fail_num = 1
