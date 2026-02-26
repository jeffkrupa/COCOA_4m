### Set up the environment

- setup cvmfs
```
cd cocoa-hep
source setup_cvmfs.sh
```


### cmake and make
```
cd COCOA
mkdir build
cd build
cmake ../
make -j<# cpu cores>
cd ..
```

### Run the jobs
```
cd ../../pbs
python submit_job.py
```
- it's written for `PBS`, and not for `Slurm`
- `submit_job.py` submits the jobs, and when the jobs are in their respective nodes, they will run `run_on_node.sh` which is the script that runs the actual job. 
- `run_dir`, defined in `submit_job.py`, is the directory where the output files will be stored.
- I ran them in smaller chunks of 25k events, cause I can submit ~1k jobs at one go
- Once the jobs are generated, I usually run `pbs/hadd_move_remove.py` to merge them into files with 100k events.
- Then before using them for training, we need to process them again with different set of code
    - It was developed for HGPflow, so it's in a different place
    - I will probably add them here later.

_cheers!_

