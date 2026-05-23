t={"apple":100,"banana":40,"cherry":150}
k=dict(filter(lambda x:x[1] > 50,t.items()))
print(k)