# Setup data BPL_YEAST_AIR_Fedbatch_DO_E_control_pyfmi 
# Author: Jan Peter Axelsson
#------------------------------------------------------------------------------------------------------------------
# 2026-09-16 - Created using FMU_explore ver 1.2.0 and model based on BPL 2.3.2
# 2026-12-12 - Change to time_discrete_states and introduce clean-up section at the end
#------------------------------------------------------------------------------------------------------------------


#------------------------------------------------------------------------------------------------------------------
#  Framework
#------------------------------------------------------------------------------------------------------------------

# Setup framework
import sys
import platform
import locale
import numpy as np 
import matplotlib.pyplot as plt 
from pyfmi import load_fmu

# Set the environment - for Linux a JSON-file in the FMU is read
if platform.system() == 'Linux': locale.setlocale(locale.LC_ALL, 'en_US.UTF-8')
      
#------------------------------------------------------------------------------------------------------------------
#  Setup application FMU
#------------------------------------------------------------------------------------------------------------------

# Provde the right FMU and load for different platforms in user dialogue:
global fmu_model, model
if platform.system() == 'Windows':
   print('Windows - run FMU pre-compiled JModelica 2.14')
   flag_vendor = 'JM'
   flag_type = 'CS'
   fmu_model ='Fedbatch_DO_E_control_windows_jm_cs.fmu'        
   model = load_fmu(fmu_model, log_level=0)  
elif platform.system() == 'Linux':  
   flag_vendor = 'OM'
   flag_type = 'ME'
   if flag_vendor in ['OM','om']:
      print('Linux - run FMU pre-compiled OpenModelica') 
      if flag_type in ['CS','cs']:         
         fmu_model ='BPL_YEAST_AIR_Fedbatch_DOcontrol_linux_om_cs.fmu'    
         model = load_fmu(fmu_model, log_level=0) 
      if flag_type in ['ME','me']:         
         fmu_model ='Fedbatch_DO_E_control_linux_om_me.fmu'    
         model = load_fmu(fmu_model, log_level=0)
   else:    
      print('There is no FMU for this platform')

# Provide various opts-profiles
if flag_type in ['CS', 'cs']:
   opts_std = model.simulate_options()
   opts_std['silent_mode'] = True
   opts_std['ncp'] = 500 
   opts_std['result_handling'] = 'binary'     
elif flag_type in ['ME', 'me']:
   opts_std = model.simulate_options()
   opts_std["CVode_options"]["verbosity"] = 50 
   opts_std['ncp'] = 500 
   opts_std['result_handling'] = 'binary'  
else:    
   print('There is no FMU for this platform')
  
# Provide various MSL and BPL versions
if flag_vendor in ['JM', 'jm']:
   MSL_usage = model.get('MSL.usage')[0]
   MSL_version = model.get('MSL.version')[0]
   BPL_version = model.get('BPL.version')[0]
elif flag_vendor in ['OM', 'om']:
   MSL_usage = '4.1.0 - used components: RealInput, RealOutput, LimPID-components' 
   MSL_version = '4.1.0'
   BPL_version = 'Bioprocess Library version 2.3.2' 
else:    
   print('There is no FMU for this platform')

#------------------------------------------------------------------------------------------------------------------

# Simulation time
simulationTime = 20.0

# Dictionary of time discrete states
time_discrete_states = {} 

# Define a minimal compoent list of the model as a starting point for describe('parts')
component_list_minimum = ['bioreactor', 'bioreactor.culture', 'bioreactor.gas_liquid_transfer']

# Provide process diagram on disk
fmu_process_diagram ='BPL_YEAST_AIR_Fedbatch_control.png'

#------------------------------------------------------------------------------------------------------------------
#  Specific application constructs: stateValue, parValue, diagrams, ax, lines
#------------------------------------------------------------------------------------------------------------------

# Create dictionaries parValue[] and parLocation[]
parValue = {}
parValue['V_tot'] = 10
parValue['V_start'] = 4.5
parValue['VX_start'] = 4.5*1.0
parValue['VG_start'] = 4.5*5.0
parValue['VE_start'] = 0.0
parValue['VO2_start'] = 0.029
parValue['VCO2_start'] = 5.64

parValue['V_gas_N2_start'] = 10*0.7808 
parValue['V_gas_O2_start'] = 10*0.20946
parValue['V_gas_CO2_start'] = 10*0.000413
parValue['V_gas_E_start'] = 0

parValue['qGmax'] = 20.0e-3
parValue['Ks'] = 10.0e-3
parValue['qO2max'] = 6.9e-3
parValue['KsO2'] = 1.0e-5

parValue['feedtank_V_start'] = 50.0
parValue['G_in'] = 500.0
parValue['F_start'] = 0.0
parValue['mu_feed'] = 0.10
parValue['t_startExp'] = 3.0
parValue['F_startExp'] = 0.00133
parValue['F_max'] = 0.3

