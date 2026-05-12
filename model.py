import torch
import torch.nn as nn

class NetReLU1(nn.Module):
	def __init__(self):
		super(Net1, self).__init__()
		self.layer1 = nn.Linear(1, 4)
		self.layer2 = nn.Linear(4, 1)
	def forward(self, x):
		x = torch.ReLU(self.layer1(x))
		x = self.layer2(x)
		return x
