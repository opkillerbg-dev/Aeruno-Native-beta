import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import deprecated_fit_guard as fit
import job_permissions_check as perms

class DeprecatedFitTests(unittest.TestCase):
    def make_project(self):
        tmp=tempfile.TemporaryDirectory(); root=Path(tmp.name)
        (root/'app/src/main').mkdir(parents=True)
        (root/'gradle').mkdir()
        return tmp,root
    def test_clean_native_code_passes(self):
        t,r=self.make_project(); self.addCleanup(t.cleanup)
        (r/'app/src/main/Main.kt').write_text('class NativeStepsAdapter')
        self.assertEqual(fit.scan_project(r),[])
    def test_banned_google_fit_symbols_fail(self):
        t,r=self.make_project(); self.addCleanup(t.cleanup)
        (r/'app/src/main/Bad.kt').write_text('val client: HistoryClient = Fitness.getHistoryClient(context)')
        issues=fit.scan_project(r)
        self.assertTrue(any('HistoryClient' in x for x in issues))
        self.assertTrue(any('Fitness' in x for x in issues))
    def test_recording_api_on_mobile_is_blocked_without_od03(self):
        t,r=self.make_project(); self.addCleanup(t.cleanup)
        (r/'app/src/main/Bad.kt').write_text('FitnessLocal.getLocalRecordingClient(context)')
        self.assertTrue(any('blocked until OD-03' in x for x in fit.scan_project(r)))
    def test_fit_dependency_is_blocked_without_od03(self):
        t,r=self.make_project(); self.addCleanup(t.cleanup)
        (r/'gradle/libs.versions.toml').write_text('fit = "com.google.android.gms:play-services-fitness:21.2.0"')
        self.assertTrue(any('dependency is blocked' in x for x in fit.scan_project(r)))
    def test_fallback_only_allowed_with_explicit_od03_record(self):
        t,r=self.make_project(); self.addCleanup(t.cleanup)
        (r/'docs/log').mkdir(parents=True)
        (r/'docs/log/OD03.md').write_text('OD-03: APPROVED\n')
        (r/'app/src/main/Bad.kt').write_text('FitnessLocal.getLocalRecordingClient(context)')
        self.assertEqual(fit.scan_project(r),[])

class PermissionAuditTests(unittest.TestCase):
    def base(self, job=None):
        return {'permissions':{},'jobs':{'unit':job or {'runs-on':'ubuntu-24.04','permissions':{'contents':'read'},'steps':[{'uses':'actions/checkout@'+'a'*40,'with':{'persist-credentials':False}}]}}}
    def test_valid_workflow_passes(self):
        self.assertEqual(perms.audit_workflow(self.base()),[])
    def test_top_level_permissions_not_empty_fails(self):
        w=self.base(); w['permissions']={'contents':'read'}
        self.assertTrue(any('top-level' in x for x in perms.audit_workflow(w)))
    def test_missing_per_job_scope_fails(self):
        w=self.base(); del w['jobs']['unit']['permissions']
        self.assertTrue(any('per-job' in x for x in perms.audit_workflow(w)))
    def test_zip_derived_write_permission_fails(self):
        w=self.base({'name':'Zone 1 — preflight','runs-on':'ubuntu-24.04','permissions':{'contents':'write'},'working-directory':'${{ runner.temp }}/candidate','steps':[]})
        self.assertTrue(any('ZIP-derived' in x for x in perms.audit_workflow(w)))
    def test_zip_derived_secret_fails(self):
        w=self.base({'name':'Zone 1 preflight','runs-on':'ubuntu-24.04','permissions':{'contents':'read'},'steps':[{'run':'echo ${{ secrets.TEST }}'}]})
        self.assertTrue(any('secret' in x for x in perms.audit_workflow(w)))
    def test_movable_action_tag_fails(self):
        w=self.base(); w['jobs']['unit']['steps'][0]['uses']='actions/checkout@v4'
        self.assertTrue(any('not pinned' in x for x in perms.audit_workflow(w)))
    def test_checkout_must_disable_persisted_credentials(self):
        w=self.base(); w['jobs']['unit']['steps'][0]['with']['persist-credentials']=True
        self.assertTrue(any('persist-credentials: false' in x for x in perms.audit_workflow(w)))
    def test_self_hosted_fails(self):
        w=self.base(); w['jobs']['unit']['runs-on']='self-hosted'
        self.assertTrue(any('self-hosted' in x for x in perms.audit_workflow(w)))
    def test_pull_request_target_fails(self):
        w=self.base(); w['pull_request_target']={}
        self.assertTrue(any('pull_request_target' in x for x in perms.audit_workflow(w)))

if __name__=='__main__': unittest.main(verbosity=2)
