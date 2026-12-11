# epyc13 NVMe write-stall: commands that need root (FLEET 12-10, for the owner), run ON epyc13 (ssh epyc13)
Symptoms: 153 processes in D state, Dirty ~52 GB, IO pressure full ~80 %, disk sustains ~180 MB/s of writes, container start takes >80 s. 12-08 fault (3 MB/s reads) may be the same drive.

    sudo smartctl -a /dev/nvme0
    sudo nvme smart-log /dev/nvme0
    sudo nvme error-log /dev/nvme0 | head -40
    sudo dmesg -T | grep -i -E 'nvme|I/O error|blk_update|reset|timeout|EXT4-fs' | tail -60
    sudo journalctl -k --since '2026-12-08' | grep -i -E 'nvme|I/O error' | tail -60
    cat /sys/block/nvme0n1/queue/scheduler /sys/block/nvme0n1/queue/nr_requests
    sudo nvme id-ctrl /dev/nvme0 | grep -i -E 'mn|fr|sn' ; sudo nvme get-feature /dev/nvme0 -f 4 -H   # temperature thresholds
    # direct-IO write speed, then delete the test file (pause nothing; ~20 s):
    sudo fio --name=w --filename=/srv/opentallas-scratch2/.fio_test --rw=write --bs=1M --size=4G --direct=1 --numjobs=1 --runtime=20 --time_based=0 ; sudo rm -f /srv/opentallas-scratch2/.fio_test

Read: media errors / critical warning / percentage used / available spare in smart-log; thermal throttling = temperature near the composite warning threshold (70 C seen); write_cache and 'Data Units Written' vs the endurance rating. Do NOT reboot while 26 containers run (QC route workers, chainSb, p1/p6): ask FLEET first.
