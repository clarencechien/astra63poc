import random
sequences=[(2,3,1,2),(4,1,2,3),(1,3,3,4),(3,2,4,1),(2,4,2,3)]
rng=random.Random(1433)
length=288
clips=[]
pulses=[[0,1,3,6,9,11,12,12,11,9,7,4,2,1,0],[0,1,4,7,10,12,12,11,9,6,3,1,0],[0,1,2,4,7,10,12,12,11,8,5,3,1,0]]
for ic,counts in enumerate(sequences):
 track=[0]*length
 for g,count in enumerate(counts):
  intervals=[rng.choice([14,15,16]) for i in range(count-1)]
  contact=72*g+35-sum(intervals)//2+rng.randint(-2,2)
  for n in range(count):
   pulse=rng.choice(pulses)
   st=contact-pulse.index(12)
   for j,t in enumerate(pulse):track[st+j]=max(track[st+j],t)
   if n!=count-1:contact+=intervals[n]
 clips.append(track)
