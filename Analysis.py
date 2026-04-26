import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1)

N=100000

VGS=1.0
K=200e-6

VT_mean=0.45
VT_sigma=0.01

# Monte Carlo threshold voltages
VT=np.random.normal(VT_mean,VT_sigma,N)

ID=0.5*K*(VGS-VT)**2
# --- Process Capability (Cpk) Calculation ---
LSL = 25e-6  # Lower Specification Limit
USL = 35e-6  # Upper Specification Limit

mu_id = np.mean(ID)
sigma_id = np.std(ID)

# Cp measures potential capability (ignoring centering)
cp = (USL - LSL) / (6 * sigma_id)

# Cpk measures actual capability (accounting for mean shift)
cpk = min((USL - mu_id) / (3 * sigma_id), (mu_id - LSL) / (3 * sigma_id))

print(f"--- Capability Study ---")
print(f"Process Capability (Cp): {cp:.3f}")
print(f"Process Capability Index (Cpk): {cpk:.3f}")

print("Mean current =",np.mean(ID))
plt.hist(VT,bins=50)
plt.title("Threshold Voltage Distribution")
plt.xlabel("Vt")
plt.ylabel("Devices")
plt.show()

plt.hist(ID,bins=50)
plt.title("Drain Current Distribution")
plt.xlabel("Id")
plt.show()

good=(ID>25e-6) & (ID<35e-6)

yield_percent=100*np.sum(good)/N

print("Yield =",yield_percent,"%")
sigmas=np.linspace(0.01,0.05,10)

yields=[]

for s in sigmas:
    VT=np.random.normal(VT_mean,s,N)
    ID=0.5*K*(VGS-VT)**2
    
    good=(ID>25e-6)&(ID<35e-6)
    
    yields.append(100*np.mean(good))

plt.plot(sigmas,yields)
plt.xlabel("Process Sigma")
plt.ylabel("Yield %")
plt.title("Yield Sensitivity to Variation")
plt.show()
lots=20

lot_means=np.random.normal(0.45,0.01,lots)

plt.plot(lot_means,marker='o')
plt.title("Lot-to-Lot Threshold Drift")
plt.show()
mu=np.mean(lot_means)
sd=np.std(lot_means)

UCL=mu+3*sd
LCL=mu-3*sd

plt.plot(lot_means,marker='o')
plt.axhline(UCL)
plt.axhline(mu)
plt.axhline(LCL)
plt.title("SPC Control Chart")
plt.axhline(UCL, color='r', linestyle='--', label=f'UCL ({UCL:.3f})')
plt.axhline(mu, color='g', label=f'Mean ({mu:.3f})')
plt.axhline(LCL, color='r', linestyle='--', label=f'LCL ({LCL:.3f})')
plt.legend(loc='upper right')
plt.show()
