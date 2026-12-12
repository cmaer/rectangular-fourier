from judge import check
import json
def read(name):
    with open(name+'.json') as f:return json.load(f)
def run():
    assert check(read('equality'))['sign']=='equal'
    assert check(read('proposal'))['sign']=='positive'
    sq=check(read('square'),True)
    assert sq['sign']=='negative' and not sq['refutes']
    for q in (read('square'),dict(read('proposal'),p=69),dict(read('proposal'),A=[0,0,1,2]),dict(read('proposal'),j=5),dict(read('proposal'),A=[-1,0,1,3])):
        try:check(q)
        except ValueError:continue
        raise RuntimeError(q)
    for s in [0,3,46]:
        for j in (2,3,4):
            assert check(dict(read('proposal'),B=[0,6,31,42,35] if s==0 else [0,6,31,42,s],j=j))['sign']=='positive'
    print('PASS. Positive, tie, square negative, malformed proposals and extensions.')
if __name__=='__main__':run()
