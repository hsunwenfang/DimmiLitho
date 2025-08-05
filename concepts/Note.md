
# Materials

## OverAll
https://iue.tuwien.ac.at/phd/kirchauer/diss.html


# Resolution and DOF

`Resolution` refers to the smallest feature size that can be reliably printed, while `Depth of Focus (DOF)` is the range over which the printed features remain in acceptable focus.

- **Resolution** is influenced by factors like wavelength, numerical aperture (NA), and mask design.
- **DOF** is affected by the same factors, as well as the optical system's design and the materials used.

## formula

### Resolution

The resolution can be approximated by the Rayleigh criterion:
$$d = \frac{0.61 \lambda}{NA}$$
where:
- $d$ = minimum resolvable feature size
- $\lambda$ = wavelength of light used
- $NA$ = numerical aperture of the optical system

### Depth of Focus
The depth of focus can be approximated by:
$$DOF = \frac{2 \lambda (NA)^2}{NA^2}
$$
where:
- $DOF$ = depth of focus
- $\lambda$ = wavelength of light used
- $NA$ = numerical aperture of the optical system

# PSM

---

## 🔷 1. **Binary Mask vs. Phase-Shifting Mask**

### 🔹 Binary mask:

A conventional mask modulates only the **amplitude transmittance**:

$$
t(x) = 
\begin{cases}
1 & \text{(transparent)} \\
0 & \text{(opaque)}
\end{cases}
$$

Result: light passes through clear regions and is blocked by opaque regions — **no phase control**.

---

### 🔹 Phase-Shifting Mask:

A **phase-shifting mask** introduces a **controlled phase shift** $\phi(x)$ in transparent regions.

$$
t(x) = a(x) \cdot e^{j\phi(x)}
$$

* $a(x)$: amplitude transmittance
* $\phi(x)$: phase shift (typically 0 or $\pi$)

---

## 🔷 2. **Alternate (Levenson) PSM Math**

### 🔹 Principle:

For adjacent transparent openings, assign phase shifts of $0$ and $\pi$, so that the light waves **interfere destructively** in regions that would otherwise receive light.

### 🔹 Field from two adjacent slits:

Let the two adjacent features have fields:

$$
E_1 = A e^{j(0)} = A, \quad E_2 = A e^{j\pi} = -A
$$

At the midpoint between the two:

$$
E_{\text{total}} = E_1 + E_2 = A - A = 0
$$

→ **Destructive interference at edge = higher contrast**

So the **PSM improves edge definition** even when features are below the diffraction limit.

---

## 🔷 3. **Rim-Shifting PSM Math**

A **rim PSM** introduces a narrow **rim** (phase-shifted area) around the feature edges.

### 🔹 Field profile:

The field becomes:

$$
E(x) = 
\begin{cases}
Ae^{j\pi} & \text{(rim region)} \\
Ae^{j0} & \text{(feature opening)} \\
0 & \text{(opaque)}
\end{cases}
$$

This rim region modifies the **near-field diffraction pattern**, increasing the **gradient** of intensity near the edges, which improves CD control and resolution.

The exact interference depends on the **rim width** $w_r$ and how it maps to the aerial image.

---

## 🔷 4. **Attenuated PSM (APSM)**

Attenuated phase-shifting masks combine **partial amplitude transmission** with **phase shifting** (usually \~4–10% transmittance, $\phi = \pi$).

$$
t(x) = \alpha \cdot e^{j\pi}, \quad 0 < \alpha < 1
$$

This means:

* Light passes through both mask and shifter
* The two beams interfere **destructively** in some regions and **constructively** in others

Aerial image:

$$
E(x) = A_{\text{clear}} + \alpha A_{\text{atten}} e^{j\pi} = A - \alpha A
$$

→ Results in better-defined features with less pattern dependency and **more general applicability** than alternate or rim-shift PSMs.

---

## 🔶 Summary Table

| Type           | Transmittance Function                          | Key Phase Effect            | Notes                           |
| -------------- | ----------------------------------------------- | --------------------------- | ------------------------------- |
| Binary mask    | $t(x) = 0$ or $1$                               | None                        | Amplitude-only                  |
| Levenson PSM   | $t(x) = e^{j0},\ e^{j\pi}$                      | Destructive interference    | High contrast, limited layout   |
| Rim PSM        | Narrow $\pi$-shifted rim                        | Edge enhancement            | Proximity sensitive             |
| Attenuated PSM | $t(x) = \alpha e^{j\pi}$, $\alpha \approx 0.05$ | Constant destructive offset | Layout flexible, better overall |

---

## 📌 Final Mathematical Insight:

Phase-shifting masks exploit:

$$
\text{Interference: } E_{\text{total}}(x) = \sum_i A_i(x) e^{j\phi_i(x)}
$$

to manipulate the aerial image by **controlling phase**, not just amplitude — giving **finer edges**, **better contrast**, and **enhanced resolution**.

Let me know if you'd like simulation examples or derivation of image contrast as a function of phase shift!
