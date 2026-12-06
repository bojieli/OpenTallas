// Legalize single-height cells on the split placement rows before service-row DPL.
// Site coordinates and obstacle bounds use integer database units. Cell priority
// chooses packing order; position minimizes the L1 displacement from the input.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>

using Coord = std::int64_t;
using Intervals = std::map<Coord, Coord>;  // half-open intervals [left, right)

struct Rect { Coord left, bottom, right, top; };
struct Cell { std::size_t id; Coord x, y, width, height; int priority; };
struct Row {
    Coord y = 0, pitch = 0, phase = 0, height = 0;
    std::string orient;
    Intervals free;
    // Only interval starts whose interval fits the specified master width.
    std::map<Coord, std::set<Coord>> starts;
};
struct Choice {
    Coord distance = std::numeric_limits<Coord>::max(), x = 0, interval = 0;
    Row* row = nullptr;
};

static void require(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}

static void read_row(std::istream& in, std::map<Coord, Row>& grid) {
    Coord x, y, pitch, count, height;
    std::string orient;
    require(bool(in >> x >> y >> pitch >> count >> height >> orient), "invalid row record");
    require(pitch > 0 && count > 0 && height > 0 && (orient == "R0" || orient == "MX"),
            "unsupported row geometry");
    Row& row = grid[y];
    require(!row.pitch || (row.pitch == pitch && row.height == height &&
            (x - row.phase) % pitch == 0 && row.orient == orient),
            "incompatible segments on one row");
    row.y = y;
    row.pitch = pitch;
    row.phase = x % pitch;
    row.height = height;
    row.orient = orient;
    auto result = row.free.emplace(x, x + pitch * count);
    require(result.second, "duplicate row segment");
}

static void cut_obstacle(Row& row, const Rect& obstacle) {
    Coord left = row.phase + row.pitch * Coord(std::floor(double(obstacle.left - row.phase) / row.pitch));
    Coord right = row.phase + row.pitch * Coord(std::ceil(double(obstacle.right - row.phase) / row.pitch));
    auto next = row.free.lower_bound(left);
    if (next != row.free.begin()) --next;
    while (next != row.free.end() && next->first < right) {
        auto current = next++;
        auto [a, b] = *current;
        if (b <= left) continue;
        row.free.erase(current);
        if (a < left) row.free.emplace(a, left);
        if (b > right) row.free.emplace(right, b);
    }
}

static void nearest_in_row(Row& row, const Cell& cell, Choice& best) {
    auto& starts = row.starts.at(cell.width);
    Coord target = row.phase + row.pitch * Coord(std::round(double(cell.x - row.phase) / row.pitch));
    auto consider = [&](Coord start) {
        Coord x = std::clamp(target, start, row.free.at(start) - cell.width);
        Coord distance = std::abs(x - cell.x) + std::abs(row.y - cell.y);
        if (distance < best.distance) best = {distance, x, start, &row};
    };
    // The two intervals bracketing the closest site suffice in a single row.
    auto it = starts.lower_bound(target);
    if (it != starts.end()) consider(*it);
    if (it != starts.begin()) consider(*std::prev(it));
}

static Choice closest_site(std::vector<Row*>& rows, const Cell& cell) {
    auto it = std::lower_bound(rows.begin(), rows.end(), cell.y,
                               [](Row* row, Coord y) { return row->y < y; });
    auto high = it - rows.begin(), low = high - 1;
    const Coord infinity = std::numeric_limits<Coord>::max();
    Choice best;
    while (true) {
        Coord down = low >= 0 ? cell.y - rows[low]->y : infinity;
        Coord up = high < static_cast<decltype(high)>(rows.size()) ? rows[high]->y - cell.y : infinity;
        if (std::min(down, up) >= best.distance) break;
        if (down <= up) nearest_in_row(*rows[low--], cell, best);
        else nearest_in_row(*rows[high++], cell, best);
    }
    require(best.row != nullptr, "out of legal sites");
    return best;
}

