#include <stdint.h>
#include <stdio.h>
#include <string.h>
int main(int argc, char **argv) {
    if (argc != 2) return 2;
    FILE *in = fopen(argv[1], "rb");
    if (!in) return 2;
    setvbuf(in, NULL, _IOFBF, 1 << 20);
    setvbuf(stdout, NULL, _IOFBF, 1 << 20);
    uint8_t record[65536];
    uint64_t count = 0, dates = 0, bytes = 0;
    size_t header;
    while ((header = fread(record, 1, 4, in)) == 4) {
        unsigned length = 256u * record[0] + record[1];
        unsigned tag = 256u * record[2] + record[3];
        if (length < 4 || length % 2 || fread(record + 4, 1, length - 4, in) != length - 4) return 2;
        if (length == 28 && (tag == 0x0102 || tag == 0x0502)) {
            memset(record + 4, 0, length - 4);
            ++dates;
        }
        if (fwrite(record, 1, length, stdout) != length) return 2;
        bytes += length;
        ++count;
    }
    if (header || !feof(in) || ferror(in) || !count || fflush(stdout)) return 2;
    fprintf(stderr, "GDS_NORMALIZED bytes=%llu records=%llu timestamp_records=%llu\n",
            (unsigned long long)bytes, (unsigned long long)count, (unsigned long long)dates);
    return fclose(in) != 0;
}
