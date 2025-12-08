import configparser
config = configparser.ConfigParser()
config.read('../config/service.ini', encoding='utf-8')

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