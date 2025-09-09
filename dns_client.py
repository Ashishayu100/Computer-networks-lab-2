# dns_client.py
import dns.resolver

def main():
    domain = "example.com"

    try:
        # A record
        print("\n--- A Record ---")
        for rdata in dns.resolver.resolve(domain, "A"):
            print("IP Address:", rdata.to_text())

        # MX record
        print("\n--- MX Record ---")
        for rdata in dns.resolver.resolve(domain, "MX"):
            print("Mail server:", rdata.to_text())

        # CNAME record
        print("\n--- CNAME Record ---")
        try:
            for rdata in dns.resolver.resolve(domain, "CNAME"):
                print("CNAME:", rdata.to_text())
        except Exception:
            print("No CNAME record found.")

        # Log results
        with open("dns_log.txt", "w") as f:
            f.write("DNS results for " + domain + "\n")
            f.write("A records:\n")
            for rdata in dns.resolver.resolve(domain, "A"):
                f.write(rdata.to_text() + "\n")
    except Exception as e:
        print("DNS Error:", e)

if __name__ == "__main__":
    main()
