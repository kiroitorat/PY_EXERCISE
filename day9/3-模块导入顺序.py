# 作者: 王道 龙哥
# 2025年01月03日10时50分15秒
# xxx@qq.com

import sys  # sts.path会自动添加当前目录
sys.path.insert(0,'module')
print(sys.path)
print('-'*50)
import my_module  # 如果直接import my_module而不是from module import my_module, 会报错

my_module.test1()