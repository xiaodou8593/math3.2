#math:damp/_iter_f_max
# 弹簧模型阻尼迭代
# 输入<damp_f_max,int>

scoreboard players operation damp_x int += damp_v int

scoreboard players operation damp_v int *= damp_k int
scoreboard players operation damp_v int /= damp_b int

scoreboard players operation sstemp_min int = damp_f_max int
scoreboard players operation sstemp_min int *= -1 int

scoreboard players operation sstemp_sign int = damp_x int
scoreboard players operation sstemp_sign int *= damp_f int
scoreboard players operation sstemp_sign int /= 1000 int
scoreboard players operation sstemp_sign int > sstemp_min int
scoreboard players operation sstemp_sign int < damp_f_max int

scoreboard players operation damp_v int -= sstemp_sign int