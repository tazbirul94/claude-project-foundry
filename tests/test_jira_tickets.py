"""Professional content, hierarchy and user-only language preference tests; no Jira calls."""
import copy
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location('jira_tickets',ROOT/'scripts/jira_tickets.py')
j=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(j)


class JiraTickets(unittest.TestCase):
    def setUp(self):
        self.draft=json.loads((ROOT/'.claude/framework/templates/jira-draft.example.json').read_text())

    def test_parent_first_order_without_mutating_the_draft(self):
        original=copy.deepcopy(self.draft)
        ordered=j.validate(self.draft)
        ids=[i['id'] for i in ordered]
        self.assertLess(ids.index('billing-epic'),ids.index('export-story'))
        self.assertLess(ids.index('export-task'),ids.index('filter-subtask'))
        self.assertEqual(self.draft,original)

    def test_all_types_have_professional_fields_and_english_sections(self):
        output=j.render(self.draft)
        for title in ('Acceptance criteria','Verification / test plan','User story','Business value','Steps to reproduce','Expected behavior','Actual behavior','Deliverables'):
            self.assertIn(title,output)
        self.assertIn('As a billing clerk',output)
        self.assertIn('AC1:',output)

    def test_german_sections_and_story_frame_without_assuming_translation(self):
        self.draft['language']='de'
        self.draft['items'][0]['user_story']={'role':'Sachbearbeiter','need':'gefilterte Rechnungen exportieren','benefit':'die Abrechnung korrekt abgestimmt werden kann'}
        output=j.render(self.draft)
        self.assertIn('Akzeptanzkriterien',output)
        self.assertIn('Schritte zur Reproduktion',output)
        self.assertIn('Als Sachbearbeiter möchte ich',output)
        self.assertIn('damit die Abrechnung',output)
        self.assertIn('https://example.atlassian.net / DEMO',output)

    def test_missing_language_and_incomplete_acceptance_are_refused(self):
        self.draft['language']='auto'
        with self.assertRaises(ValueError):j.validate(self.draft)
        self.draft['language']='en';self.draft['items'][0]['acceptance_criteria']=[]
        with self.assertRaises(ValueError):j.validate(self.draft)

    def test_invalid_parent_and_cycle_are_refused(self):
        self.draft['items'][-1]['parent']='billing-epic'
        with self.assertRaises(ValueError):j.validate(self.draft)
        self.draft['items'][-1]['parent']='export-task'
        self.draft['items'][1]['parent']='export-story'
        with self.assertRaises(ValueError):j.validate(self.draft)

    def test_existing_parent_requires_kind_and_subtask_project(self):
        sub=self.draft['items'][-1]
        sub.pop('parent');sub['existing_parent']={'key':'OTHER-12','kind':'task'}
        with self.assertRaises(ValueError):j.validate(self.draft)
        sub['existing_parent']={'key':'DEMO-12','kind':'task'}
        self.assertEqual(len(j.validate(self.draft)),5)

    def test_duplicate_ids_missing_bug_context_and_credentials_are_refused(self):
        for mutate in (lambda d:d['items'][1].update(id='export-story'),
                       lambda d:d['items'][2].pop('expected'),
                       lambda d:d.update(api_token='do-not-store'),
                       lambda d:d['items'][0].update(context='Authorization: Bearer do-not-store')):
            draft=copy.deepcopy(self.draft);mutate(draft)
            with self.assertRaises(ValueError):j.validate(draft)

    def test_preference_read_is_no_write_and_remember_is_user_local_and_resettable(self):
        with tempfile.TemporaryDirectory() as raw:
            first=Path(raw).resolve()/'user-one'/'jira-preferences.json';second=Path(raw).resolve()/'user-two'/'jira-preferences.json'
            self.assertIsNone(j.read_preferences(first));self.assertFalse(first.parent.exists())
            j.remember_language('en',first)
            self.assertEqual(j.read_preferences(first),'en')
            self.assertIsNone(j.read_preferences(second))
            self.assertEqual(set(json.loads(first.read_text())),{'schema_version','language'})
            if os.name!='nt':self.assertEqual(first.stat().st_mode & 0o777,0o600)
            j.remember_language('de',first);self.assertEqual(j.read_preferences(first),'de')
            j.forget_language(first);self.assertIsNone(j.read_preferences(first))

    def test_unknown_preference_fields_do_not_become_a_credential_store(self):
        with tempfile.TemporaryDirectory() as raw:
            path=Path(raw).resolve()/'prefs.json';path.write_text('{"schema_version":1,"language":"en","token":"private"}')
            with self.assertRaises(ValueError):j.read_preferences(path)
            with self.assertRaises(ValueError):j.remember_language('de',path)
            self.assertIn('private',path.read_text())

    def test_cli_smoke_reports_local_only_and_changes_no_input(self):
        with tempfile.TemporaryDirectory() as raw:
            path=Path(raw).resolve()/'draft.json';path.write_text(json.dumps(self.draft))
            before=path.read_bytes()
            result=subprocess.run([sys.executable,str(ROOT/'scripts/jira_tickets.py'),'check','--input',str(path)],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertEqual(json.loads(result.stdout)['status'],'VALID_LOCAL_DRAFT')
            self.assertEqual(path.read_bytes(),before)
            result=subprocess.run([sys.executable,str(ROOT/'scripts/jira_tickets.py'),'render','--input',str(path)],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertIn('review before publishing',result.stdout)
