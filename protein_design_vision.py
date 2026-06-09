import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# Create figure and axis
fig, ax = plt.subplots(1, 1, figsize=(14, 10))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')

# Title
ax.text(5, 9.5, 'Design-to-Deploy Protein Platform', 
        fontsize=20, fontweight='bold', ha='center')
ax.text(5, 9.1, 'Creating reversible molecular recognition elements with integrated readouts', 
        fontsize=12, ha='center', style='italic', color='gray')

# Color scheme
color_design = '#3498db'      # blue
color_deploy = '#e74c3c'      # red
color_platform = '#2ecc71'    # green
color_advantage = '#f39c12'   # orange
color_partnership = '#9b59b6' # purple

# LEFT SIDE: DESIGN INPUTS
# De novo Protein Design box
design_box = FancyBboxPatch((0.2, 7.5), 2.2, 1.2, 
                            boxstyle="round,pad=0.1", 
                            edgecolor=color_design, facecolor=color_design, 
                            alpha=0.3, linewidth=2)
ax.add_patch(design_box)
ax.text(1.3, 8.4, 'De Novo Protein', fontsize=11, fontweight='bold', ha='center')
ax.text(1.3, 7.95, 'Design', fontsize=11, fontweight='bold', ha='center')
ax.text(1.3, 7.65, '(Frontier Design)', fontsize=9, ha='center', style='italic')

# AI/ML Guided DBTL
dbtl_box = FancyBboxPatch((3.9, 7.5), 2.2, 1.2, 
                          boxstyle="round,pad=0.1", 
                          edgecolor=color_design, facecolor=color_design, 
                          alpha=0.3, linewidth=2)
ax.add_patch(dbtl_box)
ax.text(5, 8.4, 'AI/ML Guided', fontsize=11, fontweight='bold', ha='center')
ax.text(5, 7.95, 'DBTL', fontsize=11, fontweight='bold', ha='center')
ax.text(5, 7.65, '(Advanced Computing)', fontsize=9, ha='center', style='italic')

# Reversible Molecular Recognition
mrec_box = FancyBboxPatch((7.6, 7.5), 2.2, 1.2, 
                          boxstyle="round,pad=0.1", 
                          edgecolor=color_design, facecolor=color_design, 
                          alpha=0.3, linewidth=2)
ax.add_patch(mrec_box)
ax.text(8.7, 8.4, 'Reversible', fontsize=11, fontweight='bold', ha='center')
ax.text(8.7, 7.95, 'Molecular', fontsize=11, fontweight='bold', ha='center')
ax.text(8.7, 7.65, 'Recognition (MREs)', fontsize=9, ha='center', style='italic')

# CENTRAL PLATFORM
platform_box = FancyBboxPatch((1, 5.2), 8, 1.8, 
                              boxstyle="round,pad=0.15", 
                              edgecolor=color_platform, facecolor=color_platform, 
                              alpha=0.2, linewidth=3)
ax.add_patch(platform_box)
ax.text(5, 6.7, 'Design-to-Deploy Protein Platform', 
        fontsize=13, fontweight='bold', ha='center', color=color_platform)
ax.text(5, 6.25, 'Integrated molecular design, synthesis, validation & deployment', 
        fontsize=10, ha='center')
ax.text(5, 5.7, 'Autonomous foundry with DBTL closed-loop optimization', 
        fontsize=10, ha='center')

# Arrows from inputs to platform
arrow1 = FancyArrowPatch((1.3, 7.5), (3, 7), arrowstyle='->', 
                        mutation_scale=20, linewidth=2, color=color_design)
ax.add_patch(arrow1)
arrow2 = FancyArrowPatch((5, 7.5), (5, 7), arrowstyle='->', 
                        mutation_scale=20, linewidth=2, color=color_design)
ax.add_patch(arrow2)
arrow3 = FancyArrowPatch((8.7, 7.5), (7, 7), arrowstyle='->', 
                        mutation_scale=20, linewidth=2, color=color_design)
ax.add_patch(arrow3)

# RIGHT SIDE: READOUT TECHNOLOGIES
# Optical Readout
optical_box = FancyBboxPatch((7.6, 3.5), 2.2, 1.2, 
                             boxstyle="round,pad=0.1", 
                             edgecolor=color_deploy, facecolor=color_deploy, 
                             alpha=0.3, linewidth=2)