parValue['EtOH_setpoint'] = 1.0
parValue['uHigh'] = 0.15

parValue['EtOH_t_regStart'] = 100
parValue['EtOH_K'] = 0.1
parValue['EtOH_Ti'] = 0.5
parValue['EtOH_Td'] = 0.0
parValue['EtOH_Nd'] = 3.0

parValue['airFlow_setpoint'] = 120.0
parValue['alpha_O2'] = 1
parValue['alpha_E'] = 0.14E-3

parValue['DO_setpoint'] = 40.0
parValue['DO_sensor_x_start'] = 100.0
parValue['DO_K'] = 20.0
parValue['DO_Ti'] = 0.1
parValue['DO_I_start'] = 0
parValue['DO_D_start'] = 0
parValue['N_low'] = 500
parValue['N_high'] = 3000

parLocation = {}
parLocation['V_tot'] = 'bioreactor.V_tot'
parLocation['V_start'] = 'bioreactor.V_start'
parLocation['VX_start'] = 'bioreactor.m_start[1]' 
parLocation['VG_start'] = 'bioreactor.m_start[2]' 
parLocation['VE_start'] = 'bioreactor.m_start[3]' 
parLocation['VO2_start'] = 'bioreactor.m_start[4]'
parLocation['VCO2_start'] = 'bioreactor.m_start[5]'

parLocation['V_gas_N2_start'] = 'bioreactor.V_gas_start[1]'
parLocation['V_gas_O2_start'] = 'bioreactor.V_gas_start[2]'
parLocation['V_gas_CO2_start'] = 'bioreactor.V_gas_start[3]'
parLocation['V_gas_E_start'] = 'bioreactor.V_gas_start[4]'

parLocation['qGmax'] = 'bioreactor.culture.qGmax' 
parLocation['Ks'] = 'bioreactor.culture.Ks' 
parLocation['qO2max'] = 'bioreactor.culture.qO2max' 
parLocation['KsO2'] = 'bioreactor.culture.KsO2'

parLocation['feedtank_V_start'] = 'feedtank.V_start'
parLocation['G_in'] = 'feedtank.c_in[2]'
parLocation['F_start'] = 'dosagescheme.F_start'
parLocation['mu_feed'] = 'dosagescheme.mu_feed'
parLocation['t_startExp'] = 'dosagescheme.t_startExp'
parLocation['F_startExp'] = 'dosagescheme.F_startExp'
parLocation['F_max'] = 'dosagescheme.F_max'

parLocation['EtOH_setpoint'] = 'EtOH_setpoint.value'
parLocation['uHigh'] = 'uHigh.value'

parLocation['EtOH_t_regStart'] = 'EtOH_reg.t_regStart'
parLocation['EtOH_K'] = 'EtOH_reg.K'
parLocation['EtOH_Ti'] = 'EtOH_reg.Ti'
parLocation['EtOH_Td'] = 'EtOH_reg.Td'
parLocation['EtOH_Nd'] = 'EtOH_reg.Nd'

parLocation['airFlow_setpoint'] = 'airflow_setpoint.value'
parLocation['alpha_O2'] = 'bioreactor.gas_liquid_transfer.alpha_O2'
parLocation['alpha_E'] = 'bioreactor.gas_liquid_transfer.alpha_E'

parLocation['DO_setpoint'] = 'DO_setpoint.value'
parLocation['DO_sensor_x_start'] = 'DO_sensor.x_start'
parLocation['DO_K'] = 'DO_reg.K'
parLocation['DO_Ti'] = 'DO_reg.Ti'
parLocation['DO_I_start'] = 'DO_reg.I_start'
parLocation['DO_D_start'] = 'DO_reg.D_start'
parLocation['N_low'] = 'N_low.value'
parLocation['N_high'] = 'N_high.value'

# Extended list of parameters and variables only for describe and not change
parLocation['mu'] = 'bioreactor.culture.mu'
parLocation['Kla_O2'] = 'bioreactor.gas_liquid_transfer.Kla_O2'
parLocation['Kla_CO2'] = 'bioreactor.gas_liquid_transfer.Kla_CO2'

# Parameter value check - especially for hysteresis to avoid runtime error
parCheck = []
parCheck.append("parValue['V_start'] > 0")
parCheck.append("parValue['VX_start'] >= 0")
parCheck.append("parValue['VG_start'] >= 0")
parCheck.append("parValue['VE_start'] >= 0")
parCheck.append("(0.004 < parValue['qO2max']) & (parValue['qO2max'] < 0.010)")

# Create list of diagrams to be plotted by simu()
diagrams = []

# Create an empty list axes to be defined in newplot() and plotted by simu() or show()
ax = []

# Create list of pens for the diagrams
lines = ['-','--',':','-.']

#------------------------------------------------------------------------------------------------------------------
#  Clean-up
#------------------------------------------------------------------------------------------------------------------

del model
