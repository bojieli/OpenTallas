#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <tuple>
#include <vector>

struct Shape {
    int32_t x0, y0, x1, y1;
    uint32_t net;
};
static_assert(sizeof(Shape) == 20);

using NetPair = std::pair<uint32_t, uint32_t>;

int band_index(int position) {
    constexpr int band_height = 200;
    int index = position / band_height;
    return position % band_height < 0 ? index - 1 : index;
}

bool shape_order(const Shape& a, const Shape& b) {
    return std::tie(a.x0, a.y0, a.x1, a.y1, a.net)
        < std::tie(b.x0, b.y0, b.x1, b.y1, b.net);
}

void sweep_band(std::vector<Shape>& band, bool flip, std::map<NetPair, Shape>& pairs) {
    std::sort(band.begin(), band.end(), shape_order);
    std::vector<const Shape*> active;
    size_t prune_at = 64;
    for (const Shape& current : band) {
        if (active.size() > prune_at) {
            std::erase_if(active, [&](const Shape* prior) { return prior->x1 <= current.x0; });
            prune_at = std::max<size_t>(64, 2 * active.size());
        }
        for (const Shape* prior : active) {
            if (prior->x1 <= current.x0 || prior->y0 >= current.y1
                || current.y0 >= prior->y1 || current.net == prior->net) {
                continue;
            }
            Shape box{current.x0, std::max(current.y0, prior->y0),
                      std::min(current.x1, prior->x1), std::min(current.y1, prior->y1), 0};
            if (flip) {
                std::swap(box.x0, box.y0);
                std::swap(box.x1, box.y1);
            }
            pairs.try_emplace(std::minmax(current.net, prior->net), box);
        }
        active.push_back(&current);
    }
}

int main(int argc, char** argv) {
    try {
        if (argc != 2) {
            throw std::runtime_error("expected one layer file");
        }
        std::ifstream file(argv[1], std::ios::binary);
        if (!file) {
            throw std::runtime_error("cannot open layer file");
        }
        int64_t length_x = 0;
        int64_t length_y = 0;
        uint64_t count = 0;
        Shape shape;
        while (file.read(reinterpret_cast<char*>(&shape), sizeof(shape))) {
            length_x += static_cast<int64_t>(shape.x1) - shape.x0;
            length_y += static_cast<int64_t>(shape.y1) - shape.y0;
            ++count;
        }
        if (!file.eof() || file.gcount()) {
            throw std::runtime_error("incomplete shape record");
        }
        const bool flip = length_y > length_x;
        file.clear();
        file.seekg(0);
        std::map<int, std::vector<Shape>> bands;
        while (file.read(reinterpret_cast<char*>(&shape), sizeof(shape))) {
            if (shape.x1 <= shape.x0 || shape.y1 <= shape.y0) {
                continue;
            }
            if (flip) {
                std::swap(shape.x0, shape.y0);
                std::swap(shape.x1, shape.y1);
            }
            const int last_band = band_index(shape.y1 - 1);
            for (int band = band_index(shape.y0); band <= last_band; ++band) {
                bands[band].push_back(shape);
            }
        }
        std::map<NetPair, Shape> pairs;
        for (auto it = bands.begin(); it != bands.end();) {
            sweep_band(it->second, flip, pairs);
            it = bands.erase(it);
        }
        std::cout << count << '\n';
        for (const auto& [nets, box] : pairs) {
            std::cout << nets.first << ' ' << nets.second << ' '
                      << box.x0 << ' ' << box.y0 << ' ' << box.x1 << ' ' << box.y1 << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 2;
    }
}
