import configparser
config = configparser.ConfigParser()
config.read('../config/service.ini', encoding='utf-8')

# 服务器配置文件，读取ini文件
# [desired_caps]
# deviceName = 127.0.0.1:5555
# platformName = Android
# platformVersion = *
# appPackage = com.midea.wms_rf.debug
# appActivity = com.midea.rf.activity.GwmsRfActivity
# [server_config]
# serverIp = http://127.0.0.1:4723/wd/hub

# 配置
deviceName = config.get('desired_caps', 'deviceName')
platformName = config.get('desired_caps', 'platformName')
platformVersion = config.get('desired_caps', 'platformVersion')
appPackage = config.get('desired_caps', 'appPackage')
appActivity = config.get('desired_caps', 'appActivity')
serverIp = config.get('server_config', 'serverIp')

# 用户信息
user = config.get('user_information', 'user')
organization = config.get('user_information', 'organization')
if __name__ == '__main__':
    print(serverIp)