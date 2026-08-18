def lum(h):
    x=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    x=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in x]
    return .2126*x[0]+.7152*x[1]+.0722*x[2]
def ratio(a,b):
    A,B=sorted([lum(a),lum(b)], reverse=True); return (A+.05)/(B+.05)
checks=[('#ffffff','#041e42',4.5),('#ffffff','#002058',4.5),('#ffffff','#007680',4.5),('#1d2a35','#ffffff',4.5),('#5b6770','#ffffff',4.5)]
for fg,bg,need in checks:
    r=ratio(fg,bg); assert r>=need,(fg,bg,r)
print('contrast checks passed')
