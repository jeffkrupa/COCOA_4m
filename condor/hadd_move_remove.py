#!/usr/bin/env python3
"""
Merge (hadd), move, and clean up COCOA output ROOT files produced by
HTCondor jobs.  Edit the parameters in the active block below and run.
"""

import os
import glob


# ============================================================================
# Example: merge 800 jobs (25k events each → 100k batches of 4)
# ============================================================================

# run_dir = '/eos/user/j/jekrupa/COCOA/COCOA_4m/run/Mar02_2026'
# merged_dir = f'{run_dir}/merged'
# os.makedirs(merged_dir, exist_ok=True)

# for i in range(200):
#     idxs = [i*4 + j for j in range(4)]
#     outfile = f'{merged_dir}/singlejet_{i}_100k.root'
#     command = f'hadd -f {outfile}'
#     for idx in idxs:
#         command += f' {run_dir}/cocoa_job{idx}_Cseed{idx}_25000events.root'
#     print(command)
#     os.system(command)
#
#     # if merge succeeded, delete originals
#     if os.path.exists(outfile):
#         for idx in idxs:
#             fp = f'{run_dir}/cocoa_job{idx}_Cseed{idx}_25000events.root'
#             if os.path.exists(fp):
#                 os.remove(fp)
