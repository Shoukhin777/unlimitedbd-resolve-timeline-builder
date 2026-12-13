# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import MagicMock,patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_duration(self):
        self.assertEqual(run(E)["frames"],72)
    def test_offset(self):
        self.assertEqual(run(E)["clips"][1]["record_offset"],24)
    def test_bad_range(self):
        d=copy.deepcopy(E);d["clips"][0]["end"]=-1;self.assertRaises(ValueError,run,d)
    def test_empty(self):
        self.assertRaises(ValueError,run,dict(E,clips=[]))
    def test_apply(self):
        from core import apply
        a=MagicMock();p=a.GetProjectManager.return_value.GetCurrentProject.return_value;p.GetName.return_value=E["project"];p.GetTimelineCount.return_value=0;p.GetSetting.return_value="24";pool=p.GetMediaPool.return_value;pool.AppendToTimeline.return_value=[1,2];self.assertEqual(apply(E,a,{"intro":object(),"detail":object()})["clips_appended"],2);self.assertEqual(pool.AppendToTimeline.call_args.args[0][1]["startFrame"],10)
    def test_duplicate(self):
        from core import apply
        a=MagicMock();p=a.GetProjectManager.return_value.GetCurrentProject.return_value;p.GetName.return_value=E["project"];p.GetTimelineCount.return_value=1;p.GetTimelineByIndex.return_value.GetName.return_value=E["timeline"];self.assertRaises(ValueError,apply,E,a,{});p.GetMediaPool.assert_not_called()
    def test_missing_media(self):
        from core import apply
        a=MagicMock();p=a.GetProjectManager.return_value.GetCurrentProject.return_value;p.GetName.return_value=E["project"];p.GetTimelineCount.return_value=0;self.assertRaises(ValueError,apply,E,a,{});p.GetMediaPool.assert_not_called()
