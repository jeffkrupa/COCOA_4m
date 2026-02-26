import os
from pathlib import Path


ncpus = '1'
mem   = '3gb'
walltime = '72:00:00'
io = '0.1'


# # Jan06 Generation (5M train + 1M val + 1M test)
# run_dir = '/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan06_2025'
# cwd = os.path.dirname(os.path.realpath(__file__))
# Path(run_dir + '/pbs_out').mkdir(parents=True, exist_ok=True)

# Nevents = 10000

# for jobID in range(700):
#     command  = f'qsub -o {run_dir}/pbs_out/output_{jobID}.log -e {run_dir}/pbs_out/error_{jobID}.log'
#     command += f' -q N -N cocoa_{jobID} -l walltime={walltime},mem={mem},ncpus={ncpus},io={io}'
#     command += f' -v Nevents="{Nevents}",jobID="{jobID}"'
#     command += f' {cwd}/run_on_node.sh'

#     print(command)
#     os.system(command)




# # Sep17 Generation (20M)
# # 20_000_000 / 25_000 = 800 jobs
# run_dir = '/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Sep17_2025'
# cwd = os.path.dirname(os.path.realpath(__file__))
# Path(run_dir + '/pbs_out').mkdir(parents=True, exist_ok=True)

# Nevents = 25000

# for jobID in range(800):
#     command  = f'qsub -o {run_dir}/pbs_out/output_{jobID}.log -e {run_dir}/pbs_out/error_{jobID}.log'
#     command += f' -q N -N cocoa_{jobID} -l walltime={walltime},mem={mem},ncpus={ncpus},io={io}'
#     command += f' -v Nevents="{Nevents}",jobID="{jobID}",outdir="{run_dir}"'
#     command += f' {cwd}/run_on_node.sh'

#     print(command)
#     os.system(command)




# # Sep17 Generation (20M)
# # 20_000_000 / 25_000 = 800 jobs
# run_dir = '/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Sep17_2025'
# cwd = os.path.dirname(os.path.realpath(__file__))
# Path(run_dir + '/pbs_out').mkdir(parents=True, exist_ok=True)

# Nevents = 2500

# for jobID in range(40):
#     command  = f'qsub -o {run_dir}/pbs_out/output_{jobID}.log -e {run_dir}/pbs_out/error_{jobID}.log'
#     command += f' -q N -N cocoa_{jobID} -l walltime={walltime},mem={mem},ncpus={ncpus},io={io}'
#     command += f' -v Nevents="{Nevents}",jobID="{jobID}",outdir="{run_dir}"'
#     command += f' {cwd}/run_on_node.sh'

#     print(command)
#     os.system(command)













# ----------------------------------------
# Correct from here 
# ----------------------------------------

# # 1.0 Jan28 Generation (20M) topoup2
# # 20_000_000 / 25_000 = 800 jobs
# run_dir = '/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan28_2026'
# cwd = os.path.dirname(os.path.realpath(__file__))
# Path(run_dir + '/pbs_out').mkdir(parents=True, exist_ok=True)

# Nevents = 25000

# for jobID in range(800):
#     command  = f'qsub -o {run_dir}/pbs_out/output_{jobID}.log -e {run_dir}/pbs_out/error_{jobID}.log'
#     command += f' -q N -N cocoa_{jobID} -l walltime={walltime},mem={mem},ncpus={ncpus},io={io}'
#     command += f' -v Nevents="{Nevents}",jobID="{jobID}",outdir="{run_dir}"'
#     command += f' {cwd}/run_on_node.sh'

#     print(command)
#     os.system(command)



# # 2.0 Feb10 Generation (1M + 100k) test + val
# # 1_100_000 / 1_250 = 880 jobs
# run_dir = '/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026_testval'
# cwd = os.path.dirname(os.path.realpath(__file__))
# Path(run_dir + '/pbs_out').mkdir(parents=True, exist_ok=True)

# Nevents = 1250

# for jobID in range(880):
#     jobID += 800  # offset for the next set of jobs

#     command  = f'qsub -o {run_dir}/pbs_out/output_{jobID}.log -e {run_dir}/pbs_out/error_{jobID}.log'
#     command += f' -q N -N cocoa_{jobID} -l walltime={walltime},mem={mem},ncpus={ncpus},io={io}'
#     command += f' -v Nevents="{Nevents}",jobID="{jobID}",outdir="{run_dir}"'
#     command += f' {cwd}/run_on_node.sh'

#     print(command)
#     os.system(command)



# 3.0 Feb10 Generation (20M) topup3
# 20_000_000 / 25_000 = 800 jobs
run_dir = '/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026'
cwd = os.path.dirname(os.path.realpath(__file__))
Path(run_dir + '/pbs_out').mkdir(parents=True, exist_ok=True)

Nevents = 25000

for jobID in range(800):
    jobID += 800 + 880  # offset for the next set of jobs

    command  = f'qsub -o {run_dir}/pbs_out/output_{jobID}.log -e {run_dir}/pbs_out/error_{jobID}.log'
    command += f' -q N -N cocoa_{jobID} -l walltime={walltime},mem={mem},ncpus={ncpus},io={io}'
    command += f' -v Nevents="{Nevents}",jobID="{jobID}",outdir="{run_dir}"'
    command += f' {cwd}/run_on_node.sh'

    print(command)
    os.system(command)