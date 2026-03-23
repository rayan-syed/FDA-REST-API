import requests

BASE_URL = "https://api.fda.gov/drug/event.json"
API_BASE = "http://127.0.0.1:8000"


def pretty_print_reports(results, account_id=None):
    for report in results:
        report_id = report.get("safetyreportid", "N/A")
        receivedate = report.get("receivedate", "N/A")

        if account_id:
            note_text = f"Report {report_id}, date {receivedate}"
            save_note(account_id, note_text)

        reactions = []
        drugs = []

        for patient in [report.get("patient", {})]:
            for reaction in patient.get("reaction", []):
                term = reaction.get("reactionmeddrapt")
                if term:
                    reactions.append(term)

            for drug in patient.get("drug", []):
                medicinal_product = drug.get("medicinalproduct")
                if medicinal_product:
                    drugs.append(medicinal_product)

        print("report id:", report_id)
        print("received date:", receivedate)
        print("reactions:", reactions[:3])
        print("drugs:", drugs[:3])


def create_user():
    r = requests.post(f"{API_BASE}/accounts", json={"username": "fda_user"})
    if r.status_code == 200:
        return r.json()["id"]
    if r.status_code == 409:
        return 1  # assumption that first user exists alraeyd
    return None


def save_note(account_id, text):
    requests.post(
        f"{API_BASE}/accounts/{account_id}/notes",
        json={"text": text}
    )


def main():
    account_id = create_user()

    print("\n1. basic request")
    r = requests.get(BASE_URL, params={"limit": 2})
    print("status code:", r.status_code)
    data = r.json()
    print("keys:", data.keys())

    print("\n2. request with search query params")
    r = requests.get(
        BASE_URL,
        params={
            "search": "patient.reaction.reactionmeddrapt:headache",
            "limit": 2
        }
    )
    print("status code:", r.status_code)
    data = r.json()
    results = data.get("results", [])
    print("number of results returned:", len(results))
    pretty_print_reports(results)

    print("\n3. pagination with skip (saving notes)")
    r = requests.get(
        BASE_URL,
        params={
            "search": "patient.reaction.reactionmeddrapt:headache",
            "limit": 2,
            "skip": 2
        }
    )
    print("status code:", r.status_code)
    data = r.json()
    results = data.get("results", [])
    print("number of paginated results returned:", len(results))
    pretty_print_reports(results, account_id)

    print("\n4. empty results example")
    r = requests.get(
        BASE_URL,
        params={
            "search": "patient.reaction.reactionmeddrapt:thisshouldnotexist12345",
            "limit": 2})
    print("status code:", r.status_code)
    data = r.json()
    print(data)


if __name__ == "__main__":
    main()
