from pathlib import Path
import subprocess as sp, csv, io, collections, sys
exe=sys.argv[1]
print('rules,seed,trial,row,expected_columns,split_columns')
stats=collections.Counter()
for seed in range(1,21):
 for version in ('v1','v2'):
  cmd=[exe,'fuzz','-f',version+'.fan','--random-seed',str(seed),'--validate','-n','4','--stop-after-seconds','3']
  data=sp.run(cmd, check=True, stdout=sp.PIPE, encoding='utf8').stdout.splitlines()
  assert len(data)==4
  errors=0
  for i,line in enumerate(data):
   correct=next(csv.reader([line]))
   assert len(correct)==2
   pieces=line.split(',')
   csv.writer(sys.stdout,lineterminator='\n').writerow([version,seed,i+1,line,len(correct),len(pieces)])
   errors+=int(len(pieces)!=len(correct))
  stats[version,errors]+=1
print(stats,file=sys.stderr)
