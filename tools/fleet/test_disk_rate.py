import unittest
import disk_rate as D


class Rate(unittest.TestCase):
    def test_projection(self):
        now = 10000.0
        pts = [(now - 3600, 400e9), (now, 350e9)]                       # 50 GB/h falling, 350 GB free -> (350-50)/50 = 6 h
        h, r = D.project(pts, now)
        self.assertAlmostEqual(h, 6.0, places=1); self.assertAlmostEqual(r, 50.0, places=1)

    def test_not_falling_or_too_little_data(self):
        now = 10000.0
        self.assertIsNone(D.project([(now - 3600, 300e9), (now, 400e9)], now))
        self.assertIsNone(D.project([(now - 100, 400e9), (now, 350e9)], now))
        self.assertIsNone(D.project([(now, 400e9)], now))


def test_interrupted_alert_keeps_all_samples_and_retries_only_unfinished(tmp_path, monkeypatch):
    import json
    import pytest

    hist = tmp_path / 'rates.json'
    disk = '/srv/opentallas-scratch2'
    hosts = ['first', 'slow', 'later']
    monkeypatch.setattr(D, 'HOSTS', hosts)
    monkeypatch.setattr(D, 'HIST', str(hist))
    monkeypatch.setattr(D, 'auto_retire', lambda *args: '')
    free = dict.fromkeys(hosts, 240e9)
    monkeypatch.setattr(D, 'sample', lambda host: {disk: free[host]})
    pushed, stopped, cleared = [], [], []
    opts = dict(post=False, pusher=lambda *args: pushed.append(args), clearer=cleared.append,
                stopper=lambda h: stopped.append(h) or '', holder=lambda *_: '', writers=lambda _: '')
    D.main(now=10000, **opts)
    free.update(first=110e9, slow=100e9, later=230e9)
    pushed.clear()
    cleared.clear()

    def interrupt(host):
        if host == 'slow':
            raise TimeoutError('scanner interrupted by cron')
        return ''

    with pytest.raises(TimeoutError):
        D.main(now=13600, **dict(opts, writers=interrupt))
    assert pushed == [('first', 130, 13600), ('slow', 140, 13600), ('later', 10, 13600)]
    assert cleared == ['later']
    state = json.loads(hist.read_text())
    for host in hosts:
        assert state['pts'][host + '|' + disk][-1] == [13600, free[host]]
    assert state['alerted'] == {'first|' + disk: 13600}
    free.update(first=85e9, slow=75e9)
    alerts = D.main(now=14500, **opts)
    assert len(alerts) == 1 and alerts[0].startswith('DISK-RATE slow ')
    assert stopped == ['first', 'slow']
