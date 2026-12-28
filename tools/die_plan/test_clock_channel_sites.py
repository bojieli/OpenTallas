"""Top-owned freed channels retain clock sites; macros/PHY remain excluded."""
from types import SimpleNamespace
import die_trial as D
from clock_reach import actual_reach


def plan(channels=(),cores=(),phy=()):
    return SimpleNamespace(W=900,H=200,parts={'a':{'type':'t','origin_um':[0,0]},'b':{'type':'t','origin_um':[800,0]}},
        types={'t':{'outline_um':[100,200],'hard_cores':list(cores)}},
        die={'channels':list(channels),'pg':{'domains':list(phy)}},to_die=lambda n,q:((0 if n=='a' else 800)+q[0],q[1]))


def test_declared_freed_channel_is_legal_but_arbitrary_whitespace_is_not():
    assert not D.SiteMap(plan()).legal((450,50))
    s=D.SiteMap(plan([{'rect_um':[100,0,800,100]}]))
    assert s.legal((450,50))
    assert not s.legal((450,150))


def test_channel_never_releases_a_phy_or_macro_blockage():
    s=D.SiteMap(plan([{'rect_um':[0,0,900,200]}],
        cores=[{'origin_um':[20,20],'outline_um':[40,40]}],
        phy=[{'rect_um':[400,20,500,80],'nets':['VDDPHY','VSS']}]))
    assert not s.legal((40,40))
    assert not s.legal((450,50))
    assert s.legal((650,50))


def test_repeater_construction_uses_freed_channel_instead_of_crossing_it():
    s=D.SiteMap(plan([{'rect_um':[100,0,800,200]}]))
    nodes={0:{'x':50,'y':100,'parent':None,'taps':[]},1:{'x':850,'y':100,'parent':0,'taps':[]}}
    _,places,_,buf,parent=D.tree_netlist(nodes,[],rep_um=200,site=s,clock_cell='inv2')
    report=actual_reach({'sites':{n:[x,y] for n,x,y in places},'parent_of':parent,'node_buf':buf,'taps':[]},405)
    assert report['verdict']=='PASS'
    assert report['worst_um']<=200


def test_island_takes_whole_cells_only():
    isl={'rect_um':[200.,50.,206.,54.],'clock_channel':True}
    s=D.clock_site(plan([isl]))
    assert s.legal((200.54,50.54))
    assert s.legal((206-2.052,50.54))                    # the widest cell (2.052-um inverter) ends at the edge
    assert not s.legal((206-2.03,50.54))
    assert not s.legal((206-0.52,50.54))                 # the corner alone lies inside
    assert not s.legal((207.,50.54)) and not s.legal((201.,54.2))
    assert D.clock_site(plan([{'rect_um':isl['rect_um']}])).legal((206-0.52,50.54))      # a channel without the key: as before


def bump_plan(channels):
    return SimpleNamespace(W=900.,H=600.,parts={},types={},die={'channels':channels,'pg':{'bumps':{'pitch_um':150.,'pad_um':60.}}})


def test_power_bumps_stay_over_a_clock_channel_only():
    r=[100.,100.,800.,500.]
    full=D.bump_grid(bump_plan([]),[])
    assert D.bump_grid(bump_plan([{'rect_um':r,'clock_channel':True}]),[])==full
    for ch in ({'rect_um':r},{'rect_um':r,'clock_channel':False}):
        got=D.bump_grid(bump_plan([ch]),[])
        assert set(got)<set(full)
        assert not any(r[0]<=x<=r[2] and r[1]<=y<=r[3] for _,x,y in got)
