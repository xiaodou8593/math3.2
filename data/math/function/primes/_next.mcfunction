#math:primes/_next
# 获取质数列表第一个质数并转动质数列表
# 输出命令返回值

data modify storage math:io primes append from storage math:io primes[0]
data remove storage math:io primes[0]
return run data get storage math:io primes[-1]