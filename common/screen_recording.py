
class ScreenRecording:
    """屏幕录制"""

    def __init__(self, driver):
        self.driver = driver

    def start_recording(self, file_path, video_size, time_limit):
        """开始录制屏幕
        file_path='/AppDemo/reports/test.mp4',
        video_size='1280x720',
        time_limit=60"""
        return self.driver.start_recording_screen(file_path=file_path, video_size=video_size,
                                                  time_limit=time_limit)

    def end_recording(self):
        """停止录制屏幕并将视频保存到本地"""
        video_path = self.driver.stop_recording_screen()
        with open('test.mp4', 'wb') as f:
            f.write(video_path)
