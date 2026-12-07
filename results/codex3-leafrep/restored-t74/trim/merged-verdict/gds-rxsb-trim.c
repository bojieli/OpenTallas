#include <stdint.h>
#include <stdio.h>
#include <string.h>

enum { STRNAME = 0x0606, ENDSTR = 0x0700, BOUNDARY = 0x0800,
       LAYER = 0x0d02, DATATYPE = 0x0e02, XY = 0x1003, ENDEL = 0x1100 };
static const char design[] = "s81p_ot_s81sl_leaf__t74";

struct Tip {
    uint32_t left, bottom, right, top, original_x, trimmed_x;
    unsigned hits;
};

/* Coordinates in the pinned 0.25 nm GDS grid. The native DEF audit proves
   the first patch occurs twice on one signal net, the second once. */
static struct Tip tips[] = {
    {1244540, 3736944, 1244596, 3737040, 1244596, 1244592, 0},
    {1806188, 3436272, 1806292, 3436368, 1806188, 1806192, 0},
};

static uint32_t get32(const uint8_t *bytes) {
    return ((uint32_t)bytes[0] << 24) | ((uint32_t)bytes[1] << 16) |
           ((uint32_t)bytes[2] << 8) | bytes[3];
}

static void put32(uint8_t *bytes, uint32_t value) {
    bytes[0] = value >> 24;
    bytes[1] = value >> 16;
    bytes[2] = value >> 8;
    bytes[3] = value;
}

static int edit_rectangle(uint8_t *xy, struct Tip *tip) {
    unsigned corners = 0;
    if (memcmp(xy, xy + 32, 8))
        return 0;
    for (unsigned i = 0; i < 4; ++i) {
        uint32_t x = get32(xy + i * 8);
        uint32_t y = get32(xy + i * 8 + 4);
        if ((x != tip->left && x != tip->right) ||
            (y != tip->bottom && y != tip->top))
            return 0;
        corners |= 1u << ((x == tip->right) * 2 + (y == tip->top));
    }
    if (corners != 15)
        return 0;
    for (unsigned i = 0; i < 5; ++i)
        if (get32(xy + i * 8) == tip->original_x)
            put32(xy + i * 8, tip->trimmed_x);
    ++tip->hits;
    return 1;
}

int main(int argc, char **argv) {
    if (argc != 2)
        return 2;
    FILE *in = fopen(argv[1], "rb");
    if (!in)
        return 2;
    setvbuf(in, NULL, _IOFBF, 1 << 20);
    setvbuf(stdout, NULL, _IOFBF, 1 << 20);
    uint8_t record[65536];
    int parent = 0, rectangle = 0, layer = -1, purpose = -1, seen_top = 0;
    uint64_t records = 0;
    size_t header;
    while ((header = fread(record, 1, 4, in)) == 4) {
        unsigned length = 256u * record[0] + record[1];
        unsigned tag = 256u * record[2] + record[3];
        if (length < 4 || length % 2 || fread(record + 4, 1, length - 4, in) != length - 4)
            return 2;
        if (tag == STRNAME) {
            unsigned name_length = length - 4;
            if (name_length && !record[length - 1])
                --name_length;
            parent = name_length == sizeof(design) - 1 &&
                     !memcmp(record + 4, design, name_length);
            seen_top += parent;
        } else if (tag == ENDSTR) {
            parent = 0;
        } else if (tag == BOUNDARY) {
            rectangle = parent;
            layer = purpose = -1;
        } else if (tag == ENDEL) {
            rectangle = 0;
        } else if (rectangle && tag == LAYER && length == 6) {
            layer = 256u * record[4] + record[5];
        } else if (rectangle && tag == DATATYPE && length == 6) {
            purpose = 256u * record[4] + record[5];
        } else if (rectangle && layer == 40 && purpose == 0 && tag == XY && length == 44) {
            for (unsigned i = 0; i < sizeof(tips) / sizeof(tips[0]); ++i)
                if (edit_rectangle(record + 4, &tips[i]))
                    break;
        }
        if (fwrite(record, 1, length, stdout) != length)
            return 2;
        ++records;
    }
    fprintf(stderr, "GDS_RXSB_DELTA records=%llu top=%d tip1=%u tip2=%u\n",
            (unsigned long long)records, seen_top, tips[0].hits, tips[1].hits);
    if (header || !feof(in) || ferror(in) || !records || seen_top != 1 ||
        tips[0].hits < 1 || tips[0].hits > 2 || tips[1].hits != 1 || fflush(stdout))
        return 2;
    return fclose(in) != 0;
}
