pythiadir="/srv01/agrp/dreyet/cocoa-hep/Pythia"
cocoadir="/srv01/agrp/dreyet/cocoa-hep/COCOA"
# outdir="/storage/agrp/dreyet/PFlow/samples/singleJet/Ntuples_singleJet_noID_replicas_10012024"
outdir="/storage/agrp/dreyet/PFlow/samples/singleJet/Ntuples_singleJet_noID_nonreplicas_12022024"

echo "Starting pythia job ${jobID}..."

mkdir -p ${outdir}
source ${cocoadir}/../setup_cvmfs.sh
cd ${pythiadir}

for ((i=0; i<10; i++))
do
    seed=$((jobID + i))
    pythiaout="${outdir}/pythia_Pseed${seed}_${Nevents}events.hepmc"

    cmd="./pythia_dijet -n ${Nevents} -s ${seed} -o ${pythiaout}"
    echo ${cmd}
    ${cmd}

    echo "Subjob ${jobID} seed ${seed} finished!"
done

echo "Job ${jobID} completed!"
touch ${outdir}/finish_pythia_job${jobID}