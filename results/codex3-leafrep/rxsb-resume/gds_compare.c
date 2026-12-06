#include <fcntl.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>

struct layout {
    size_t size;
    const uint8_t *bytes;
};

static bool map_file(const char *path, struct layout *layout) {
    int fd = open(path, O_RDONLY);
    if (fd < 0) {
        perror(path);
        return false;
    }
    struct stat metadata;
    if (fstat(fd, &metadata) != 0 || metadata.st_size <= 0) {
        fprintf(stderr, "Cannot read a nonempty GDS: %s\n", path);
        close(fd);
        return false;
    }
    layout->size = (size_t)metadata.st_size;
    layout->bytes = mmap(NULL, layout->size, PROT_READ, MAP_PRIVATE, fd, 0);
    close(fd);
    if (layout->bytes == MAP_FAILED) {
        perror(path);
        return false;
    }
    return true;
}

static unsigned word(const uint8_t *bytes) {
    return 256u * bytes[0] + bytes[1];
}

int main(int argc, char **argv) {
    if (argc != 3) {
        fprintf(stderr, "Usage: gds_compare BASELINE CANDIDATE\n");
        return 2;
    }
    struct layout baseline, candidate;
    if (!map_file(argv[1], &baseline) || !map_file(argv[2], &candidate)) {
        return 2;
    }
    if (baseline.size != candidate.size) {
        fprintf(stderr, "GDS byte lengths differ\n");
        return 1;
    }

    size_t records = 0, changed_dates = 0, offset = 0;
    while (offset < baseline.size) {
        size_t remaining = baseline.size - offset;
        const uint8_t *left = baseline.bytes + offset;
        const uint8_t *right = candidate.bytes + offset;
        if (remaining < 4 || memcmp(left, right, 4) != 0) {
            fprintf(stderr, "GDS headers differ at byte %zu\n", offset);
            return 1;
        }
        unsigned length = word(left);
        unsigned tag = word(left + 2);
        if (length < 4 || length % 2 != 0 || length > remaining) {
            fprintf(stderr, "Malformed GDS record at byte %zu\n", offset);
            return 2;
        }
        bool timestamp = length == 28 && (tag == 0x0102 || tag == 0x0502);
        if (memcmp(left + 4, right + 4, length - 4) != 0) {
            if (!timestamp) {
                fprintf(stderr, "GDS payload differs at byte %zu, record %04x\n", offset, tag);
                return 1;
            }
            ++changed_dates;
        }
        ++records;
        offset += length;
    }
    printf("GDS_RECORDS_MATCH bytes=%zu records=%zu date_records_differing=%zu\n",
           baseline.size, records, changed_dates);
    return 0;
}
