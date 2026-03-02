#!/bin/bash
# HTCondor worker node script for COCOA jobs on lxplus
# Arguments passed via condor: Nevents, jobID, outdir

Nevents=$1
jobID=$2
outdir=$3

cocoadir="COCOA_DIR_PLACEHOLDER"

echo "Starting COCOA job ${jobID}..."
echo "Setting up start time: $(date -Iseconds)"
echo "Running on host: $(hostname)"
echo "Working directory: $(pwd)"

mkdir -p ${outdir}

outname=cocoa_job${jobID}_Cseed${jobID}_${Nevents}events.root
finalout=${outdir}/${outname}
donefile=${outdir}/finish_cocoa_job${jobID}_Cseed${jobID}

# Skip if output file AND done-marker both exist already
if [[ -f "${finalout}" && -f "${donefile}" ]]; then
    echo "Output ${finalout} already exists and job was marked done. Skipping."
    exit 0
fi

# Use local scratch on the worker node, then copy to /eos at the end
workdir=${_CONDOR_SCRATCH_DIR:-${TMPDIR:-/tmp}}/cocoa_job${jobID}
mkdir -p ${workdir}
localout=${workdir}/${outname}

# Source the CVMFS-based environment
source ${cocoadir}/../setup_cvmfs.sh
cd ${cocoadir}

macro=${cocoadir}/macro/Pythia8/QuarkMacro.in
config=${cocoadir}/config/config_pflow_singleJet.json

echo "Start time: $(date -Iseconds)"
cmd="${cocoadir}/build/COCOA --config ${config} --macro ${macro} --output ${localout} --seed ${jobID} --nevents ${Nevents}"
echo ${cmd}
${cmd}

echo "Job ${jobID} finished!"
echo "End time: $(date -Iseconds)"

# Copy output from local scratch to /eos
echo "Copying ${localout} -> ${finalout}"
cp ${localout} ${finalout}

if [[ $? -eq 0 ]]; then
    echo "Copy successful."
    touch ${donefile}
    rm -rf ${workdir}
else
    echo "ERROR: Copy to ${finalout} failed!"
    exit 1
fi
