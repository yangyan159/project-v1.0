class AssertUtils:
    @staticmethod
    def assert_status_code(response, expected_code):
        assert response.status_code == expected_code, f"Expected status code {expected_code}, but got {response.status_code}"

    @staticmethod
    def assert_json_key(response, key):
        json_data = response.json()
        assert key in json_data, f"Key '{key}' not found in response JSON"

    @staticmethod
    def assert_json_value(response, key, expected_value):
        json_data = response.json()
        assert json_data[key] == expected_value, f"Expected value '{expected_value}' for key '{key}', but got '{json_data[key]}'"

        class AssertUtils:
            @staticmethod
            def assert_response_status(response, expected_code, message=None):
                """验证HTTP状态码"""
                assert response.status_code == expected_code, (
                    f"状态码不符，期望：{expected_code}，实际：{response.status_code}"
                    f"{f'，信息：{message}' if message else ''}"
                )

            @staticmethod
            def assert_response_data(response, key, expected_value, message=None):
                """验证响应数据中的特定字段"""
                actual_value = response.json().get(key)
                assert actual_value == expected_value, (
                    f"字段验证失败，字段：{key}，期望：{expected_value}，实际：{actual_value}"
                    f"{f'，信息：{message}' if message else ''}"
                )