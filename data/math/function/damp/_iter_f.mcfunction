#math:damp/_iter_f
# 弹簧模型阻尼迭代

scoreboard players operation damp_x int += damp_v int

scoreboard players operation damp_v int *= damp_k int
scoreboard players operation damp_v int /= damp_b int

scoreboard players operation sstemp_sign int = damp_x int
scoreboard players operation sstemp_sign int *= damp_f int
scoreboard players operation sstemp_sign int /= 1000 int

scoreboard players operation damp_v int -= sstemp_sign int