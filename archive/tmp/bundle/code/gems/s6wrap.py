import soldier6
def unit(t=None, blink=False, body=True, **kw):
    u = soldier6.unit(t=t or 0.0, pose={'eyes': 'closed'} if blink else None, **kw)
    return u.crop((250, 0, 762, 512))
