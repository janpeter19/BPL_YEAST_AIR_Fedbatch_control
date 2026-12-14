# Setup application functions BPL_YEAST_AIR_Fedbatch_DO_E_control_pyfmi, dependent on previous import of 
# functions from fmu_explore 
# Author: Jan Peter Axelsson
#------------------------------------------------------------------------------------------------------------------
# 2026-09-16 - Created using FMU_explore ver 1.2.0 and model based on BPL 2.3.2
# 2026-12-12 - Change to time_discrete_states
#------------------------------------------------------------------------------------------------------------------

# Define standard diagrams
def newplot(title='Fedbatch cultivation', plotType='TimeSeries'):
   """ Standard plot window
        title = ''
       two possible diagrams
          diagram = 'TimeSeries' default
          diagram = 'TimeSeriesExtended', 'Extended' """ 
          
   # Reset pens
   resetPen()
   
   if plotType == 'TimeSeries':

      ax1 = plt.subplot(8,1,1)
      ax2 = plt.subplot(8,1,2)
      ax3 = plt.subplot(8,1,3)
      ax4 = plt.subplot(8,1,4)
      ax5 = plt.subplot(8,1,5)
      ax6 = plt.subplot(8,1,6)
      ax7 = plt.subplot(8,1,7)
      ax8 = plt.subplot(8,1,8)

      ax.clear()
      ax.append(ax1)
      ax.append(ax2)
      ax.append(ax3)
      ax.append(ax4)
      ax.append(ax5)
      ax.append(ax6)
      ax.append(ax7)
      ax.append(ax8)
        
      ax[0].set_title(title)
      ax[0].grid()
      ax[0].set_ylabel('G [g/L]')
        
      ax[1].grid()
      ax[1].set_ylabel('E [g/L]')
    
      ax[2].grid()
      ax[2].set_ylabel('DO [%]')    
    
      ax[3].grid()
      ax[3].set_ylabel('X [g/L]')
        
      ax[4].grid()
      ax[4].set_ylabel('mu [1/h]') 

      ax[5].grid()
      ax[5].set_ylabel('N [rpm]') 

      ax[6].grid()
      ax[6].set_ylabel('F [L/h]') 
 
      ax[7].grid()
      ax[7].set_ylabel('V [L]')
      ax[7].set_xlabel('Time [h]') 

      # List of commands to be executed by simu() after a simulation  
      diagrams.clear()
      diagrams.append("ax[0].plot(t,sim_res['bioreactor.c[2]'],color='b',linestyle=linetype)")
      diagrams.append("ax[1].plot(t,sim_res['bioreactor.c[3]'],color='b',linestyle=linetype)")
      diagrams.append("ax[2].plot(t,sim_res['DO_sensor.out'],color='b',linestyle=linetype)")
      diagrams.append("ax[2].plot(t,sim_res['DO_setpoint.out'],color='r',linestyle=':')")
      diagrams.append("ax[3].plot(t,sim_res['bioreactor.c[1]'],color='b',linestyle=linetype)")
      diagrams.append("ax[4].plot(t,sim_res['bioreactor.culture.q[1]'],color='b',linestyle=linetype)")
      diagrams.append("ax[5].step(t,sim_res['bioreactor.N'],color='b',linestyle=linetype)")
      diagrams.append("ax[6].plot(t,sim_res['bioreactor.inlet[1].F'],color='b',linestyle=linetype)")
      diagrams.append("ax[7].plot(t,sim_res['bioreactor.V'],color='b',linestyle=linetype)")      
      

   elif plotType in ['TimeSeriesExtended','Extended']:
         
      ax11 = plt.subplot(7,2,1); ax12 = plt.subplot(7,2,2)   
      ax21 = plt.subplot(7,2,3); ax22 = plt.subplot(7,2,4)    
      ax31 = plt.subplot(7,2,5); ax32 = plt.subplot(7,2,6)   
      ax41 = plt.subplot(7,2,7); ax42 = plt.subplot(7,2,8) 
      ax51 = plt.subplot(7,2,9);
      ax61 = plt.subplot(7,2,11); 
      ax71 = plt.subplot(7,2,13);  

      ax11.set_title(title)

      ax11.grid()
      ax11.set_ylabel('G [g/L]')

      ax21.grid()
      ax21.set_ylabel('E [g/L]')

      ax31.grid()
      ax31.set_ylabel('DO [%]')

      ax41.grid()
      ax41.set_ylabel('X [g/L]')

      ax51.grid()
      ax51.set_ylabel('mu [1/h]')

      ax61.grid()
      ax61.set_ylabel('N [rpm]')

      ax71.grid()
      ax71.set_ylabel('F [L/h]')

      ax71.set_xlabel('Time [h]')

      ax12.grid()
      ax12.set_ylabel('qO2 [mole/h,g]')

      ax22.grid()
      ax22.set_ylabel('OUR [mole/h]]')    

      ax32.grid()
      ax32.set_ylabel('DO [%]')

      ax42.grid()
      ax42.set_ylabel('Q [W]')        


      ax42.set_xlabel('Time [h]')        
   
   else:
      print("Plot window type not correct")

