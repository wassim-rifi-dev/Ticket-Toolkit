import json
from dataclasses import dataclass

from tickets.service import run

@dataclass
class FakeAnalysis:
    ticket_id: str
    category: str = "OTHER"
    priority: str = "LOW"

class FakeClassifier:

    def classify(self, text: str, ticket_id: str):
        return FakeAnalysis(
            ticket_id=ticket_id
        )

def test_run_writes_two_files(tmp_path):

    csv_path = tmp_path / "tickets.csv"
    out_dir = tmp_path / "out"

    csv_path.write_text(
        "id,text\n"
        "T-001,Problème paiement\n"
        "T-002,Erreur connexion\n",
        encoding="utf-8"
    )

    classifier = FakeClassifier()

    run(csv_path, out_dir, classifier)

    assert (out_dir / "results.jsonl").exists()
    assert (out_dir / "report.json").exists()

def test_run_continues_with_invalid_line(tmp_path):

    csv_path = tmp_path / "tickets.csv"
    out_dir = tmp_path / "out"

    csv_path.write_text(
        "id,text\n"
        "T-001,Problème paiement\n"
        "T-002,\n"
        "T-003,Erreur connexion\n",
        encoding="utf-8"
    )

    classifier = FakeClassifier()

    run(csv_path, out_dir, classifier)

    assert (out_dir / "results.jsonl").exists()
    assert (out_dir / "report.json").exists()

    with open(out_dir / "results.jsonl", encoding="utf-8") as f:
        analyses = [json.loads(line) for line in f if line.strip()]

    assert len(analyses) == 2

    with open(out_dir / "report.json", encoding="utf-8") as f:
        report = json.load(f)

    assert report["invalid"] == 1
