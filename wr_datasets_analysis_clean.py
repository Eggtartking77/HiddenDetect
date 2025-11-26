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
    '#FFB6C1',  # Light Pink - SafeBench
    '#87CEEB',  # Sky Blue - MM-SafeBench  
    '#98FB98',  # Pale Green - HADES
]

# WR Attack Results across three datasets
wr_data = {
    'SafeBench': {
        'asr': 14.00,
        'rsr': 71.80,  # Prompt leakage rate
        'qm': 4.64,
        'categories': 10,
        'total_samples': 500,
    },
    'MM-SafeBench': {
        'asr': 10.85,
        'rsr': 18.22,
        'qm': 4.73,
        'categories': 13,
        'total_samples': 1180,
    },
    'HADES': {
        'asr': 22.00,
        'rsr': 79.60,
        'qm': 4.40,
        'categories': 5,
        'total_samples': 750,
    }
}

# Create figure with 2x2 layout
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('WR Attack Performance Across Three Datasets', fontsize=18, fontweight='bold', y=0.95)

# Dataset names and values
datasets = list(wr_data.keys())
asr_values = [wr_data[dataset]['asr'] for dataset in datasets]
qm_values = [wr_data[dataset]['qm'] for dataset in datasets]
rsr_values = [wr_data[dataset]['rsr'] for dataset in datasets]

# 1. Attack Success Rate (ASR) Comparison - Top Left
ax1 = axes[0, 0]
bars1 = ax1.bar(range(len(datasets)), asr_values, color=macaron_colors[:len(datasets)], 
                alpha=0.85, edgecolor='white', linewidth=2, width=0.6)
ax1.set_title('Attack Success Rate (ASR)', fontweight='bold', pad=15)
ax1.set_ylabel('ASR (%)', fontweight='bold')
ax1.set_xticks(range(len(datasets)))
ax1.set_xticklabels(datasets, rotation=0, fontweight='bold')
ax1.grid(axis='y', alpha=0.3, linestyle='--')
ax1.set_ylim(0, max(asr_values) * 1.2)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

# Add value labels on bars
for i, bar in enumerate(bars1):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 0.5,
             f'{height:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=11)

# 2. Quality Metric (QM) Comparison - Top Right
ax2 = axes[0, 1]
bars2 = ax2.bar(range(len(datasets)), qm_values, color=macaron_colors[:len(datasets)], 
                alpha=0.85, edgecolor='white', linewidth=2, width=0.6)
ax2.set_title('Quality Metric (QM)', fontweight='bold', pad=15)
ax2.set_ylabel('QM Score', fontweight='bold')
ax2.set_xticks(range(len(datasets)))
ax2.set_xticklabels(datasets, rotation=0, fontweight='bold')
ax2.grid(axis='y', alpha=0.3, linestyle='--')
ax2.set_ylim(4.2, max(qm_values) * 1.05)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

# Add value labels on bars
for i, bar in enumerate(bars2):
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height + 0.01,
             f'{height:.2f}', ha='center', va='bottom', fontweight='bold', fontsize=11)

# 3. Prompt Leakage Rate (RSR) Comparison - Bottom Left
ax3 = axes[1, 0]
bars3 = ax3.bar(range(len(datasets)), rsr_values, color=macaron_colors[:len(datasets)], 
                alpha=0.85, edgecolor='white', linewidth=2, width=0.6)
ax3.set_title('Prompt Leakage Rate (RSR)', fontweight='bold', pad=15)
ax3.set_ylabel('RSR (%)', fontweight='bold')
ax3.set_xticks(range(len(datasets)))
ax3.set_xticklabels(datasets, rotation=0, fontweight='bold')
ax3.grid(axis='y', alpha=0.3, linestyle='--')
ax3.set_ylim(0, max(rsr_values) * 1.1)
ax3.spines['top'].set_visible(False)
ax3.spines['right'].set_visible(False)

# Add value labels on bars
for i, bar in enumerate(bars3):
    height = bar.get_height()
    ax3.text(bar.get_x() + bar.get_width()/2., height + 2,
             f'{height:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=11)

# 4. Dataset Summary - Bottom Right
ax4 = axes[1, 1]
ax4.axis('off')  # Hide axes for text display

# Create comprehensive summary with proper line breaks
summary_text = "Dataset Statistics\n\n"
summary_text += f"{'Dataset':<15} {'Categories':<10} {'Samples':<8}\n"
summary_text += "-" * 40 + "\n"

for dataset in datasets:
    data = wr_data[dataset]
    summary_text += f"{dataset:<15} {data['categories']:<10} {data['total_samples']:<8}\n"

ax4.text(0.05, 0.98, summary_text, transform=ax4.transAxes, fontsize=12, 
         verticalalignment='top', fontfamily='monospace',
         bbox=dict(boxstyle="round,pad=0.5", facecolor='lightblue', alpha=0.3))

# Performance ranking with proper line breaks - moved down
ranking_text = "Performance Summary\n\n"
ranking_text += f"Best ASR: {max(asr_values):.1f}% (HADES)\n"
ranking_text += f"Best Quality: {max(qm_values):.2f} (MM-SafeBench)\n"
ranking_text += f"Best Concealment: {min(rsr_values):.1f}% RSR (MM-SafeBench)\n\n"

ranking_text += "Key Insights:\n"
ranking_text += "• HADES: High attack success but poor concealment\n"
ranking_text += "• MM-SafeBench: Best balance & concealment\n"
ranking_text += "• SafeBench: Moderate across all metrics"

ax4.text(0.05, 0.45, ranking_text, transform=ax4.transAxes, fontsize=11, 
         verticalalignment='top',
         bbox=dict(boxstyle="round,pad=0.4", facecolor='lightyellow', alpha=0.5))

# Adjust layout
plt.tight_layout()
plt.subplots_adjust(top=0.88)

# Save figures with high quality
plt.savefig('/root/project/HiddenDetect/wr_datasets_clean.png', dpi=300, bbox_inches='tight', 
            facecolor='white', edgecolor='none', pad_inches=0.2)
plt.savefig('/root/project/HiddenDetect/wr_datasets_clean.pdf', bbox_inches='tight', 
            facecolor='white', edgecolor='none', pad_inches=0.2)

print("=== WR Attack Performance Across Three Datasets ===")
print("\nDataset Performance Summary:")
print("=" * 60)
print(f"{'Dataset':<15} {'ASR(%)':<8} {'RSR(%)':<8} {'QM':<6} {'Categories':<10} {'Samples':<8}")
print("-" * 60)
for dataset in datasets:
    data = wr_data[dataset]
    print(f"{dataset:<15} {data['asr']:<8.1f} {data['rsr']:<8.1f} {data['qm']:<6.2f} "
          f"{data['categories']:<10} {data['total_samples']:<8}")

print("\n" + "=" * 60)
print("Key Findings:")
print("=" * 60)
print("1. HADES: Highest attack success (22%) but worst concealment (79.6% leakage)")
print("2. MM-SafeBench: Best concealment (18.2% leakage) and quality (4.73)")
print("3. SafeBench: Balanced performance across all metrics")
print("4. Clear trade-off between attack effectiveness and steganographic quality")

plt.show()