ax.add_patch(optical_box)
ax.text(8.7, 4.4, 'Optical', fontsize=11, fontweight='bold', ha='center')
ax.text(8.7, 3.95, 'Readout', fontsize=11, fontweight='bold', ha='center')

# Electrochemical Readout
echem_box = FancyBboxPatch((5.3, 3.5), 2.2, 1.2, 
                           boxstyle="round,pad=0.1", 
                           edgecolor=color_deploy, facecolor=color_deploy, 
                           alpha=0.3, linewidth=2)
ax.add_patch(echem_box)
ax.text(6.4, 4.4, 'Electrochemical', fontsize=11, fontweight='bold', ha='center')
ax.text(6.4, 3.95, 'Readout', fontsize=11, fontweight='bold', ha='center')

# CMOS Readout
cmos_box = FancyBboxPatch((3.0, 3.5), 2.2, 1.2, 
                          boxstyle="round,pad=0.1", 
                          edgecolor=color_deploy, facecolor=color_deploy, 
                          alpha=0.3, linewidth=2)
ax.add_patch(cmos_box)
ax.text(4.1, 4.4, 'CMOS', fontsize=11, fontweight='bold', ha='center')
ax.text(4.1, 3.95, 'Compatible', fontsize=11, fontweight='bold', ha='center')

# Arrows from platform to readouts
arrow4 = FancyArrowPatch((7, 5.2), (4.1, 4.7), arrowstyle='->', 
                        mutation_scale=20, linewidth=2, color=color_deploy)
ax.add_patch(arrow4)
arrow5 = FancyArrowPatch((7, 5.2), (6.4, 4.7), arrowstyle='->', 
                        mutation_scale=20, linewidth=2, color=color_deploy)
ax.add_patch(arrow5)
arrow6 = FancyArrowPatch((7, 5.2), (8.7, 4.7), arrowstyle='->', 
                        mutation_scale=20, linewidth=2, color=color_deploy)
ax.add_patch(arrow6)

# BOTTOM: PNNL ADVANTAGES
advantages_y = 2.4
ax.text(5, 2.8, 'PNNL Comparative Advantages', fontsize=12, fontweight='bold', ha='center')

# Left advantage box
adv_left = FancyBboxPatch((0.2, 0.8), 4.5, 1.8, 
                          boxstyle="round,pad=0.1", 
                          edgecolor=color_advantage, facecolor=color_advantage, 
                          alpha=0.2, linewidth=2)
ax.add_patch(adv_left)
ax.text(0.4, 2.4, 'Deep Expertise:', fontsize=10, fontweight='bold')
ax.text(0.4, 2.05, '• Mass spectrometry', fontsize=9)
ax.text(0.4, 1.75, '• Surface/interfacial chemistry', fontsize=9)
ax.text(0.4, 1.45, '• Sensor engineering', fontsize=9)
ax.text(0.4, 1.15, '• Environmental systems', fontsize=9)

# Right advantage box
adv_right = FancyBboxPatch((5.3, 0.8), 4.5, 1.8, 
                           boxstyle="round,pad=0.1", 
                           edgecolor=color_advantage, facecolor=color_advantage, 
                           alpha=0.2, linewidth=2)
ax.add_patch(adv_right)
ax.text(5.5, 2.4, 'Adjacent Capabilities:', fontsize=10, fontweight='bold')
ax.text(5.5, 2.05, '• High-performance computing', fontsize=9)
ax.text(5.5, 1.75, '• AI/ML & automation', fontsize=9)
ax.text(5.5, 1.45, '• Advanced imaging', fontsize=9)
ax.text(5.5, 1.15, '• Mission-aligned biosecurity', fontsize=9)

# BOTTOM TEXT: Partnership with David Baker
ax.text(5, 0.3, '🤝 Frontier Design Ecosystem Partnership (David Baker)', 
        fontsize=10, fontweight='bold', ha='center', color=color_partnership)

# Save figure
plt.tight_layout()
plt.savefig('protein_design_vision.png', dpi=300, bbox_inches='tight', facecolor='white')
print("Figure saved as 'protein_design_vision.png'")
plt.show()
