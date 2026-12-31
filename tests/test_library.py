import copy,importlib.util,json,math,re,unittest
from pathlib import Path
import jsonschema
ROOT=Path(__file__).resolve().parents[1]
def read(path):return json.loads((ROOT/path).read_text(encoding="utf-8"))
def module(path,name):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
validator=module("skills/career-profile-setup/scripts/validate_profile.py","profile_validator")
scorer=module("skills/career-job-matching/scripts/score.py","score")
blank_path="skills/career-profile-setup/references/profile-empty.json"
schema_path="skills/career-profile-setup/references/profile-schema.json"
def blank():return read(blank_path)
def score_case():
    return {"jd_complete":True,"gates":[],"axes":{k:{"weights":{"a":20,"b":80},"ratings":{"a":{"rating":1,"evidence":"Fictional"},"b":{"rating":1,"evidence":"Fictional"}}} for k in ("ability","preference")}}

class Structure(unittest.TestCase):
    def test_entries_and_links(self):
        dirs=list((ROOT/"skills").iterdir());self.assertEqual(len(dirs),7)
        for d in dirs:
            s=(d/"SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(s.startswith("---\n"))
            name=re.search(r"^name: (.+)$",s,re.M)
            self.assertEqual(name.group(1),d.name)
            self.assertRegex(s,r"description: .+")
            for l in re.findall(r"\]\((references/[^)]+)\)",s):
                self.assertTrue((d/l).is_file(),str(d/l))
        for d in ("profile-setup","job-search","job-matching","company-research","skill-gap","cv-interview","career-roadmap"):
            self.assertTrue((ROOT/"tests"/d/"scenarios.md").is_file())
    def test_schema_and_form_paths(self):
        schema=read(schema_path);jsonschema.Draft202012Validator.check_schema(schema)
        form=read("skills/career-profile-setup/references/profile-form.json")
        for section in form["sections"]:
            for field in section["fields"]:
                node=blank()
                for part in field["path"].split("."):node=node[part]
    def test_routing(self):
        agents=(ROOT/"AGENTS.md").read_text(encoding="utf-8")
        for d in (ROOT/"skills").iterdir():
            self.assertIn(f"skills/{d.name}/SKILL.md",agents)
    def test_blank_data(self):
        p=blank()
        self.assertEqual(p["targets"]["industries"],[])
        self.assertEqual(p["targets"]["locations"],[])
        self.assertEqual(p["targets"]["roles"],[])
        self.assertIsNone(p["preferences"]["salary"]["min"])
        self.assertEqual(p["background"]["experience"],[])
        self.assertEqual(validator.validate(p),[])
    def test_privacy_files(self):
        ignore=(ROOT/".gitignore").read_text()
        self.assertIn("private/",ignore);self.assertIn("resumes/",ignore)
        self.assertFalse((ROOT/"private").exists())

class Profiles(unittest.TestCase):
    def test_fictional_industries(self):
        for name in ("museum","software","manufacturing"):
            p=read(f"examples/fictional-{name}.json")
            self.assertTrue(p["profile_label"].startswith("Fictional"))
            self.assertEqual(validator.validate(p),[])
    def test_custom_industry(self):
        p=blank();p["targets"]["industries"]=["Unlisted artisan industry"];self.assertEqual(validator.validate(p),[])
    def test_invalid_salary_range(self):
        p=blank();p["preferences"]["salary"].update(min=100,max=10)
        self.assertTrue(validator.validate(p))
    def test_hard_salary_needs_basis(self):
        p=blank();p["preferences"]["salary"].update(min=10,minimum_is_hard=True)
        self.assertTrue(validator.validate(p))
    def test_partial_salary_preference(self):
        p=blank();p["preferences"]["salary"]["min"]=10
        self.assertEqual(validator.validate(p),[])
    def test_zero_learning_time(self):
        p=blank();p["learning"]["weekly_hours"]=0
        self.assertEqual(validator.validate(p),[])
    def test_invalid_negative_hours(self):
        p=blank();p["learning"]["weekly_hours"]=-1
        self.assertTrue(validator.validate(p))
    def test_custom_preference_weight(self):
        p=blank();p["preferences"]["custom"]=[{"id":"custom_weekends","label":"Weekends","value":"prefer free weekends","importance":"preferred"}]
        p["scoring"]["preference_weights"]["custom_weekends"]=23
        self.assertEqual(validator.validate(p),[])
        p["preferences"]["custom"][0]["importance"]="required"
        self.assertTrue(validator.validate(p))
    def test_zero_weight_total(self):
        p=blank();p["scoring"]["fit_weights"]={k:0 for k in p["scoring"]["fit_weights"]}
        self.assertTrue(validator.validate(p))
    def test_disabled_modules(self):
        p=blank();p["enabled_modules"]=[]
        self.assertEqual(validator.validate(p),[])
    def test_unknown_module(self):
        p=blank();p["enabled_modules"].append("bogus")
        self.assertTrue(validator.validate(p))
    def test_bad_evidence_ref(self):
        p=blank();p["background"]["skills"]=[{"id":"a","name":"Skill","level":"L1","evidence_status":"self_assessed","evidence_ids":["missing"]}]
        self.assertTrue(validator.validate(p))
    def test_budget_currency(self):
        p=blank();p["learning"]["budget"]=10
        self.assertTrue(validator.validate(p))
    def test_unknown_field(self):
        p=blank();p["secret"]="not permitted"
        self.assertTrue(validator.validate(p))
    def test_nonfinite(self):
        p=blank();p["learning"]["weekly_hours"]=float("nan")
        self.assertTrue(validator.validate(p))

class Scores(unittest.TestCase):
    def test_both_perfect(self):
        r=scorer.evaluate(score_case());self.assertEqual(r["ability"]["lower"],100);self.assertEqual(r["preference"]["lower"],100)
    def test_gate_overrides(self):
        x=score_case();x["gates"]=[{"id":"G1","status":"unmet","evidence":"Fictional"}]
        self.assertEqual(scorer.evaluate(x)["recommendation"],"blocked")
    def test_unknown_gate(self):
        x=score_case();x["gates"]=[{"id":"G1","status":"unknown","evidence":"Fictional"}]
        self.assertEqual(scorer.evaluate(x)["recommendation"],"clarify_first")
    def test_incomplete(self):
        x=score_case();x["jd_complete"]=False
        self.assertEqual(scorer.evaluate(x)["recommendation"],"clarify_first")
    def test_axis_independence(self):
        x=score_case();x["axes"]["ability"]["ratings"]["a"]["rating"]=0
        r=scorer.evaluate(x);self.assertEqual(r["ability"]["lower"],80);self.assertEqual(r["preference"]["lower"],100)
    def test_uncertainty(self):
        x=score_case();x["axes"]["preference"]["ratings"]["b"]["rating"]=None
        r=scorer.evaluate(x);self.assertEqual(r["preference"],{"lower":20,"upper":100,"known_coverage":20})
    def test_weight_normalization(self):
        x=score_case();x["axes"]["ability"]["weights"]={"a":1,"b":3};x["axes"]["ability"]["ratings"]["b"]["rating"]=0
        self.assertEqual(scorer.evaluate(x)["ability"]["lower"],25)
    def test_zero_factor(self):
        x=score_case();x["axes"]["preference"]["weights"]={"a":100,"b":0};x["axes"]["preference"]["ratings"]["b"]["rating"]=None
        self.assertEqual(scorer.evaluate(x)["preference"]["lower"],100)
    def test_zero_total(self):
        x=score_case();x["axes"]["ability"]["weights"]={"a":0,"b":0}
        with self.assertRaises(ValueError):scorer.evaluate(x)
    def test_nonfinite(self):
        x=score_case();x["axes"]["ability"]["weights"]["a"]=math.nan
        with self.assertRaises(ValueError):scorer.evaluate(x)
    def test_bad_evidence(self):
        x=score_case();x["axes"]["ability"]["ratings"]["a"]["evidence"]=""
        with self.assertRaises(ValueError):scorer.evaluate(x)
    def test_unknown_ability_not_definitive(self):
        x=score_case();x["axes"]["ability"]["ratings"]["a"]["rating"]=None
        self.assertIsNone(scorer.evaluate(x)["advisory_ability_band"])
    def test_false_is_not_numeric_rating(self):
        x=score_case();x["axes"]["ability"]["ratings"]["a"]["rating"]=False
        with self.assertRaises(ValueError):scorer.evaluate(x)
    def test_illustrative_cli_input(self):
        r=scorer.evaluate(read("examples/fictional-score-input.json"))
        self.assertLess(r["ability"]["lower"],r["ability"]["upper"])
        self.assertLess(r["preference"]["lower"],r["preference"]["upper"])

if __name__=="__main__":unittest.main()
