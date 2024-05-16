
import matplotlib.pyplot as plt
import numpy as np

species = ("Query by Keyword", "Query by Example")
penguin_means = {
    'SRD+PD': (1, 1),
    'Feature Extraction': (0.24, 0.4),
    'FE+SRD+PD': (0.387, 0.647),

}

x = np.arange(len(species))  # the label locations
width = 0.25  # the width of the bars
multiplier = 0

fig, ax = plt.subplots(layout='constrained')

for attribute, measurement in penguin_means.items():
    offset = width * multiplier
    rects = ax.bar(x + offset, measurement, width, label=attribute)
    ax.bar_label(rects, padding=3)
    multiplier += 1

# Add some text for labels, title and custom x-axis tick labels, etc.
ax.set_ylabel('F1 Score')
ax.set_title('Comparison of F1 score by method')
ax.set_xticks(x + width, species)
ax.legend(loc='lower left', ncols=3)
ax.set_ylim(0, 1.1)

#save to user home /tmp directory
plt.savefig('/Users/breucking/tmp/comparison.png')
plt.show()
