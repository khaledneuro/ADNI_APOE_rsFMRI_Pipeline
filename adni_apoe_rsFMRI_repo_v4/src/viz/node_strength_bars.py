# MIT License
# Copyright (c) 2025 khaled_gad
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to do so, subject to the
# following conditions: The above copyright notice and this permission notice
# shall be included in all copies or substantial portions of the Software.
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.

import numpy as np, matplotlib.pyplot as plt
def node_strength_bars(labels, strengths, top_k=30, out_png="fig_node_strength_bars.png"):
    strengths = np.asarray(strengths); idx = np.argsort(-np.abs(strengths))[:top_k]
    s = strengths[idx]; labs = [labels[i] for i in idx]; y = np.arange(len(idx))
    plt.figure(figsize=(8,6)); plt.barh(y, s); plt.yticks(y, labs); plt.xlabel("Node strength (|sum of weights|)")
    plt.gca().invert_yaxis(); plt.tight_layout(); plt.savefig(out_png, dpi=300); plt.close()
