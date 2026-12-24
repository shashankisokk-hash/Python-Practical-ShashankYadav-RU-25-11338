# Name: Shashank Yadav
# Roll Number: RU-25-11338
# Unit: 2
# Question: 2.3

import math
class NegativeSqrtError(Exception): pass
history=[]
while True:
    op=input("+ - * / pow sqrt log sin cos tan history exit: ")
    if op=='exit': break
    if op=='history':
        print(history); continue
    status='Failed'
    try:
        a=float(input("Number: "))
        if op in ('+','-','*','/','pow'):
            b=float(input("Second number: "))
            funcs={'+':lambda:a+b,'-':lambda:a-b,'*':lambda:a*b,'/':lambda:a/b,'pow':lambda:math.pow(a,b)}
            result=funcs[op]()
        elif op=='sqrt':
            if a<0: raise NegativeSqrtError('Negative square root')
            result=math.sqrt(a)
        elif op in ('log','sin','cos','tan'): result=getattr(math,op)(a)
        else: raise ValueError('Unknown operation')
    except (ValueError,ZeroDivisionError,OverflowError,NegativeSqrtError) as e: print(e)
    else:
        history.append({'operation':op,'result':result}); print(result); status='Success'
    finally: print('Audit:',status)
