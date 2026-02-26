import os
import glob


# Original sample
# ----------------------------

# # merge pbs jobs
# for i in range(70):
#     idxs = [i*10+j for j in range(10)]
#     command = f'hadd -f /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan06_2025/singlejet_{i}_100k.root'
#     for idx in idxs:
#         command += f' /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan06_2025/cocoa_job{idx}_Cseed{idx}_10000events.root'
#     os.system(command)


# # moving the merged files to a new directory
# # first 10 files (1M) to test_1M
# # next 10 files (1M) to val_1M
# # next 50 files (5M) to train_5M

# for i in range(10):
#     fp = f'/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan06_2025/singlejet_{i}_100k.root'
#     command = f'mv {fp} /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan06_2025/test_1M/'
#     os.system(command)

# for i in range(10, 20):
#     fp = f'/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan06_2025/singlejet_{i}_100k.root'
#     command = f'mv {fp} /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan06_2025/val_1M/'
#     os.system(command)

# for i in range(20, 70):
#     fp = f'/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan06_2025/singlejet_{i}_100k.root'
#     command = f'mv {fp} /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan06_2025/train_5M/'
#     os.system(command)


# # delete the original (HAVEN'T RUN THIS YET)
# glob_arg = '/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan06_2025/cocoa_job*_Cseed*_10000events.root'
# files = glob.glob(glob_arg)
# for f in files:
#     os.remove(f)

# # merge the test files (it's comfortable if we only have one file)
# command = f'hadd -f /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan06_2025/test_1M/singlejet_test_1M.root'


# # Top-up
# # ----------------------------

# # merge pbs jobs
# # for i in range(200):
# #     idxs = [i*4+j for j in range(4)]
# #     command = f'hadd -f /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Sep17_2025/train_topoup_20M_merged/singlejet_{i+70}_100k.root'
# #     for idx in idxs:
# #         command += f' /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Sep17_2025/cocoa_job{idx}_Cseed{idx}_25000events.root'
# #     os.system(command)

# # delete the original (HAVEN'T RUN THIS YET)
# glob_arg = '/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Sep17_2025/cocoa_job*_Cseed*_2500events.root'
# files = glob.glob(glob_arg)
# for f in files:
#     os.remove(f)









#--------------------------------------------------
# Correct from here
#--------------------------------------------------


# 1.0 Top-up 2
# ----------------------------

# merge pbs jobs
# for i in range(200):
#     idxs = [i*4+j for j in range(4)]
#     command = f'hadd -f /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan28_2026/train_topup2_20M_merged/singlejet_{i+270}_100k.root'
#     for idx in idxs:
#         command += f' /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan28_2026/cocoa_job{idx}_Cseed{idx}_25000events.root'
#     os.system(command)

#     # if successfully merged, then delete the original files
#     if os.path.exists(f'/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan28_2026/train_topup2_20M_merged/singlejet_{i+270}_100k.root'):
#         for idx in idxs:
#             fp = f'/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Jan28_2026/cocoa_job{idx}_Cseed{idx}_25000events.root'
#             os.remove(fp)



# 2.0 Feb10 Generation (1M + 100k) test + val
# ----------------------------

# # merge pbs jobs (test)
# for i in range(10):
#     idxs = [i*80+j+800 for j in range(80)]
#     command = f'hadd -f /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026_testval/test_1M_merged/singlejet_{i}_100k.root'
#     for idx in idxs:
#         command += f' /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026_testval/cocoa_job{idx}_Cseed{idx}_1250events.root'
#     os.system(command)

#     # if successfully merged, then delete the original files
#     if os.path.exists(f'/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026_testval/test_1M_merged/singlejet_{i}_100k.root'):
#         for idx in idxs:
#             fp = f'/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026_testval/cocoa_job{idx}_Cseed{idx}_1250events.root'
#             os.remove(fp)

# # merge pbs jobs (val)
# idxs = [800+j+800 for j in range(80)]
# command = f'hadd -f /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026_testval/val_100K_merged/singlejet_10_100k.root'
# for idx in idxs:
#     command += f' /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026_testval/cocoa_job{idx}_Cseed{idx}_1250events.root'
# os.system(command)

# # if successfully merged, then delete the original files
# if os.path.exists(f'/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026_testval/val_100K_merged/singlejet_10_100k.root'):
#     for idx in idxs:
#         fp = f'/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026_testval/cocoa_job{idx}_Cseed{idx}_1250events.root'
#         os.remove(fp)




# 1.0 Top-up 3
# ----------------------------

# merge pbs jobs
for i in range(200):
    idxs = [i*4+j+800+880 for j in range(4)]
    command = f'hadd -f /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026/train_topup3_20M_merged/singlejet_{i+470}_100k.root'
    for idx in idxs:
        command += f' /storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026/cocoa_job{idx}_Cseed{idx}_25000events.root'
    os.system(command)

    # if successfully merged, then delete the original files
    if os.path.exists(f'/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026/train_topup3_20M_merged/singlejet_{i+470}_100k.root'):
        for idx in idxs:
            fp = f'/storage/agrp/nilotpal/COCOA_for_HEPCLIP/run/Feb10_2026/cocoa_job{idx}_Cseed{idx}_25000events.root'
            os.remove(fp)

