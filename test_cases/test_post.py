import openpyxl
import requests
import json


def read_test_cases(file_path, sheet_name):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]

    test_cases = []
    for row in sheet.iter_rows(min_row=2, values_only=True):  # Skip header row
        test_case = {
            'id': row[0],
            'url': row[1],
            'method': row[2],
            'headers': json.loads(row[3]) if row[3] else {},
            'body': json.loads(row[4]) if row[4] else {},
            'expected_status_code': row[5],
            'expected_response': json.loads(row[6]) if row[6] else {}
        }
        test_cases.append(test_case)

    return test_cases


def run_test_cases(test_cases):
    for case in test_cases:
        try:
            response = requests.request(
                method=case['method'],
                url=case['url'],
                headers=case['headers'],
                json=case['body']
            )

            assert response.status_code == case[
                'expected_status_code'], f"Test case {case['id']} failed: status code mismatch"
            assert response.json() == case['expected_response'], f"Test case {case['id']} failed: response mismatch"

            print(f"Test case {case['id']} passed.")

        except AssertionError as e:
            print(e)
        except Exception as e:
            print(f"Test case {case['id']} encountered an error: {e}")


if __name__ == "__main__":
    file_path = 'test_POST.xlsx'
    sheet_name = 'Sheet1'
    test_cases = read_test_cases(file_path, sheet_name)
    run_test_cases(test_cases)