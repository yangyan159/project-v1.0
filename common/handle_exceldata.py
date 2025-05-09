# from multiprocessing.pool import worker
# from operator import indexOf

import openpyxl
from pandas.io.sas.sas_constants import column_type_offset


class OperationExcel:
      def __init__(self, file_name=None, sheet_id=0):
          """
                  初始化类，设置文件名和sheet索引。
                  :param file_name: Excel文件路径
                  :param sheet_id: 需要操作的sheet索引（默认第一个sheet）
                  """
          # if file_name:
          #     self.file_name = file_name
          #     self.sheet_id = sheet_id
          # else:
          #     self.file_name = ''
          #     self.sheet_id = 0
          # self.data = self.get_data()
          self.file_name = file_name
          self.sheet_id = sheet_id
          self.sheet = None  # 用于存储sheet对象
          if file_name:
              self.load_data()
              def load_data(self):
                  """加载Excel文件并选择指定的sheet"""
                  try:
                      workbook = openpyxl.load_workbook(self.file_name)
                      sheet_names = workbook.sheetnames
                      if 0  <= self.sheet_id < len(sheet_names):
                          self.sheet = workbook[sheet_names[self.sheet_id]]
                      else:
                          raise IndexError(f"Sheet索引{self.sheet_id}超出范围，可用sheet: {sheet_names}")
                  except FileNotFoundError:
                      raise FileNotFoundError(f"文件 {self.file_name}未找到")
                  except Exception as e:
                      raise Exception(f"加载Excel文件时出错: {e}")

                      def get_lines(self):
                          """获取sheet的行数"""
                          if not self.sheet:
                              raise ValueError("尚未加载Excel数据")
                          return self.sheet.max_row
                      def get_cell_valle(self,row,col):
                          """
                          获取指定单元格式的值
                          :param row: 行号 (从1开始)
                          :param col: 列号 (从1开始)
                          :return: 单元格的值
                          """
                          if not self.sheet:
                              raise ValueError("尚未加载的Excel数据")
                          return self.sheet.cell(row=row,column=col).value
