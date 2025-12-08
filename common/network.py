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

