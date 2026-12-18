import json

# Legacy system data format
legacy_system_payload = {
    "musteri_adi": "Ahmet Yilmaz",
    "tel_no": "+905551234567",
    "toplam_tutar": 1250.50
}

# Modern CRM system data mapping function
def map_legacy_to_modern(legacy_data):
    """
    Demonstrates data mapping (veri eşleme) by bridging different schemas.
    Translates Turkish legacy field names and formats to international standards.
    """
    modern_data = {
        # Field name mapping: musteri_adi -> customer_full_name
        "customer_full_name": legacy_data.get("musteri_adi"),
        
        # Field name mapping: tel_no -> phone_number
        "phone_number": legacy_data.get("tel_no"),
        
        # Type conversion and field renaming: toplam_tutar -> total_amount
        "total_amount": float(legacy_data.get("toplam_tutar", 0.0)),
        
        # Enriched/Derived field during mapping
        "currency": "TRY"
    }
    return modern_data

if __name__ == "__main__":
    print("--- Legacy System Payload (Input) ---")
    print(json.dumps(legacy_system_payload, indent=4, ensure_ascii=False))
    
    # Execute the data mapping process
    mapped_payload = map_legacy_to_modern(legacy_system_payload)
    
    print("\n--- Modern CRM System Payload (Mapped Output) ---")
    print(json.dumps(mapped_payload, indent=4, ensure_ascii=False))
