import torch
import torch.nn.functional as F

def get_action(mean, log_std, action_scale):
    std = log_std.exp()
    normal = torch.distributions.Normal(mean, std)
    x_t = normal.rsample()
    y_t = torch.tanh(x_t)
    action = y_t * action_scale
    log_prob = normal.log_prob(x_t)
    log_prob -= torch.log(action_scale * (1 - y_t.pow(2)) + 1e-6)
    return log_prob.sum(-1, keepdim=True)

with torch.amp.autocast('cuda', dtype=torch.bfloat16):
    mean = torch.tensor([[10.0, -10.0]], device='cuda')
    log_std = torch.tensor([[-5.0, -5.0]], device='cuda')
    action_scale = torch.tensor([[1.0, 1.0]], device='cuda')
    log_prob = get_action(mean, log_std, action_scale)
    print(log_prob)
