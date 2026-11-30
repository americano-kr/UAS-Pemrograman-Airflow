# Modul simulasi skenario kegagalan (seperti bad_data) untuk pengujian pipeline

def corrupt_payload(payload):
    """Merusak struktur atau nilai data payload untuk menguji validasi/kualitas data."""
    if isinstance(payload, dict):
        corrupted = dict(payload)
        corrupted["corrupted"] = True
        if "hourly" in corrupted and isinstance(corrupted["hourly"], dict):
            hourly = dict(corrupted["hourly"])
            for key, values in hourly.items():
                if isinstance(values, list) and values:
                    hourly[key] = [None] * len(values)
            corrupted["hourly"] = hourly
        return corrupted
    return None

def maybe_fail(scenario, stage):
    """Simulasi kegagalan tahapan jika skenario memicu kegagalan pada stage tertentu."""
    return False
