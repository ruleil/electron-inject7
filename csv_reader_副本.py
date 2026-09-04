import csv
import codecs
import os

# 指定CSV文件的名称（路径）
csv_filename = 'D:\\dump\\my_client\\my_client_utf8.csv'

# 打开CSV文件
with open(csv_filename, 'rt') as csvfile:  # 注意在Python 2.7中以二进制模式打开文件
    # 创建csv读取器对象
    csv_reader = csv.reader(csvfile)
    kSourceDir = "e:\\gitcode\\datasecurity"
    kTargetDir = "D:\\dump\my_client\\my_security"
    # 逐行读取CSV文件
    count = 0
    for row in csv_reader:
        if len(row) >= 2:
            path = row[0]
            data = ""
            for index, value in enumerate(row):
                if index > 0:
                    data = data + value
            try:
                #data = codecs.decode(data, 'unicode_escape')
                path = codecs.decode(path, 'unicode_escape')
                path = path.replace(kSourceDir, kTargetDir)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, 'w') as file:
                    file.write(data)
            except:
                count = count + 1
                print("Saving file failed for:" + path)





