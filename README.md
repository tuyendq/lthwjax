# LTHW - JAX

[https://docs.jax.dev/](https://docs.jax.dev/)

```powershell
uv pip install jax jaxlib
```

```powershell


# Define the paths
$tclPath = "C:\Python\Python313\tcl\tcl8.6"
$tkPath = "C:\Python\Python313\tcl\tk8.6"

# Set TCL_LIBRARY
[Environment]::SetEnvironmentVariable("TCL_LIBRARY", $tclPath, "User")

# Set TK_LIBRARY
[Environment]::SetEnvironmentVariable("TK_LIBRARY", $tkPath, "User")

Write-Host "Environment variables have been set successfully!" -ForegroundColor Green
Write-Host "Note: You may need to restart your IDE or Terminal for changes to take effect." -ForegroundColor Yellow
```