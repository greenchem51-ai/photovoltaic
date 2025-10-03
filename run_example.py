import pandas as pd
import matplotlib.pyplot as plt
from pv_model import monofacial_eff, bifacial_eff

# Example conditions
T_black, albedo_black = 78, 0.05
T_cool, albedo_cool = 48, 0.45

# Calculate efficiencies
mono_black = monofacial_eff(T_black, albedo_black)
mono_cool = monofacial_eff(T_cool, albedo_cool)
bi_black = bifacial_eff(T_black, albedo_black)
bi_cool = bifacial_eff(T_cool, albedo_cool)

print("Monofacial: Black roof =", round(mono_black*100,2), "%, Cool roof =", round(mono_cool*100,2), "%")
print("Bifacial:   Black roof =", round(bi_black*100,2), "%, Cool roof =", round(bi_cool*100,2), "%")

# Plot bar chart
df = pd.DataFrame({
    "Module": ["Monofacial", "Bifacial"],
    "Black roof (78°C)": [mono_black*100, bi_black*100],
    "Cool roof (48°C)": [mono_cool*100, bi_cool*100]
})

df.plot(kind="bar", x="Module", rot=0, title="PV Efficiency: Black vs Cool Roof")
plt.ylabel("Relative Efficiency (% of STC)")
plt.tight_layout()
plt.savefig("data/sample_outputs/comparison.png")
plt.show()
