import torch
import torch.nn as nn
from tensordict.nn import CudaGraphModule

class Model(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc = nn.Linear(10, 10)
    def forward(self, x):
        return self.fc(x)

model = Model().cuda()
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)

def update(x):
    optimizer.zero_grad()
    loss = model(x).sum()
    loss.backward()
    torch.nn.utils.clip_grad_norm_(optimizer.param_groups[0]['params'], 1.0)
    optimizer.step()
    return loss

update_c = torch.compile(update)
update_cg = CudaGraphModule(update_c)

x = torch.randn(10, 10).cuda()
update_cg(x)
print("Success")
