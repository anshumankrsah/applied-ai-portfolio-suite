import unittest
from unittest.mock import patch
from fastapi.testclient import TestClient
from app.main import app
from app.services.document import chunk_text, extract
from app.services.recruitment import analyze

class SuiteTest(unittest.TestCase):
    def setUp(self):
        self.client=TestClient(app)
    def test_health_and_pages(self):
        self.assertTrue(self.client.get("/api/health").json()["ok"])
        for route in ["/","/knowbase","/agentflow","/hirelens","/static/style.css","/static/app.js"]:
            self.assertEqual(self.client.get(route).status_code,200)
    def test_ingestion(self):
        r=self.client.post("/api/extract",files={"file":("policy.txt",b"Refunds within fourteen days.","text/plain")})
        self.assertEqual(r.status_code,200)
        self.assertIn("Refunds",r.json()["text"])
    def test_reject_unsupported(self):
        r=self.client.post("/api/extract",files={"file":("app.exe",b"bad")})
        self.assertEqual(r.status_code,422)
    def test_chunk_overlap(self):
        text=" ".join(str(x) for x in range(200))
        parts=chunk_text("file",text)
        self.assertEqual(len(parts),2)
        self.assertTrue(parts[1].text.startswith("120 "))
    def test_rag_citation(self):
        result=self.client.post("/api/rag",json={"documents":[{"name":"Policy","text":"Refunds are available within 14 days. Bring your invoice."},{"name":"Unrelated","text":"Our office has green plants."}],"question":"When are refunds available?"}).json()
        self.assertEqual(result["citations"][0]["source"],"Policy")
        self.assertIn("14 days",result["answer"])
    def test_rag_no_evidence(self):
        result=self.client.post("/api/rag",json={"documents":[{"name":"Policy","text":"Office is open Monday."}],"question":"Where is Jupiter?"}).json()
        self.assertEqual(result["citations"],[])
        self.assertIn("could not find",result["answer"])
    def test_agents(self):
        r=self.client.post("/api/agents",json={"task":"Plan a pilot","notes":"The pilot begins with ten volunteers."})
        self.assertEqual(r.status_code,200)
        self.assertEqual([s["role"] for s in r.json()["stages"]],["Planner","Researcher","Executor","Reviewer"])
        self.assertIn("ten volunteers",r.json()["result"])
    def test_hire_match_and_gap(self):
        r=self.client.post("/api/hire",json={"resume":"Built Python apps with RAG and Git.","jd":"Require Python, Docker and RAG."})
        self.assertEqual(r.status_code,200)
        self.assertEqual(r.json()["score"],67)
        self.assertEqual(r.json()["missing"],["Docker"])
    def test_java_not_javascript(self):
        self.assertEqual(analyze("JavaScript developer","Java engineer required")["score"],0)
    def test_no_taxonomy(self):
        self.assertIsNone(analyze("Worked as a volunteer","Obscure unlisted requirement")["score"])
    @patch("app.services.rag.complete",return_value="Refunds within 14 days [1].")
    def test_optional_rag_generation(self, mock):
        r=self.client.post("/api/rag",json={"documents":[{"name":"Policy","text":"Refunds are available within 14 days."}],"question":"Refunds?","mode":"mistral"})
        self.assertEqual(r.status_code,200)
        mock.assert_called_once()
        self.assertIn("[1]",r.json()["answer"])
    def test_validate_inputs(self):
        self.assertEqual(self.client.post("/api/rag",json={"documents":[],"question":"test"}).status_code,422)

if __name__=="__main__":
    unittest.main()
