import os,re
i,=os.listdir('/input')
open(f'/output/{i[:-2]}out','w').write(str(sum(map(int,re.findall('took=(\d+)ms',open('/input/'+i).read())))))