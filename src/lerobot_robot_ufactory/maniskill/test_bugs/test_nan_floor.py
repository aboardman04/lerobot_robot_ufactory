import torch
x = torch.tensor(float('nan'), device='cuda')
y = torch.floor(x).long()
print("NaN as long:", y.item())
