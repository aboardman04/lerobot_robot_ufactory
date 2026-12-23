import torch
x = torch.tensor(1e-6, dtype=torch.bfloat16)
print(f"1e-6 in bf16: {x.item()}")
print(f"1e-6 + 0.0 in bf16: {(torch.tensor(0.0, dtype=torch.bfloat16) + x).item()}")
y = torch.tensor(1.0, dtype=torch.bfloat16)
print(f"1.0 - y.pow(2) in bf16: {(1.0 - y.pow(2)).item()}")
