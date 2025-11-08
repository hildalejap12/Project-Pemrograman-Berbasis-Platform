from django import template

register = template.Library()

@register.filter(name='rupiah')
def format_rupiah(value):
    try:
        value = float(value)
        return "Rp{:,.0f}".format(value).replace(",", ".")
    except:
        return value
