import random
import string
import datetime
import os
import cv2
from PIL import Image


class ImageProcessing:
    """
    1、获取屏幕截图并保存为文件
    2、在屏幕截图中查找并点击一个图像
    3、在屏幕截图中查找一个图像并返回其位置
    """
    # 全局变量, 当前路径
    screenshot_path = ''
    # 图像对比阀值
    threshold = 0.8

    def __init__(self, driver):
        self.driver = driver

    @staticmethod
    def generate_random_name(length):
        """生成图片随机名字：时间+随机字符"""
        # 随机生产length字符串
        letters = string.ascii_lowercase
        random_str = ''.join(random.choice(letters) for i in range(length))
        # 年月日时分秒
        now = datetime.datetime.now()
        formatted_date = now.strftime("%Y%m%d%H%M%S")
        # 随机名字
        random_name = formatted_date + random_str + '.png'

        return random_name

    def screenshot(self, screenshot_path):
        """图像截取  screenshot_path：图像保存位置+名称，例如get_screenshot_as_file("/AppDemo/pic/")"""
        ImageProcessing.screenshot_path = screenshot_path + self.generate_random_name(2)
        return self.driver.get_screenshot_as_file(ImageProcessing.screenshot_path)

    def image_contrast(self, source_pic_path_name, pic_name, *args):
        """图像对比"""
        show_screenshots = False
        for arg in args:
            if arg == 'test':
                show_screenshots = True
        if show_screenshots:
            # 目标图片名字
            #target_pic_path_name = "/AppDemo/target_pic/" + pic_name
            target_pic_path_name = "../main/target_pic/" + pic_name
            print('查找的目标图片资源：' + target_pic_path_name)
            # 打开目标图片
            image = Image.open(target_pic_path_name)
            # 获取目标图片大小
            width, height = image.size
            # 读取目标图像和屏幕截图
            target_image = cv2.imread(target_pic_path_name, cv2.IMREAD_UNCHANGED)
            screenshot_image = cv2.imread(source_pic_path_name)
            # 进行模板匹配
            result = cv2.matchTemplate(screenshot_image, target_image, cv2.TM_CCOEFF_NORMED)
            # 获取匹配结果的位置
            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
            ImageProcessing.threshold = round(max_val, 3)
            print('图像对比法说明：匹配程度越高，数值越接近 1，当前匹配度为：', round(max_val, 3), '，如匹配度低于0.8，建议调整目标图片大小')
            # 目标图片左上角坐标
            top_left = max_loc
            # 目标图片右下角坐标（x,y）
            bottom_right = (top_left[0] + target_image.shape[1], top_left[1] + target_image.shape[0])
            top_left_x = top_left[0] + width / 2
            top_left_y = top_left[1] + height / 2

            # 调试使用
            # 在屏幕截图中标记目标图像的位置
            cv2.rectangle(screenshot_image, top_left, bottom_right, (0, 0, 255), 2)
            # 指定窗口大小
            win_width = 800
            win_height = 600
            # 缩小图像
            if screenshot_image.shape[0] > win_height or screenshot_image.shape[1] > win_width:
                scale = min(win_width / screenshot_image.shape[1], win_height / screenshot_image.shape[0])
                screenshot_image = cv2.resize(screenshot_image, (int(screenshot_image.shape[1] * scale),
                                                                 int(screenshot_image.shape[0] * scale)))
            # 显示标记后的屏幕截图
            cv2.imshow("Screenshot", screenshot_image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            # 获取屏幕大小
            size = self.driver.get_window_size()
            start_x = size['width']
            start_y = size['height']
            # 获取截图大小
            image = Image.open(source_pic_path_name)
            # 获取图片大小
            width, height = image.size
            # 计算分辨率比例
            ratio_x = start_x / width
            ratio_y = start_y / height

        else:
            # 目标图片名字
            #target_pic_path_name = "/AppDemo/target_pic/" + pic_name
            target_pic_path_name = "../main/target_pic/" + pic_name
            print('查找的目标图片资源：' + target_pic_path_name)
            # 打开目标图片
            image = Image.open(target_pic_path_name)
            # 获取目标图片大小
            width, height = image.size
            # 读取目标图像和屏幕截图
            target_image = cv2.imread(target_pic_path_name, cv2.IMREAD_UNCHANGED)
            screenshot_image = cv2.imread(source_pic_path_name)
            # # 将图像转换为灰度图像
            # target_image = cv2.cvtColor(target_image, cv2.COLOR_RGB2HLS)
            # screenshot_image = cv2.cvtColor(screenshot_image, cv2.COLOR_RGB2HLS)
            # 调整模板图像的大小
            # target_image = cv2.resize(target_image, (0, 0), fx=0.5, fy=0.5)

            # 进行模板匹配
            result = cv2.matchTemplate(screenshot_image, target_image, cv2.TM_CCOEFF_NORMED)

            # 获取匹配结果的位置
            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
            ImageProcessing.threshold = round(max_val, 3)
            print('图像对比法说明：匹配程度越高，数值越接近 1，当前匹配度为：', round(max_val, 3), '，如匹配度低于0.8，建议调整目标图片大小')
            # 目标图片左上角坐标
            top_left = max_loc
            # 目标图片右下角坐标
            bottom_right = (top_left[0] + target_image.shape[1], top_left[1] + target_image.shape[0])
            top_left_x = top_left[0] + width / 2
            top_left_y = top_left[1] + height / 2

            # # 调试使用
            # # 在屏幕截图中标记目标图像的位置
            # cv2.rectangle(screenshot_image, top_left, bottom_right, (0, 0, 255), 2)
            # # 显示标记后的屏幕截图
            # cv2.imshow("Screenshot", screenshot_image)
            # cv2.waitKey(0)
            # cv2.destroyAllWindows()

            # 获取屏幕大小
            size = self.driver.get_window_size()
            start_x = size['width']
            start_y = size['height']
            # 获取截图大小
            image = Image.open(source_pic_path_name)
            width, height = image.size
            # 计算分辨率比例
            ratio_x = start_x / width
            ratio_y = start_y / height

        return int(ratio_x * top_left_x), int(ratio_y * top_left_y)

    @staticmethod
    def del_pic(folder_path):
        """删除文件夹下面的全部图片，包含jpg、jpeg、png、gif格式的图片，folder_path 为路径参数，入/AppDemo/pic/"""
        # 指定文件夹路径
        # folder_path = "/path/to/folder"
        # 遍历文件夹中的所有文件和子文件夹dirs
        for root, dirs, files in os.walk(folder_path):
            # 遍历当前文件夹中的所有文件
            for file in files:
                # 判断文件是否为图片文件（这里只删除jpg、jpeg、png、gif格式的图片）
                if file.endswith(".jpg") or file.endswith(".jpeg") or file.endswith(".png") or file.endswith(".gif"):
                    # 构造文件路径
                    file_path = os.path.join(root, file)
                    # 删除文件
                    os.remove(file_path)

# if __name__ == '__main__':
#     app_test = ImageProcessing(driver=1)
#     app_test.del_pic('/AppDemo/pic/')
#     app_test.image_contrast()
#     print('111111111111')
