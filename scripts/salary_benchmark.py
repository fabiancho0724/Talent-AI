import os

def get_salary_benchmark(role_title, location="Colombia"):
    role_lower = role_title.lower()
    
    # Defaults in COP (Colombian Pesos) monthly
    benchmarks = {
      "sst_analista": {"min": 2500000, "median": 3500000, "max": 4500000, "currency": "COP"},
      "sst_coordinador": {"min": 4000000, "median": 5000000, "max": 6500000, "currency": "COP"},
      "sst_jefe": {"min": 6500000, "median": 9000000, "max": 13000000, "currency": "COP"},
      
      "hr_analista": {"min": 3000000, "median": 4200000, "max": 5500000, "currency": "COP"},
      "hr_hrbp": {"min": 5500000, "median": 7500000, "max": 10000000, "currency": "COP"},
      "hr_jefe_director": {"min": 8500000, "median": 13000000, "max": 20000000, "currency": "COP"},
      
      "analytics_analista": {"min": 4000000, "median": 5500000, "max": 7500000, "currency": "COP"},
      "analytics_especialista": {"min": 6000000, "median": 8500000, "max": 12000000, "currency": "COP"},
      "analytics_lider": {"min": 10000000, "median": 15000000, "max": 22000000, "currency": "COP"}
    }
    
    # Classify role
    key = "hr_analista"
    if "sst" in role_lower or "seguridad" in role_lower:
        if "jefe" in role_lower or "director" in role_lower or "gerente" in role_lower:
            key = "sst_jefe"
        elif "coordinador" in role_lower or "lider" in role_lower:
            key = "sst_coordinador"
        else:
            key = "sst_analista"
    elif "analytics" in role_lower or "bi" in role_lower or "data" in role_lower or "reporting" in role_lower:
        if "lider" in role_lower or "head" in role_lower or "gerente" in role_lower:
            key = "analytics_lider"
        elif "especialista" in role_lower or "senior" in role_lower:
            key = "analytics_especialista"
        else:
            key = "analytics_analista"
    else: # HR generic
        if "bp" in role_lower or "partner" in role_lower or "desarrollo" in role_lower:
            key = "hr_hrbp"
        elif "jefe" in role_lower or "director" in role_lower or "gerente" in role_lower:
            key = "hr_jefe_director"
        else:
            key = "hr_analista"
            
    res = benchmarks.get(key).copy()
    
    # Convert to USD if international or remote
    if "remoto" in location.lower() or "internacional" in location.lower() or "usd" in location.lower():
        # Conversion rate 1 USD = 4100 COP roughly
        rate = 4100
        res["min"] = round(res["min"] / rate)
        res["median"] = round(res["median"] / rate)
        res["max"] = round(res["max"] / rate)
        res["currency"] = "USD"
        
    return res

if __name__ == "__main__":
    import sys
    role = sys.argv[1] if len(sys.argv) > 1 else "Coordinador SST"
    loc = sys.argv[2] if len(sys.argv) > 2 else "Colombia"
    bench = get_salary_benchmark(role, loc)
    print(f"Benchmark for '{role}' in '{loc}':")
    print(f"  Min: {bench['min']} {bench['currency']}")
    print(f"  Median: {bench['median']} {bench['currency']}")
    print(f"  Max: {bench['max']} {bench['currency']}")
