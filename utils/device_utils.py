from user_agents import parse
import hashlib

def fingerprint_from_request(request):
    ua = request.headers.get('User-Agent','')
    ip = request.remote_addr or ''
    parsed = parse(ua)
    fp_src = f"{ip}|{parsed.browser.family}|{parsed.os.family}|{parsed.device.family}"
    return hashlib.sha256(fp_src.encode()).hexdigest()
