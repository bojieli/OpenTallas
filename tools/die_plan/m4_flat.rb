ly = RBA::Layout.new; ly.read($in_gds)
tops = ly.top_cells.map { |c| c.name }
t = ly.cell($top) || ly.top_cell
ly.flatten(t.cell_index, -1, true)
opt = RBA::SaveLayoutOptions.new; opt.clear_cells; opt.add_cell(t.cell_index)
ly.write($out_gds, opt)
puts "tops #{tops.size} flat #{t.name}"
