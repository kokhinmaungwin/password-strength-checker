function checkStrength() {
  const pass = document.getElementById("password").value;
  const result = document.getElementById("result");

  let strength = 0;
  if (pass.length >= 8) strength++;
  if (/[A-Z]/.test(pass)) strength++;
  if (/[0-9]/.test(pass)) strength++;
  if (/[^A-Za-z0-9]/.test(pass)) strength++;

  if (strength <= 1) {
    result.textContent = "Weak Password ❌";
    result.style.color = "red";
  } else if (strength <= 3) {
    result.textContent = "Medium Password ⚠️";
    result.style.color = "orange";
  } else {
    result.textContent = "Strong Password ✅";
    result.style.color = "lightgreen";
  }
}
