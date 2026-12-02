import dns.resolver

def get_dns(domain):
    resolver = dns.resolver.Resolver()
    resolver.nameservers = ["1.1.1.1", "8.8.8.8"]
    resolver.lifetime = 10

    record_types = ["A", "MX", "NS", "TXT"]

    for record_type in record_types:
        print("---", record_type, "---")
        try:
            answers = resolver.resolve(domain, record_type)
            for record in answers:
                print(record.to_text())
        except Exception as error:
            print("Could not get", record_type, "records:", error)

get_dns("tafensw.edu.au")