def describe(name, decimals=3):
   """Look up description of culture, media, as well as parameters and variables in the model code"""
           
   if name == 'culture':
      print('Saccharomyces cerevisae - default parameters for strain H1022')        
        
   elif name in ['broth', 'liquidphase', 'liquid-phase','media']:
      X = Application.model.get('liquidphase.X')[0]; 
      X_description = Application.model.get_variable_description('liquidphase.X'); 
      X_mw = Application.model.get('liquidphase.mw[1]')[0]
        
      G = Application.model.get('liquidphase.G')[0]; 
      G_description = Application.model.get_variable_description('liquidphase.G'); 
      G_mw = Application.model.get('liquidphase.mw[2]')[0]
        
      E = Application.model.get('liquidphase.E')[0]; 
      E_description = Application.model.get_variable_description('liquidphase.E'); 
      E_mw = Application.model.get('liquidphase.mw[3]')[0]
        
      Diss_O2 = Application.model.get('liquidphase.O2')[0]; 
      Diss_O2_description = Application.model.get_variable_description('liquidphase.O2'); 
      O2_mw = Application.model.get('liquidphase.mw[4]')[0]
        
      Diss_CO2 = Application.model.get('liquidphase.CO2')[0]; 
      Diss_CO2_description = Application.model.get_variable_description('liquidphase.CO2'); 
      CO2_mw = Application.model.get('liquidphase.mw[5]')[0]

      print('Reactor broth substances included in the model')
      print()
      print(X_description, '  index       = ', X, '- molecular weight = ', X_mw, 'Da')
      print(G_description, 'index       = ', G, '- molecular weight = ', G_mw, 'Da')
      print(E_description, 'index       = ', E, '- molecular weight = ', E_mw, 'Da')
      print(Diss_O2_description, 'index  = ', Diss_O2, '- molecular weight = ', O2_mw, 'Da')
      print(Diss_CO2_description, 'index = ', Diss_CO2, '- molecular weight = ', CO2_mw, 'Da')

   elif name in ['gasphase', 'gas-phase']:
      N2 = Application.model.get('gasphase.N2')[0]; 
      N2_description = Application.model.get_variable_description('gasphase.N2'); 
      N2_mw = Application.model.get('gasphase.mw[1]')[0]
        
      O2 = Application.model.get('gasphase.O2')[0]; 
      O2_description = Application.model.get_variable_description('gasphase.O2'); 
      O2_mw = Application.model.get('gasphase.mw[2]')[0]
      
      CO2 = Application.model.get('gasphase.CO2')[0]; 
      CO2_description = Application.model.get_variable_description('gasphase.CO2'); 
      CO2_mw = Application.model.get('gasphase.mw[3]')[0]
        
      E = Application.model.get('gasphase.E')[0]; 
      E_description = Application.model.get_variable_description('gasphase.E'); 
      E_mw = Application.model.get('gasphase.mw[4]')[0]
         
      print('Reactor gasphase substances included in the model')
      print()
      print(N2_description, 'index  = ',N2, '- molecular weight = ', N2_mw, 'Da')
      print(O2_description, 'index      = ',O2, '- molecular weight = ', O2_mw, 'Da')
      print(CO2_description, 'index     = ',CO2, '- molecular weight = ', CO2_mw, 'Da')
      print(E_description, 'index = ',E, '- molecular weight = ', E_mw, 'Da') 
 
   elif name in ['parts']:
      describe_parts()
      
   elif name in ['MSL']:
      describe_MSL()
     
   else:
      describe_general(name, decimals)
  
#------------------------------------------------------------------------------------------------------------------
#  Startup
#------------------------------------------------------------------------------------------------------------------

FMU_explore_info()


#------------------------------------------------------------------------------------------------------------------
#  Clean-up
#------------------------------------------------------------------------------------------------------------------

del parValue, parLocation, parCheck
del fmu_model, fmu_process_diagram, component_list_minimum
del MSL_usage, MSL_version, BPL_version
del opts_std, simulationTime, time_discrete_states
del flag_type, flag_vendor
del lines