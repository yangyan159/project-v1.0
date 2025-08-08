import requests
import _json

url = "https://api-uat.mos.csvw.com/mos/api/v1/user/sign/info?activityId=MOS_SX_Sign_1001&brand=vw&idpId=46837784-56ac-4e5a-a890-9653612b548f&type=center&userId=1927291925427142656"

headers = {
  # 'method': "GET",
  'path': "/mos/api/v1/user/sign/info?activityId=MOS_SX_Sign_1001&brand=vw&idpId=46837784-56ac-4e5a-a890-9653612b548f&type=center&userId=1927291925427142656",
  'scheme': "https",
  'content-type': "application/json; charset=utf-8",
  'authorization': "Bearer eyJraWQiOiI2NzI5NTU5OTk5MDIzNDk5NDYyIiwidHlwIjoiSldUIiwiYWxnIjoiRVMyNTYifQ.eyJzc29pZCI6IjQ2ODM3Nzg0LTU2YWMtNGU1YS1hODkwLTk2NTM2MTJiNTQ4ZiIsInNjcCI6WyJ1c2VyIl0sInN1YiI6IjE5MjcyOTE5MjU0MjcxNDI2NTYiLCJ2ZXIiOiIxLjAiLCJpc3MiOiJtb3MuY3N2dy5jb20iLCJjY2giOiJhcHAiLCJ0eXAiOiJBVCIsImlkdC1pZCI6IjdkMmVmNzY2LTY1OGMtNDRjYy04YzI3LWY4ODQ0ZTNjMjExOSIsImhvcyI6IlZXIiwicm9sIjoiU0VDT05EQVJZX1VTRVIiLCJzdHlwIjoiVDMiLCJhdWQiOiJ3d3cuc3Z3LmNvbS5jbiIsInZpbiI6IkJWV1RETVRSTTIwMDIyMDA3IiwidG50IjoidnciLCJleHAiOjE3NDkyMjA0MTcsImlhdCI6MTc0OTE3NzIxNywicnQtaWQiOiI3ZTk4NjYyYi1kYmFjLTQ5NWQtODc3NS0yZDVjZTgwY2I3ZDMiLCJsY3MiOltdLCJqdGkiOiIxYmU4YWRmNi00ZGFkLTQyMjYtYTFjNi0wMmU5NjBkNmY1ZGIifQ.gXL23NmsINaGm_kcRuTBWs2UI7lid2S4RF-si-j5jjS-bS31OArLczYDCyzg5o25wJMRiOK2zG5_jQI_OdmBKA",
  'nonce': "1AF6BB885091434E872AAADA0BDC40AA",
  'timestamp': "1749526173368",
  'x-tingyun': "c=A|qML6HB1SfvI;u=NDY4Mzc3ODQtNTZhYy00ZTVhLWE4OTAtOTY1MzYxMmI1NDhm",
  'x-cop-accesstoken': "Yez3uqZeSJoAF9iHR8sgTaR7zpBQ920I",
  'os': "iOS",
  'accept-language': "zh",
  'deviceid': "5D2D16C3F5CC433C8B00250EC897F771",
  'did': "VW_APP_iPhone_3bb4c75bb78f44de8cbf294b0036fb75_16.4.1_4.1.9",
  'traceid': "5D2D16C3F5CC433C8B00250EC897F771_1927291925427142656_VW_APP_iPhone_3bb4c75bb78f44de8cbf294b0036fb75_16.4.1_4.1.9_1749526173368",
  'Cookie': "acw_tc=ac11000117491792056578812eea56ebada1e28535a13fa65d993ffb220f8b; tfstk=g4KIcNgVNYMUMMI8FwDafkXAVMjHAAo4J86JnLEUeMIpV7d2awUE-_86VCplyH5FU7L6wCbF9pSFwhOwneklv2vJe1R6Lklhv1O6sBte8L5UVJx6GurEt2v8VaS-gjoq0pXhqgh4x1wMV6XkB_HNJxtfdlS-gjoZ0pvhqgdytrax5dCGdJBJwTntCT652kQ8vPFOs1IReuCLB1BPFWBR2QptCTfOwgIJwGH1ECxnVO0GipMEo_fOFoCpp1Z82hIfRt9LzuEJf9_Q-pC68e-1dw1fyB8UaHYJAhQDqjMAXHOBvNOEyos9ABtd5IhafQjP8S5fadz7CZqRCyDsCz4lbr3HeE2V8u_dIORECAayOwBGCsksCz4lJOXwTAM_zB1..; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%2219753bee90526c9-017657ca9f6dea4-5c410021-329160-19753bee906bd0%22%2C%22first_id%22%3A%22%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E7%9B%B4%E6%8E%A5%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC_%E7%9B%B4%E6%8E%A5%E6%89%93%E5%BC%80%22%2C%22%24latest_referrer%22%3A%22%22%7D%2C%22identities%22%3A%22eyIkaWRlbnRpdHlfY29va2llX2lkIjoiMTk3NTNiZWU5MDUyNmM5LTAxNzY1N2NhOWY2ZGVhNC01YzQxMDAyMS0zMjkxNjAtMTk3NTNiZWU5MDZiZDAifQ%3D%3D%22%2C%22history_login_id%22%3A%7B%22name%22%3A%22%22%2C%22value%22%3A%22%22%7D%7D; aliyungf_tc=96aa28502acceb9a375886782cc2e6c04465d9e3ac0f3ea353594aabc6b81c8f; 04e4fd140d3a228cfa4332821cc06206=4d0bea85f28429a46955ef2af2740d36"
}

response = requests.get(url, headers=headers)


print(response.text)