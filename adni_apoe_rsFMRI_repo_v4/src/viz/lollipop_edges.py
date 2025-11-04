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
def lollipop_edges(edge_labels, values, top_k=30, out_png="fig_lollipop_edges.png"):
    values = np.asarray(values); idx = np.argsort(-np.abs(values))[:top_k]; x = np.arange(len(idx)); v = values[idx]
    labs = [edge_labels[i] for i in idx]; plt.figure(figsize=(10,6))
    for i, val in enumerate(v): plt.plot([i,i], [0,val]); plt.scatter([i],[val])
    plt.xticks(x, labs, rotation=90); plt.ylabel("Effect size (beta or t)"); plt.tight_layout(); plt.savefig(out_png, dpi=300); plt.close()