static void occupy(const Choice& seat, Coord width, const std::set<Coord>& widths) {
    Row& row = *seat.row;
    Coord left = seat.interval, right = row.free.at(left);
    row.free.erase(left);
    for (Coord w : widths) {
        if (w > right - left) break;
        auto& index = row.starts.at(w);
        index.erase(left);
        if (seat.x - left >= w) index.insert(left);
        if (right - seat.x - width >= w) index.insert(seat.x + width);
    }
    if (seat.x > left) row.free.emplace(left, seat.x);
    if (seat.x + width < right) row.free.emplace(seat.x + width, right);
}

static void pack(std::istream& in, std::ostream& out) {
    std::map<Coord, Row> grid;
    std::vector<Cell> cells;
    std::vector<Rect> obstacles;
    std::set<Coord> widths;
    std::string tag;
    while (in >> tag) {
        if (tag == "R") {
            read_row(in, grid);
        } else if (tag == "F") {
            Rect box;
            require(bool(in >> box.left >> box.bottom >> box.right >> box.top), "invalid obstacle");
            require(box.left < box.right && box.bottom < box.top, "empty obstacle");
            obstacles.push_back(box);
        } else if (tag == "C") {
            Cell c;
            c.id = cells.size();
            require(bool(in >> c.x >> c.y >> c.width >> c.height >> c.priority), "invalid cell");
            cells.push_back(c);
            widths.insert(c.width);
        } else {
            throw std::runtime_error("unknown input tag " + tag);
        }
    }
    require(!grid.empty(), "no placement rows");
    const Row& first = grid.begin()->second;
    for (const auto& [y, row] : grid) {
        require(row.height == first.height && row.pitch == first.pitch &&
                (y - first.y) % first.height == 0 && (row.phase - first.phase) % first.pitch == 0,
                "mixed row lattice");
        Coord end = std::numeric_limits<Coord>::lowest();
        for (auto [left, right] : row.free) {
            require(left >= end, "overlapping row segments");
            end = right;
        }
    }
    for (const Cell& c : cells)
        require(c.height == first.height && c.width > 0 && c.width % first.pitch == 0,
                "unsupported cell geometry");
    for (const Rect& box : obstacles) {
        for (auto it = grid.upper_bound(box.bottom - first.height);
             it != grid.end() && it->first < box.top; ++it)
            cut_obstacle(it->second, box);
    }
    std::vector<Row*> rows;
    for (auto& [y, row] : grid) {
        rows.push_back(&row);
        for (Coord width : widths) {
            auto& index = row.starts[width];
            for (auto [left, right] : row.free)
                if (right - left >= width) index.insert(index.end(), left);
        }
    }
    std::stable_sort(cells.begin(), cells.end(), [](const Cell& a, const Cell& b) {
        return a.priority < b.priority;
    });
    Coord total = 0, maximum = 0;
    for (const Cell& cell : cells) {
        Choice seat = closest_site(rows, cell);
        occupy(seat, cell.width, widths);
        out << cell.id << ' ' << seat.x << ' ' << seat.row->y << ' ' << seat.row->orient << '\n';
        total += seat.distance;
        maximum = std::max(maximum, seat.distance);
    }
    std::cout << "SVC_SITE_PACK cells " << cells.size() << " displacement_dbu total "
              << total << " max " << maximum << '\n';
}

int main(int argc, char** argv) {
    try {
        require(argc == 3, "usage: svc_site_pack input output");
        std::ifstream in(argv[1]);
        std::ofstream out(argv[2]);
        require(in.is_open() && out.is_open(), "cannot open input or output");
        pack(in, out);
        out.close();
        require(!in.bad() && !out.fail(), "placement file I/O failure");
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "SVC_SITE_PACK: " << error.what() << '\n';
        return 1;
    }
}
