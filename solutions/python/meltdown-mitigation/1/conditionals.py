"""Functions to prevent a nuclear meltdown."""


def is_criticality_balanced(temperature, neutrons_emitted):
    product_temp_neutrons = temperature * neutrons_emitted
    if temperature < 800 and neutrons_emitted > 500 and product_temp_neutrons < 500000:
        return True
    else:  
        return False
        
def reactor_efficiency(voltage, current, theoretical_max_power):
    generated_power = voltage * current
    reactor_efficiencyvar = generated_power / theoretical_max_power*100

    if reactor_efficiencyvar >= 80:
        return "green"
    elif reactor_efficiencyvar >= 60:
        return "orange"
    elif reactor_efficiencyvar >= 30:
        return "red"
    else:
        return "black"
    
def fail_safe(temperature, neutrons_produced_per_second, threshold):
    temp_neutrons = temperature * neutrons_produced_per_second
    if temp_neutrons < threshold * 0.9:
        return "LOW"
    elif threshold * 0.9 <= temp_neutrons <= threshold * 1.1:
        return "NORMAL"
    else:
        return "DANGER"
  