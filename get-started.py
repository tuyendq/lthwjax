import jax.numpy as jnp

import matplotlib.pyplot as plt

x_jnp = jnp.linspace(0, 10, 100)
y_jnp = jnp.sin(x_jnp)

plt.plot(x_jnp, y_jnp)
plt.title("Sine Wave")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.show()