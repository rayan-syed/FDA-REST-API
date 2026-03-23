import requests

BASE_URL = "https://api.fda.gov/drug/event.json"


def pretty_print_reports(results):
    for report in results:
        report_id = report.get("safetyreportid", "N/A")
        receivedate = report.get("receivedate", "N/A")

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
        print("-" * 40)


def main():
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

    print("\n3. pagination with skip")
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
    pretty_print_reports(results)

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
