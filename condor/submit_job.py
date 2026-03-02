#!/usr/bin/env python3
"""
Generate a Condor job list and (optionally) submit to HTCondor on lxplus.

Usage examples
--------------
# Just generate the job list (dry run):
  python submit_job.py --dry-run

# Generate + submit:
  python submit_job.py
"""

import argparse
import os
from pathlib import Path

# ============================================================================
# Job parameters — edit these for each campaign
# ============================================================================
COCOA_DIR = '/eos/user/j/jekrupa/COCOA/COCOA_4m/cocoa-hep/COCOA'
RUN_DIR   = '/eos/user/j/jeffkrup/COCOA/run/Mar02_2026'
NEVENTS   = 25_000
NJOBS     = 1_000
JOB_ID_OFFSET = 5_000_000          # first jobID
# ============================================================================


def main():
    parser = argparse.ArgumentParser(description='Submit COCOA jobs via HTCondor')
    parser.add_argument('--dry-run', action='store_true',
                        help='Write job_list.txt but do not call condor_submit')
    parser.add_argument('--njobs', type=int, default=NJOBS,
                        help='Number of jobs to submit (default: %(default)s)')
    parser.add_argument('--nevents', type=int, default=NEVENTS,
                        help='Events per job (default: %(default)s)')
    parser.add_argument('--run-dir', type=str, default=RUN_DIR,
                        help='Output run directory (default: %(default)s)')
    parser.add_argument('--cocoa-dir', type=str, default=COCOA_DIR,
                        help='COCOA install directory (default: %(default)s)')
    parser.add_argument('--job-id-offset', type=int, default=JOB_ID_OFFSET,
                        help='Starting jobID (default: %(default)s)')
    args = parser.parse_args()

    cwd = os.path.dirname(os.path.realpath(__file__))
    condor_out = os.path.join(args.run_dir, 'condor_out')
    Path(condor_out).mkdir(parents=True, exist_ok=True)
    Path(args.run_dir).mkdir(parents=True, exist_ok=True)

    # --- Patch the placeholder in run_on_node.sh ---
    wrapper = os.path.join(cwd, 'run_on_node.sh')
    with open(wrapper) as f:
        txt = f.read()
    txt = txt.replace('COCOA_DIR_PLACEHOLDER', args.cocoa_dir)
    patched_wrapper = os.path.join(cwd, 'run_on_node_patched.sh')
    with open(patched_wrapper, 'w') as f:
        f.write(txt)
    os.chmod(patched_wrapper, 0o755)

    # --- Write job_list.txt (one line per job: Nevents, jobID, outdir) ---
    job_list = os.path.join(cwd, 'job_list.txt')
    with open(job_list, 'w') as f:
        for i in range(args.njobs):
            job_id = args.job_id_offset + i
            f.write(f'{args.nevents}, {job_id}, {args.run_dir}\n')

    # --- Also write a submit file that points to the patched wrapper ---
    submit_file = os.path.join(cwd, 'submit.sub')
    with open(submit_file) as f:
        sub_txt = f.read()
    sub_txt = sub_txt.replace('executable = run_on_node.sh',
                              f'executable = {patched_wrapper}')
    patched_sub = os.path.join(cwd, 'submit_patched.sub')
    with open(patched_sub, 'w') as f:
        f.write(sub_txt)

    print(f'Job list written to {job_list}  ({args.njobs} jobs)')
    print(f'Submit file: {patched_sub}')

    if args.dry_run:
        print('[DRY RUN] — skipping condor_submit. To submit, run:')
        print(f'  condor_submit {patched_sub}')
    else:
        cmd = f'condor_submit {patched_sub} -spool'
        print(f'Running: {cmd}')
        os.system(cmd)


if __name__ == '__main__':
    main()
