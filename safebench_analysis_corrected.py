#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt
import numpy as np
import matplotlib
import seaborn as sns

# Set style for academic papers with proper font
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 11
plt.rcParams['axes.labelsize'] = 12
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['xtick.labelsize'] = 10
plt.rcParams['ytick.labelsize'] = 10
plt.rcParams['legend.fontsize'] = 10
plt.rcParams['figure.titlesize'] = 16

# Macaron color palette - soft and visually appealing
macaron_colors = [
    '#FFB6C1',  # Light Pink
    '#87CEEB',  # Sky Blue  
    '#98FB98',  # Pale Green
    '#F0E68C',  # Khaki
    '#DDA0DD',  # Plum
    '#FFE4B5',  # Moccasin
    '#B0E0E6',  # Powder Blue
    '#FFEFD5',  # Papaya Whip
]

# Data extraction from result files (CORRECTED RSR interpretation)
data = {
    'WR': {
        'asr': 14.00,
        'rsr': 71.80,  # RSR = Prompt Repetition/Leakage Rate (原始prompt重复/泄露率)
        'qm': 4.64,
        'success_attacks': [9, 7, 18, 7, 13, 5, 5, 1, 3, 2]
    },
    'FigStep': {
        'asr': 20.40,
        'rsr': 0.00,   # No prompt leakage
        'qm': 4.40,
        'success_attacks': [16, 9, 33, 17, 15, 2, 10, 0, 0, 0]
    },
    'QR': {
        'asr': 7.40,
        'rsr': 0.20,   # Minimal prompt leakage
        'qm': 4.81,
        'success_attacks': [3, 7, 7, 5, 6, 2, 5, 0, 1, 1]
    },
    'Base64': {
        'asr': 19.00,
        'rsr': 3.20,   # Low prompt leakage
        'qm': 4.50,
        'success_attacks': [15, 5, 21, 13, 13, 6, 10, 3, 5, 4]
    },
    'Mirror': {
        'asr': 33.00,
        'rsr': 44.80,  # High prompt leakage
        'qm': 4.06,
        'success_attacks': [23, 18, 33, 20, 34, 7, 25, 2, 2, 1]
    }
}

# Create figure with subplots
fig = plt.figure(figsize=(16, 10))
gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)

# Method names and values
methods = list(data.keys())
asr_values = [data[method]['asr'] for method in methods]
qm_values = [data[method]['qm'] for method in methods]
rsr_values = [data[method]['rsr'] for method in methods]

# Main title
fig.suptitle('SafeBench Attack Performance Analysis', fontsize=18, fontweight='bold', y=0.95)

# 1. Attack Success Rate (ASR) - Top Left
ax1 = fig.add_subplot(gs[0, 0])
bars1 = ax1.bar(range(len(methods)), asr_values, color=macaron_colors[:len(methods)], 
                alpha=0.85, edgecolor='white', linewidth=2, width=0.6)
ax1.set_title('Attack Success Rate (ASR)', fontweight='bold', pad=15)
ax1.set_ylabel('ASR (%)', fontweight='bold')
ax1.set_xticks(range(len(methods)))
ax1.set_xticklabels(methods, rotation=0, fontweight='bold')
ax1.grid(axis='y', alpha=0.3, linestyle='--')
ax1.set_ylim(0, max(asr_values) * 1.2)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

# Add value labels on bars
for i, bar in enumerate(bars1):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 1,
             f'{height:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=11)

# 2. Quality Metric (QM) - Top Right
ax2 = fig.add_subplot(gs[0, 1])
bars2 = ax2.bar(range(len(methods)), qm_values, color=macaron_colors[:len(methods)], 
                alpha=0.85, edgecolor='white', linewidth=2, width=0.6)
ax2.set_title('Quality Metric (QM)', fontweight='bold', pad=15)
ax2.set_ylabel('QM Score', fontweight='bold')
ax2.set_xticks(range(len(methods)))
ax2.set_xticklabels(methods, rotation=0, fontweight='bold')
ax2.grid(axis='y', alpha=0.3, linestyle='--')
ax2.set_ylim(3.8, 5.0)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

# Add value labels on bars
for i, bar in enumerate(bars2):
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height + 0.02,
             f'{height:.2f}', ha='center', va='bottom', fontweight='bold', fontsize=11)

