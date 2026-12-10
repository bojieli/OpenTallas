"""R5 native H8 source calendar; actual route ages are required, no adoption."""


def plan_halves_h8(east_earliest, west_earliest, route_ages, cfg_capture_edge, parameter_last_pin_edge, gap=1,
                   *, align_entry_arrivals=True, departure_step=1):
    """Book both PV passes; optionally use measured asymmetric entry arrivals.

    With aligned arrivals, the returned extra_padding must be realized on the
    physical paths. Otherwise each entry gets its own four window offsets.
    departure_step preserves each source's release phase when pushing dates.
    """
    halves = ("E", "W")
    keys = ("E_E", "E_W", "W_E", "W_W")
    if set(route_ages) != set(keys) or any(type(route_ages[k]) is not int or route_ages[k] < 0 for k in keys):
        raise ValueError("Four actual nonnegative integer route/landing ages required")
    if any(type(v) is not int or v < 0 for v in (cfg_capture_edge, parameter_last_pin_edge, gap)):
        raise ValueError("Source calendar uses nonnegative rising edges")
    if len(east_earliest) != 2 or len(west_earliest) != 2 or any(
        type(v) is not int or v < 0 for v in (*east_earliest, *west_earliest)
    ):
        raise ValueError("Two actual earliest departures per half required")
    if type(departure_step) is not int or departure_step < 1:
        raise ValueError("Departure step must be a positive integer")

    effective_ages = dict(route_ages)
    if align_entry_arrivals:
        for source in halves:
            max_age = max(route_ages[f"{source}_{entry}"] for entry in halves)
            for entry in halves:
                effective_ages[f"{source}_{entry}"] = max_age

    next_arrival = dict.fromkeys(halves, cfg_capture_edge + 3)
    calendars = {entry: [] for entry in halves}
    passes = []
    for k in range(2):
        departures = {}
        arrivals = {}
        for source, earliest in (("E", east_earliest[k]), ("W", west_earliest[k])):
            minimum = max(next_arrival[entry] - effective_ages[f"{source}_{entry}"] for entry in halves)
            delay = max(0, minimum - earliest)
            departure = earliest + ((delay + departure_step - 1) // departure_step) * departure_step
            departures[source] = departure
            arrivals[source] = {}
            for entry in halves:
                arrival = departure + effective_ages[f"{source}_{entry}"]
                arrivals[source][entry] = arrival
                calendars[entry].append(arrival - cfg_capture_edge)
                next_arrival[entry] = arrival + 320 + gap
        row = dict(k=k, east_departure=departures["E"], west_departure=departures["W"],
                   east_arrival=max(arrivals["E"].values()), west_arrival=max(arrivals["W"].values()),
                   extra_source_edges=dict(E=departures["E"]-east_earliest[k], W=departures["W"]-west_earliest[k]))
        if not align_entry_arrivals:
            row["arrival_by_entry"] = arrivals
        passes.append(row)

    if any(not 3 <= x < 65536 for calendar in calendars.values() for x in calendar):
        raise ValueError("Four first-record dates must fit actual16-bit fields after configuration")
    east0, west0, east1, west1 = calendars["E"]
    peer0, local0, peer1, local1 = calendars["W"]
    # The entry decoder registers LAUNCH before the native ingress sees it.
    launch = max(passes[-1]["west_arrival"] + 321, parameter_last_pin_edge + 1)
    return dict(passes=passes, cfg_capture_edge=cfg_capture_edge, route_age=dict(route_ages),
                extra_padding={k: effective_ages[k]-route_ages[k] for k in keys},
                entry_E=dict(local_first=east0, peer_first=west0, local_first1=east1, peer_first1=west1),
                entry_W=dict(local_first=local0, peer_first=peer0, local_first1=local1, peer_first1=peer1),
                source_records_per_half_per_pass=320, joined_records=1280,
                launch_pin_edge=launch, first_generated_q=launch+3, last_generated_q=launch+1086,
                generated_words=534, generated_frames=17, job_gate_added_frames=17,
                so_order=[g for i in range(8) for g in (i,i+8)], so_operand_row_interval=2,
                calendar_qualified=False,
                remaining="Apply both passes GO/PVO and completion dates to actual source programme; join owner/epoch "
                          "and original SOT write/read/retire windows; qualify actual composed numerical mechanism")


def control_frames_h8(owner, position, se_jid, so_jid, local_first, peer_first, local_first1, peer_first1, parameters):
    if type(owner) is not int or not 0 <= owner < 2**20 or type(position) is not int or not 0 <= position < 2**21:
        raise ValueError('Actual20-bit owner and21-bit position required')
    if any(type(v) is not int or not 0 <= v < 256 for v in (se_jid, so_jid)):
        raise ValueError('Actual8-bit SE/SO identity required')
    fs = (local_first, peer_first, local_first1, peer_first1)
    if any(type(v) is not int or not 3 <= v < 65536 for v in fs) or any(abs(fs[i]-fs[j]) < 320 for i in range(4) for j in range(i+1,4)):
        raise ValueError('Four disjoint320-edge windows after configuration required')
    if local_first1 <= local_first or peer_first1 <= peer_first:
        raise ValueError('Each half must deliver pass0 before pass1')
    if len(parameters) != 5 or any(type(v) is not int or not 0 <= v < 2**512 for v in parameters):
        raise ValueError('Five actual position-owned512-bit parameter rows required')
    def hdr(subop, n, spec):
        return (15<<508)|(1<<503)|((owner&255)<<495)|(n<<480)|(position<<459)|(((owner>>8)&1023)<<449)|(subop<<444)|spec
    cfg = owner | (se_jid<<20) | (so_jid<<28)
    for x, shift in zip(fs, (36,52,68,84)):
        cfg |= x << shift
    return dict(CFG=[hdr(0,0,cfg)],PARAM=[hdr(1,5,owner)]+list(parameters),LAUNCH=[hdr(2,0,owner)])
