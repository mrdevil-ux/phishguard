from detector import check_phishing

print("=== PhishGuard CLI Test ===")

while True:
    url = input("Enter URL (or type exit): ")
    if url.lower() == "exit":
        break

    result, reasons = check_phishing(url)

    print("\nResult:", result)
    if reasons:
        print("Reasons:")
        for r in reasons:
            print("-", r)
    print("-" * 30)
