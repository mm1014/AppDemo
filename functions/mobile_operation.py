import time
import keyboard
from pynput.keyboard import Key, Controller
import ctypes


def is_chinese_input_method():
    """盘点当前PC系统是否为中文输入法"""
    user32 = ctypes.windll.LoadLibrary("user32.dll")
    hwnd = user32.GetForegroundWindow()
    thread_id = user32.GetWindowThreadProcessId(hwnd, None)
    klid = user32.GetKeyboardLayout(thread_id)
    lang_id = klid & 0xFFFF
    return lang_id == 0x0804


class MobileOperation:
    """
    封装手机操作方法
    1、手机滑动屏幕操作
    """

    def __init__(self, driver):
        self.driver = driver

    def wipe_up(self):
        """向上滑动屏幕"""
        # 获取屏幕大小
        size = self.driver.get_window_size()
        # 计算起始点和终点的坐标
        start_x = size['width'] * 0.5
        start_y = size['height'] * 0.8
        end_x = size['width'] * 0.5
        end_y = size['height'] * 0.2
        # 设置等待1秒
        time.sleep(1)
        # 执行滑动操作
        self.driver.swipe(start_x, start_y, end_x, end_y)

    def wipe_down(self):
        """向下滑动屏幕"""
        # 获取屏幕大小
        size = self.driver.get_window_size()
        # 计算起始点和终点的坐标
        start_x = size['width'] * 0.5
        start_y = size['height'] * 0.2
        end_x = size['width'] * 0.5
        end_y = size['height'] * 0.8
        # 设置等待1秒
        time.sleep(1)
        # 执行滑动操作
        self.driver.swipe(start_x, start_y, end_x, end_y)

    def wipe_left(self):
        """向左滑动屏幕"""
        # 获取屏幕大小
        size = self.driver.get_window_size()
        # 计算起始点和终点的坐标
        start_x = size['width'] * 0.8
        start_y = size['height'] * 0.5
        end_x = size['width'] * 0.2
        end_y = size['height'] * 0.5
        # 设置等待1秒
        time.sleep(1)
        # 执行滑动操作
        self.driver.swipe(start_x, start_y, end_x, end_y)

    def wipe_right(self):
        """向右滑动屏幕"""
        # 获取屏幕大小
        size = self.driver.get_window_size()
        # 计算起始点和终点的坐标
        start_x = size['width'] * 0.2
        start_y = size['height'] * 0.5
        end_x = size['width'] * 0.8
        end_y = size['height'] * 0.5
        # 设置等待1秒
        time.sleep(1)
        # 执行滑动操作
        self.driver.swipe(start_x, start_y, end_x, end_y)

    def wipe_custom(self, start_x, start_y, end_x, end_y, wipe_time):
        """自定义滑动屏幕"""
        # 设置等待1秒
        time.sleep(1)
        # 在wipe_time(毫秒)秒钟内从A(start_x, start_y)点滑动到B(end_x, end_y)点
        return self.driver.swipe(start_x, start_y, end_x, end_y, wipe_time)

    @staticmethod
    def run_wait(duration):
        """等待一段时间在运行  duration：时长/秒"""
        return time.sleep(duration)

    @staticmethod
    def keyboard_entry(text, delay=0.1):
        """支持英文字符，发送给APP，备注输入焦点比较指定的APP上"""

        text_num = len(text)
        # 定义键盘特殊字符对应的键盘操作表值映射
        keyboard_mapping = {
            "~": "shift+`", "!": "shift+1", "@": "shift+2", "#": "shift+3", "$": "shift+4", "%": "shift+5",
            "^": "shift+6", "&": "shift+7", "*": "shift+8", "(": "shift+9", ")": "shift+0", "_": "shift+-",
            "+": "shift+=", "{": "shift+[", "}": "shift+]", "|": "shift+\\", ":": "shift+;", "\"": "shift+'",
            "<": "shift+,", ">": "shift+.", "?": "shift+/",
        }
        for char in text:
            if char in keyboard_mapping:
                text_num = text_num - 1
                keyboard.press_and_release(keyboard_mapping[char])
                time.sleep(delay)
                if is_chinese_input_method() and text_num == 0:
                    keyboard.press_and_release('enter')
                    print('提醒：当前电脑环境为中文输入法，输入英文字符最后有可能会被换行，注意检查')
            else:
                text_num = text_num - 1
                keyboard.press_and_release(char)
                # keyboard.press(char)
                # keyboard.release(char)
                time.sleep(delay)
                if is_chinese_input_method() and text_num == 0:
                    keyboard.press_and_release('enter')
                    print('提醒：当前电脑环境为中文输入法，输入英文字符最后有可能会被换行，注意检查')

    @staticmethod
    def keyboard_entry_chinese(text, delay=0.3):
        """支持中文，发送给APP，备注输入焦点比较指定的APP上"""
        text_num = len(text)
        key_board = Controller()
        for char in text:
            time.sleep(delay)
            print(char)
            text_num = text_num - 1
            # if char in ['，', '。', '？', '！', '：', '；', '、']:
            #     # 如果是中文标点，则需要先输入一个空格再输入标点
            #     key_board.press(Key.space)
            #     key_board.release(Key.space)
            #     time.sleep(delay)
            #     if is_chinese_input_method() and text_num == 0:
            #         keyboard.press_and_release('enter')
            #         print('提醒：当前电脑环境为中文输入法，输入英文字符最后有可能会被换行，注意检查')
            key_board.press(char)
            key_board.release(char)
            time.sleep(delay)
            if is_chinese_input_method() and text_num == 0:
                keyboard.press_and_release('enter')
                print('提醒：当前电脑环境为中文输入法，输入英文字符最后有可能会被换行，注意检查')

    # # 将字符串转换为键盘值并发送给设备（仅适用于英文或者数字字符串）
    # def keyboard_entry(self, element_str):
    #     """将字符串转换为键盘值并发送给设备（仅适用于英文字符串）"""
    #     for char in element_str:
    #         if char.isalpha():
    #             keycode = ord(char.upper()) - 36
    #         elif char.isdigit():
    #             keycode = ord(char) - 41
    #         elif char == ' ':
    #             keycode = 62
    #         elif char == '\n':
    #             keycode = 66
    #         elif char == '\b':
    #             keycode = 67
    #         else:
    #             keycode = -1  # 未知键盘值
    #         if keycode != -1:
    #             self.driver.press_keycode(keycode)
    #             print(keycode)
if __name__ == '__main__':
    MobileOperation.keyboard_entry('erewrwefc', 0.4)
