#math:damp/_iter_sat
# 饱和阻尼迭代
# 输入<damp_eps,int>

scoreboard players operation damp_x int += damp_v int

scoreboard players operation damp_v int *= damp_k int
scoreboard players operation damp_v int /= damp_b int

scoreboard players operation sstemp_min int = damp_eps int
scoreboard players operation sstemp_min int *= -1 int

scoreboard players operation sstemp_sign int = damp_f int
execute if score damp_x int <= sstemp_min int run scoreboard players operation sstemp_sign int *= -1 int
execute if score damp_x int > sstemp_min int if score damp_x int < damp_eps int \
	store result score sstemp_sign int \
	run compute default float math:damp/_iter_sat

scoreboard players operation damp_v int -= sstemp_sign int