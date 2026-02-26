// main01.cc is a part of the PYTHIA event generator.
// Copyright (C) 2021 Torbjorn Sjostrand.
// PYTHIA is licenced under the GNU GPL v2 or later, see COPYING for details.
// Please respect the MCnet Guidelines, see GUIDELINES for details.

// Keywords: basic usage; charged multiplicity;

// This is a simple test program. It fits on one slide in a talk.
// It studies the charged multiplicity distribution at the LHC.

#include "Pythia8/Pythia.h"
#include "Pythia8Plugins/HepMC2.h"
#include <unistd.h>
#include <iostream>

using namespace Pythia8;
using namespace std;

Pythia pythia;
HepMC::Pythia8ToHepMC ToHepMC;


HepMC::GenEvent* GenerateHepMCEvent(int id=2, bool verbose=false){

    HepMC::GenEvent* hepmcevt = new HepMC::GenEvent(HepMC::Units::MEV, HepMC::Units::MM);
    Pythia8::Event &event = pythia.event;
    int count = 0;
    do {

        double min_eta = -2.5;
        double max_eta = 2.5;
        double min_phi = 0.;
        double max_phi = 2. * M_PI;
        double min_e   = 20.;
        double max_e   = 200.;

        double eta = min_eta + (max_eta - min_eta) * pythia.rndm.flat();
        double phi = min_phi + (max_phi - min_phi) * pythia.rndm.flat();
        double ee  = min_e   + (max_e   - min_e)   * pythia.rndm.flat();

        Pythia8::ParticleData &pdt = pythia.particleData;

        event.reset();

        if (id == 21) { //* Gluon
            double pt = ee / cosh(eta);
            double pz = pt * sinh(eta);
            double px = pt * cos(phi);
            double py = pt * sin(phi);
            event.append(id, 23, 101, 102, px, py, pz, ee);
            event.append(id, 23, 102, 101, -px, -py, -pz, ee);
        
        } else if (id == 1 || id == 2 || id == 5 || id == 6) { //*  Quarks        
            double mass_0 = pdt.m0(id);
            double pp = Pythia8::sqrtpos(ee * ee - mass_0 * mass_0);
            double pt = pp / cosh(eta);
            double pz = pt * sinh(eta);
            double px = pt * cos(phi);
            double py = pt * sin(phi);
            event.append(id, 23, 101, 0, px, py, pz, ee, mass_0);
            event.append(-id, 23, 0, 101, -px, -py, -pz, ee, mass_0);

        } else { //* Photon, Electron, K0long, Muon, Charged Pion, etc
            cout << "Particle ID " << id << " not supported yet!" << endl;
        }

        count += 1;

    } while (!(pythia.next() || count == 5));

    if (count == 5){
        cout << "Event generation aborted prematurely, owing to error!\n";
    } else {
        ToHepMC.fill_next_event(pythia, hepmcevt, -1, false);
        if (verbose) {
            hepmcevt->print();
        }
    }
    return hepmcevt;

}


int main( int argc, char* argv[] ){
    // Generator. Process selection. LHC initialization. Histogram.

    unsigned int n_events     = 100;
    char*        outfile_name = "pythia8_dijet_b2b_100events.hmc";
    int seed = -1;

    for ( int i = 1; i < argc; ++i ) {
        if ( std::string(argv[i]) == "-n" ) {
            n_events = std::stoi(argv[i+1]);
            ++i;
        } else if ( std::string(argv[i]) == "-o" ) {
            outfile_name = argv[i+1];
            ++i;
        } else if ( std::string(argv[i]) == "-s" ) {
            seed = std::stoi(argv[i+1]);
            ++i;
        } else {
            std::cout << "Unknown option " << argv[i] << std::endl;
            return 1;
        }
    }

    pythia.readString("ProcessLevel:all = off");
    pythia.readString("HardQCD:all = on");
    // pythia.readString("Next:numberShowInfo = 0");
    // pythia.readString("Next:numberShowProcess = 0");
    // pythia.readString("Next:numberShowEvent = 0");
    pythia.readString("PartonVertex:setVertex = on");
    pythia.init();
  
    pythia.rndm.init(seed);

    HepMC::IO_GenEvent ascii_io(outfile_name, std::ios::out);
  
    for ( unsigned int i_event = 0; i_event < n_events; ++i_event ) {
        HepMC::GenEvent* hepmcevt = GenerateHepMCEvent(2, false);    
        ascii_io << hepmcevt;
        delete hepmcevt;

    }
  
    std::cout << "Stored events in " << outfile_name << std::endl;
    return 0;
}

