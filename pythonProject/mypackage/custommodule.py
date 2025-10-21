import requests
res = requests.get("https://www.google.com")
print(res)
print(res.cookies)
print(res.url)
print(res.status_code)
#     print("hello")
#
# def cal_emi():
#     print("emi cal for 20k")
#
# def cal_emi2():
#     print("emi cal for 200k")