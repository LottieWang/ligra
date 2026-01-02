import os
import subprocess

GRAPH_DIR = f"/data/graphs/bin"

graphs = [
# "Epinions1_sym",
# "Slashdot_sym",
# "DBLP_sym",
# "com-youtube_sym",
# "skitter_sym",
# "in_2004_sym",
# "soc-LiveJournal1_sym",
# "hollywood_2009_sym",
# "socfb-uci-uni_sym",
# "socfb-konect_sym",
# "com-orkut_sym",
# "indochina_sym",
"eu-2015-host_sym",
"uk-2002_sym",
"arabic_sym",
"twitter_sym",
"friendster_sym",
"sd_arc_sym"
]

def test_Ecc(test, k, g, CURRENT_DIR, LOG_DIR, ECC_DIR):
	print(f"test on {g}")
	test_file = f"{CURRENT_DIR}/{test}"
	tag = test if test == "RV" or test == "RV_modify" else f"kBFS_{test}"
	OUT_DIR = f"{LOG_DIR}/{tag}"
	ANS_DIR = f"/home/pjan002/ligra/apps/eccentricity/Result/{tag}"
	os.makedirs(OUT_DIR, exist_ok=True)
	os.makedirs(ANS_DIR, exist_ok=True)
	if tag =="RV" or tag == "RV_modify":
		cmd = f"numactl -i all {test_file} {GRAPH_DIR}/{g}.bin -s -b -out {ANS_DIR}/{g}.txt >> {OUT_DIR}/{g}.txt"
	else:
		cmd = f"numactl -i all {test_file} {GRAPH_DIR}/{g}.bin -s -b -r {int(k/64)} -out {ANS_DIR}/{g}_{k}.txt >> {OUT_DIR}/{g}_{k}.txt"
	subprocess.call(cmd, shell=True)

def experiment():
	CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
	LOG_DIR= f"{CURRENT_DIR}/log"
	ECC_DIR = "/data/pjan002/MS_BFS/Ecc/Ligra"
	# ECC_DIR = "/ssd0/lwang323/MS_BFS/Ecc/Ligra"
	# LOG_DIR=f"/data/lwang323/MS_BFS/Ecc"
	os.makedirs(LOG_DIR, exist_ok=True)
	os.makedirs(ECC_DIR, exist_ok=True)
	# type_names = ["kBFS-1Phase-Ecc","kBFS-Ecc","kBFS-Exact", "RV","TK","LogLog-Ecc", "FM-Ecc", "CLRSTV"]
	type_names = ["kBFS-1Phase-Ecc","kBFS-Ecc"]
	batch_sizes = [64,128,256,512,1024]
	# batch_sizes = [64, ]
	for k in batch_sizes:
		print(f"--------test on batch_size {k}---------")
		for test in type_names:
			print(f"----test on {test}----")	
			for g in graphs:
				test_Ecc(test, k, g, CURRENT_DIR, LOG_DIR, ECC_DIR)
	print(f"-------test on Exact-------")
	for g in graphs:
		test_Ecc("kBFS-Exact", 64, g, CURRENT_DIR, LOG_DIR, ECC_DIR)
	'''
	print(f"-------test on RV-------")
	for g in graphs:
		test_Ecc("RV", 64, g, CURRENT_DIR, LOG_DIR, ECC_DIR)
	'''

def RV_experiment():
	CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
	LOG_DIR= f"{CURRENT_DIR}/log"
	ECC_DIR = "/data/pjan002/MS_BFS/Ecc/Ligra"
	os.makedirs(LOG_DIR, exist_ok=True)
	os.makedirs(ECC_DIR, exist_ok=True)
	type_names = ["RV"] # ,"RV_modify
	for test in type_names:
			print(f"----test on {test}----")	
			for g in graphs:
				test_Ecc(test, 64, g, CURRENT_DIR, LOG_DIR, ECC_DIR)

if __name__ == '__main__':
	# subprocess.call("export LD_LIBRARY_PATH=/opt/opencilk-3/lib/clang/19/lib/x86_64-unknown-linux-gnu", shell=True)
	# experiment()
	RV_experiment()
	CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
	#   OUT_DIR=f"{CURRENT_DIR}/../result"
	#   os.makedirs(OUT_DIR, exist_ok=True)