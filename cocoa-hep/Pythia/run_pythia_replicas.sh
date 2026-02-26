pythiadir="/storage/agrp/nilotpal/COCOA_for_HEPCLIP/cocoa-hep/Pythia"
cocoadir="/storage/agrp/nilotpal/COCOA_for_HEPCLIP/cocoa-hep/COCOA"
outdir="/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/14Aug_2025"


mkdir -p ${outdir}
cd ${pythiadir}

pythiaout=${outdir}/pythia_Pseed_100_events.hepmc

cmd="./pythia_dijet -n ${Nevents} -s ${jobID} -o ${pythiaout}"
echo ${cmd}
${cmd}

echo "Job ${jobID} finished!"
touch ${outdir}/finish_pythia_job${jobID}