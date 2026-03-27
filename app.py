import streamlit as st
import math

st.set_page_config(page_title="Simulación M/M/1 – Emergencias", layout="centered")

st.title("📞 Sistema M/M/1 – Centro de Emergencias Médicas")
st.markdown("Aplicación profesional para análisis del sistema de colas del Problema 1.")

st.divider()

# ===========================
#      PARÁMETROS
# ===========================
st.sidebar.header("🔧 Parámetros del sistema")

lam = st.sidebar.number_input(
    "Tasa de llegada λ (llamadas por hora)",
    min_value=0.1, value=18.0
)

mu = st.sidebar.number_input(
    "Tasa de servicio μ (llamadas por hora)",
    min_value=0.1, value=24.0
)

k = st.sidebar.number_input(
    "Probabilidad de N ≥ k",
    min_value=1, value=4
)

# ===========================
#        VALIDACIÓN
# ===========================
if lam >= mu:
    st.error("⚠️ El sistema es INESTABLE porque λ ≥ μ. Debes aumentar μ o reducir λ.")
    st.stop()

# ===========================
#         CÁLCULOS
# ===========================
rho = lam / mu
P0 = 1 - rho
Lq = (rho ** 2) / (1 - rho)
L = rho / (1 - rho)
Wq = Lq / lam          # horas
W = L / lam            # horas
Pnk = rho ** k         # probabilidad N ≥ k

# Convertir tiempos a minutos
Wq_min = Wq * 60
W_min = W * 60

# ===========================
#         RESULTADOS
# ===========================
st.subheader("📊 Resultados del sistema M/M/1")

col1, col2 = st.columns(2)

with col1:
    st.metric("Utilización (ρ)", f"{rho:.2f}")
    st.metric("Probabilidad sistema vacío (P₀)", f"{P0:.2f}")
    st.metric("Promedio en cola (Lq)", f"{Lq:.2f} llamadas")
    st.metric("Promedio en sistema (L)", f"{L:.2f} llamadas")

with col2:
    st.metric("Tiempo de espera en cola (Wq)", f"{Wq_min:.2f} min")
    st.metric("Tiempo total en sistema (W)", f"{W_min:.2f} min")
    st.metric(f"Probabilidad de N ≥ {k}", f"{Pnk:.4f}")

st.divider()

# ===========================
#    INTERPRETACIÓN AUTOMÁTICA
# ===========================
st.subheader("🧠 Interpretación del sistema")

if rho < 0.50:
    st.success("🟢 Sistema saludable: baja congestión y tiempos de espera reducidos.")
elif 0.50 <= rho < 0.75:
    st.warning("🟡 Sistema aceptable: podría saturarse en picos de demanda.")
else:
    st.error("🔴 Sistema peligroso: la congestión es elevada y los tiempos son críticos.")

st.write("**Análisis complementario:**")
st.write(f"- Riesgo de congestión (N ≥ {k}): {Pnk*100:.2f}%")
st.write(f"- Tiempo promedio total en sistema: {W_min:.2f} minutos.")
st.write(f"- El operador está ocupado el {rho*100:.1f}% del tiempo.")

st.divider()

# ===========================
#     CONCLUSIÓN GERENCIAL
# ===========================
st.subheader("📌 Conclusión Final")

if rho >= 0.75:
    st.error(
        "🚨 El sistema NO es adecuado para emergencias. "
        "Se recomienda añadir otro operador o automatizar procesos."
    )
else:
    st.success("✔️ El sistema funciona de manera aceptable, aunque requiere monitoreo regular.")