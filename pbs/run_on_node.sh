cocoadir="/storage/agrp/nilotpal/COCOA_for_HEPCLIP/cocoa-hep/COCOA"
# outdir="/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan06_2025"

echo "Starting cocoa job ${jobID}..."
echo "Setting up start time: $(date -Iseconds)"

mkdir -p ${outdir}
source ${cocoadir}/../setup_cvmfs.sh
cd ${cocoadir}

cocoaout=${outdir}/cocoa_job${jobID}_Cseed${jobID}_${Nevents}events.root
macro=${cocoadir}/macro/Pythia8/QuarkMacro.in
config=${cocoadir}/config/config_pflow_singleJet.json

echo "Start time: $(date -Iseconds)"
cmd="${cocoadir}/build/COCOA --config ${config} --macro ${macro} --output ${cocoaout} --seed ${jobID} --nevents ${Nevents}"
echo ${cmd}
${cmd}

echo "Job ${jobID} finished!"
echo "End time: $(date -Iseconds)"

touch ${outdir}/finish_cocoa_job${jobID}_Cseed${jobID}