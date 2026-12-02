import dns.resolver

def get_dns(domain):
    resolver = dns.resolver.Resolver()
    resolver.nameservers = ["1.1.1.1", "8.8.8.8"]
    resolver.lifetime = 10

    record_types = ["A", "MX", "NS", "TXT"]
    results = {} 

    for record_type in record_types: # for loop for each record from answers wrapped in results
        try:
            answers = resolver.resolve(domain, record_type) 
            results[record_type] = [record.to_text() for record in answers] 

        except Exception:
            results[record_type] = []
    
    try:
        answers = resolver.resolve("_dmarc." + domain, "TXT")
        results["DMARC"] = [record.to_text() for record in answers]
    except Exception:
        results["DMARC"] = []

    return results

if __name__ == "__main__": #only runs when the file is explicitly runned so that it doesnt automatically run when the website loads
    
    print(get_dns("tafensw.edu.au"))
