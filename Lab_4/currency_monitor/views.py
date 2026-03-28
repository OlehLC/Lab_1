from django.shortcuts import render, Http404

CURRENCY_DATA = [
    {'code': 'USD', 'name': 'US Dollar', 'rate': 38.50, 'symbol': '$', 'type': 'Fiat'},
    {'code': 'EUR', 'name': 'Euro', 'rate': 41.20, 'symbol': '€', 'type': 'Fiat'},
    {'code': 'USDT', 'name': 'Tether', 'rate': 38.65, 'symbol': '₮', 'type': 'Crypto'},
    {'code': 'BTC', 'name': 'Bitcoin', 'rate': 2650000.00, 'symbol': '₿', 'type': 'Crypto'},
]

def currency_list(request):
    return render(request, 'currency_monitor/list.html', {'currencies': CURRENCY_DATA})

def currency_detail(request, code):
    currency = next((item for item in CURRENCY_DATA if item['code'] == code.upper()), None)
    if not currency:
        raise Http404("Currency not found")
    return render(request, 'currency_monitor/detail.html', {'currency': currency})