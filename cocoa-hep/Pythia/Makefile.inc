# PYTHIA configuration file.
# Generated on Fri Nov 1 11:01:07 CET 2019 with the user supplied options:
# --prefix=/cvmfs/sft.cern.ch/lcg/releases/LCG_104/MCGenerators/pythia8/309/x86_64-el9-gcc11-opt
# --with-hepmc2=/cvmfs/sft.cern.ch/lcg/releases/HepMC/2.06.10-1a364/x86_64-centos7-gcc8-opt
# --with-lhapdf6=/cvmfs/sft.cern.ch/lcg/releases/MCGenerators/lhapdf/6.2.3-752bc/x86_64-centos7-gcc8-opt
# --cxx-common=-std=c++17 -fPIC

# Install directory prefixes.
PREFIX_BIN=/cvmfs/sft.cern.ch/lcg/releases/LCG_104/MCGenerators/pythia8/309/x86_64-el9-gcc11-opt/bin
PREFIX_INCLUDE=/cvmfs/sft.cern.ch/lcg/releases/LCG_104/MCGenerators/pythia8/309/x86_64-el9-gcc11-opt/include
PREFIX_LIB=/cvmfs/sft.cern.ch/lcg/releases/LCG_104/MCGenerators/pythia8/309/x86_64-el9-gcc11-opt/lib
PREFIX_SHARE=/cvmfs/sft.cern.ch/lcg/releases/LCG_104/MCGenerators/pythia8/309/x86_64-el9-gcc11-opt/share/Pythia8

# Compilation flags (see ./configure --help for further documentation).
CXX=/cvmfs/sft.cern.ch/lcg/releases/LCG_104/gcc/13.1.0/x86_64-el9/bin/g++
CXX_COMMON=-std=c++17 -fPIC
CXX_SHARED=-shared
CXX_SONAME=-Wl,-soname,
LIB_SUFFIX=.so

EVTGEN_USE=false
EVTGEN_CONFIG=
EVTGEN_BIN=
EVTGEN_INCLUDE=
EVTGEN_LIB=

FASTJET3_USE=false
FASTJET3_CONFIG=
FASTJET3_BIN=
FASTJET3_INCLUDE=
FASTJET3_LIB=

HEPMC2_USE=true
HEPMC2_CONFIG=
HEPMC2_BIN=/cvmfs/sft.cern.ch/lcg/releases/LCG_104/HepMC/2.06.11/x86_64-el9-gcc13-opt/
HEPMC2_INCLUDE=-I/cvmfs/sft.cern.ch/lcg/releases/LCG_104/HepMC/2.06.11/x86_64-el9-gcc13-opt/include
HEPMC2_LIB=-L/cvmfs/sft.cern.ch/lcg/releases/LCG_104/HepMC/2.06.11/x86_64-el9-gcc13-opt/lib -Wl,-rpath,/cvmfs/sft.cern.ch/lcg/releases/LCG_104/HepMC/2.06.11/x86_64-el9-gcc13-opt/lib -lHepMC

HEPMC3_USE=false
HEPMC3_CONFIG=
HEPMC3_BIN=
HEPMC3_INCLUDE=
HEPMC3_LIB=

LHAPDF5_USE=false
LHAPDF5_CONFIG=
LHAPDF5_BIN=
LHAPDF5_INCLUDE=
LHAPDF5_LIB=

LHAPDF6_USE=true
LHAPDF6_CONFIG=lhapdf-config
LHAPDF6_BIN=/cvmfs/sft.cern.ch/lcg/releases/LCG_104/MCGenerators/lhapdf/6.5.3/x86_64-el9-gcc13-opt/bin
LHAPDF6_INCLUDE=-I/cvmfs/sft.cern.ch/lcg/releases/LCG_104/MCGenerators/lhapdf/6.5.3/x86_64-el9-gcc13-opt/include
LHAPDF6_LIB=-L/cvmfs/sft.cern.ch/lcg/releases/LCG_104/MCGenerators/lhapdf/6.5.3/x86_64-el9-gcc13-opt/lib -Wl,-rpath,/cvmfs/sft.cern.ch/lcg/releases/LCG_104/MCGenerators/lhapdf/6.5.3/x86_64-el9-gcc13-opt/lib -lLHAPDF

POWHEG_USE=false
POWHEG_CONFIG=lhapdf-config
POWHEG_BIN=
POWHEG_INCLUDE=
POWHEG_LIB=

RIVET_USE=false
RIVET_CONFIG=lhapdf-config
RIVET_BIN=
RIVET_INCLUDE=
RIVET_LIB=

ROOT_USE=false
ROOT_CONFIG=lhapdf-config
ROOT_BIN=
ROOT_INCLUDE=
ROOT_LIB=

YODA_USE=false
YODA_CONFIG=lhapdf-config
YODA_BIN=
YODA_INCLUDE=
YODA_LIB=

GZIP_USE=false
GZIP_CONFIG=lhapdf-config
GZIP_BIN=
GZIP_INCLUDE=
GZIP_LIB=

PYTHON_USE=false
PYTHON_CONFIG=lhapdf-config
PYTHON_BIN=
PYTHON_INCLUDE=
PYTHON_LIB=

MG5MES_USE=false
MG5MES_CONFIG=lhapdf-config
MG5MES_BIN=
MG5MES_INCLUDE=
MG5MES_LIB=

OPENMP_USE=false
OPENMP_CONFIG=lhapdf-config
OPENMP_BIN=
OPENMP_INCLUDE=
OPENMP_LIB=
