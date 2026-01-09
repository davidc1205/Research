import numpy as np
import matplotlib.pyplot as plt

# Parameters
V = 0.6      # scanning speed (m/s)
k = 2000          # thermal conductivity (W/mK)
Q = 4750 *0.55     # heat input (W)
d = 19250
C = 138
alpha = k / (d * C)    # thermal diffusivity (m^2/s)
T0 = 300        # ambient temperature (K)
# Melting point option: set to None to disable, or a float value in K to draw contour
T_melt = 5683.15


# Define space
x = np.linspace(-0.002, 0.002, 400)
y = 0
z = np.linspace(-0.004, 0, 400)

X, Z = np.meshgrid(x, z)

# Rosenthal point heat source
R = np.sqrt((X)**2 + Z**2+ 1e-12)
T = T0 + (Q / (2 * np.pi * k * R)) * np.exp(-V * (X+R) / (2 * alpha))

# Plot (linear color scale). Color all T >= T_melt with a single color, use gradient for the rest.
plt.figure()

vmin = float(np.nanmin(T))
vmax = T_melt
step = 200.0
level_min = np.floor(vmin / step) * step
level_max = np.ceil(vmax / step) * step
levels = np.arange(level_min, level_max + step, step)

if T_melt is None:
	# simple contourf if no melt color specified
	cf = plt.contourf(X*1000, Z*1000, T, levels=levels, cmap='plasma')
	cb = plt.colorbar(cf)
	cb.set_label("Temperature (K)")
else:
	# clip temperatures above T_melt to NaN so the gradient shows only below melting
	T_clip = np.where(T >= T_melt, np.nan, T)
	T_mask = np.ma.masked_where(T_clip >= 3000, T_clip)
	cf = plt.contourf(X*1000, Z*1000, T_clip, levels=levels, cmap='plasma')
	plt.contour(X*1000, Z*1000, T_mask, levels=levels, colors='black', linewidths=0.4)
	cb = plt.colorbar(cf)
	cb.set_label("Temperature (K)")
	# overlay a solid color for melt region
	mask_melt = (T >= T_melt)
	if mask_melt.any():
		plt.contourf(X*1000, Z*1000, mask_melt.astype(int), levels=[0.5, 1.5], colors=['#eff821'], alpha=1.0)
	else:
		print(f"T_melt={T_melt} K is outside the computed temperature range ({T.min():.1f}–{T.max():.1f} K); no melt region to color.")

plt.xlabel("X (mm)")
plt.ylabel("Y (mm)")
plt.title("Rosenthal Temperature Field")
plt.show()