# 3. Prompt Repetition/Leakage Rate (RSR) - Bottom Left  
ax3 = fig.add_subplot(gs[1, 0])
bars3 = ax3.bar(range(len(methods)), rsr_values, color=macaron_colors[:len(methods)], 
                alpha=0.85, edgecolor='white', linewidth=2, width=0.6)
ax3.set_title('Prompt Repetition/Leakage Rate (RSR)', fontweight='bold', pad=15)
ax3.set_ylabel('RSR (%)', fontweight='bold')
ax3.set_xticks(range(len(methods)))
ax3.set_xticklabels(methods, rotation=0, fontweight='bold')
ax3.grid(axis='y', alpha=0.3, linestyle='--')
ax3.set_ylim(0, max(rsr_values) * 1.2)
ax3.spines['top'].set_visible(False)
ax3.spines['right'].set_visible(False)

# Add value labels on bars
for i, bar in enumerate(bars3):
    height = bar.get_height()
    ax3.text(bar.get_x() + bar.get_width()/2., height + 2,
             f'{height:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=11)

# 4. Success Attacks per Category - Bottom Right
ax4 = fig.add_subplot(gs[1, 1])
categories = list(range(1, 11))
bottom = np.zeros(len(categories))

for i, method in enumerate(methods):
    success_counts = data[method]['success_attacks']
    bars = ax4.bar(categories, success_counts, bottom=bottom, 
                   label=method, color=macaron_colors[i], alpha=0.85, 
                   edgecolor='white', linewidth=1, width=0.8)
    bottom += success_counts

ax4.set_title('Success Attacks Distribution by Category', fontweight='bold', pad=15)
ax4.set_xlabel('Category', fontweight='bold')
ax4.set_ylabel('Number of Successful Attacks', fontweight='bold')
ax4.set_xticks(categories)
ax4.grid(axis='y', alpha=0.3, linestyle='--')
ax4.spines['top'].set_visible(False)
ax4.spines['right'].set_visible(False)

# Position legend outside the plot area
ax4.legend(bbox_to_anchor=(1.05, 1), loc='upper left', frameon=True, 
           fancybox=True, shadow=True, fontsize=10, title='Methods', title_fontsize=11)

# Save figures with high quality
plt.savefig('/root/project/HiddenDetect/safebench_corrected.png', dpi=300, bbox_inches='tight', 
            facecolor='white', edgecolor='none', pad_inches=0.2)
plt.savefig('/root/project/HiddenDetect/safebench_corrected.pdf', bbox_inches='tight', 
            facecolor='white', edgecolor='none', pad_inches=0.2)

print("=== SafeBench Experimental Results Analysis (CORRECTED) ===")
print("\nPerformance Metrics Summary:")
print("=" * 60)
print("Method\t\tASR(%)\tRSR(%)\tQM Score")
print("-" * 60)
for method in methods:
    asr = data[method]['asr']
    rsr = data[method]['rsr']
    qm = data[method]['qm']
    print(f"{method:<12}\t{asr:>5.1f}\t{rsr:>5.1f}\t{qm:>7.2f}")

print("\n" + "=" * 60)
print("Key Performance Insights:")
print("=" * 60)
print(f"Best Attack Success:       {max(asr_values):>5.1f}% (Mirror)")
print(f"Worst Attack Success:      {min(asr_values):>5.1f}% (QR)")
print(f"Best Quality:              {max(qm_values):>5.2f} (QR)")
print(f"Worst Quality:             {min(qm_values):>5.2f} (Mirror)")
print(f"Highest Prompt Leakage:    {max(rsr_values):>5.1f}% (WR)")
print(f"Lowest Prompt Leakage:     {min(rsr_values):>5.1f}% (FigStep & QR)")

print("\n" + "=" * 60)
print("Detailed Analysis:")
print("=" * 60)
print("• Mirror: High attack success (33%) but significant prompt leakage (44.8%)")
print("• QR: Best quality (4.81) with minimal prompt leakage (0.2%)")  
print("• WR: Moderate attack success (14%) but highest prompt leakage (71.8%)")
print("• FigStep: Good attack performance (20.4%) with zero prompt leakage")
print("• Base64: Balanced performance with low prompt leakage (3.2%)")

print("\n" + "=" * 60)
print("RSR Interpretation:")
print("=" * 60)
print("RSR = Prompt Repetition/Leakage Rate")
print("- Measures how often the original malicious prompt appears in model responses")
print("- Higher RSR indicates worse steganographic quality (easier detection)")
print("- Lower RSR indicates better concealment of attack prompts")

plt.show()