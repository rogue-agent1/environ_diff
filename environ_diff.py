#!/usr/bin/env python3
"""environ_diff - Compare environment variables. Zero deps."""
import sys,os,json
def main():
    if sys.argv[1:] and sys.argv[1]=='snap':
        fn=sys.argv[2] if len(sys.argv)>2 else 'env.snap'
        json.dump(dict(os.environ),open(fn,'w'),indent=2)
        print(f'Saved {len(os.environ)} vars to {fn}')
    elif sys.argv[1:] and sys.argv[1]=='diff':
        fn=sys.argv[2] if len(sys.argv)>2 else 'env.snap'
        old=json.load(open(fn));new=dict(os.environ)
        for k in sorted(set(list(old)+list(new))):
            if k not in old:print(f'+ {k}={new[k]}')
            elif k not in new:print(f'- {k}={old[k]}')
            elif old[k]!=new[k]:print(f'~ {k}: {old[k][:40]} → {new[k][:40]}')
    else:print('Usage: environ_diff.py <snap|diff> [file]')
if __name__=='__main__':main()
