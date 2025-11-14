import requests


class Network:
    """类中定义了四个方法：get、post、put和delete，它们分别对应HTTP的GET、POST、PUT和DELETE方法。每个方法都接收一个endpoint参数，
    它是相对于base_url的URL路径。另外，get方法还可以接收一个params参数，它是一个字典，包含GET请求的查询参数；post和put方法还可以接收
    一个data参数，它是一个字典，包含POST或PUT请求的请求体；所有方法都可以接收一个headers参数，它是一个字典，包含请求头。"""

    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, endpoint, params=None, headers=None):
        url = self.base_url + endpoint
        response = requests.get(url, params=params, headers=headers)
        if response.status_code != 200:
            raise Exception('Error: {}'.format(response.status_code))
        return response.json()

    def post(self, endpoint, data=None, headers=None):
        url = self.base_url + endpoint
        response = requests.post(url, json=data, headers=headers)
        if response.status_code != 200:
            raise Exception('Error: {}'.format(response.status_code))
        return response.json()

    def put(self, endpoint, data=None, headers=None):
        url = self.base_url + endpoint
        response = requests.put(url, json=data, headers=headers)
        if response.status_code != 200:
            raise Exception('Error: {}'.format(response.status_code))
        return response.json()

    def delete(self, endpoint, headers=None):
        url = self.base_url + endpoint
        response = requests.delete(url, headers=headers)
        if response.status_code != 200:
            raise Exception('Error: {}'.format(response.status_code))
        return response.json()


# if __name__ == '__main__':
#     # UAT环境登录/请求测试
#     client = Network("https://luatapi.midea.com")
#     # 发送POST请求，获取登录taken
#     data = {"account": "oujb7", "secrectKey": "ou-43882@@"}
#     response = client.post("/api-auth/ssoLogin", data=data)
#     accessToken = response['data']['accessToken']
#     headers = {
#         'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
#                       'Chrome/58.0.3029.110 Safari/537.36',
#         'Accept-Language': 'en-US,en;q=0.5',
#         'Accept-Encoding': 'gzip, deflate, br',
#         'Connection': 'keep-alive',
#         'Content-Type': 'application/json',
#         'accessToken': accessToken
#     }
#     # 发送GET请求
#     response = client.get("/api-wms/basic/whCustomConfigs/list?customerName=&whName=&customerCode=E0100906&whCode"
#                           "=L0009&pageNo=1&pageSize=10&orderBy=createTime&orderByType=DESC", headers=headers)
#     print(response)

    # # UAT环境推鹊桥测试地址：https://luatapi.midea.com/bop/T201904230000000014/gwmsApi/ittempResult
    # client = Network("https://luatapi.midea.com")
    # # 发送POST请求
    # data = {"account": "oujb7", "secrectKey": "ou-43882@@", 'AAA': 'BBB', 'ccc': 'DDD'}
    # response = client.post("/bop/T201904230000000014/gwmsApi/ittempResult", data=data)
