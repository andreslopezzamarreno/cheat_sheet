# Tools

### BP_SL_DLL

### vctool 
    · mirar archivo en vctool-launcher\scripts\docker-config.sh 
    la variable VCTOOL_VERSION este actualizada
    - ir a directorio exe_windows y contruir exe
    
    · arrancar con migrate --> crea base de datos
    · ver cambios
    · comprobar manual actualizado
    · comprobar changelog actualizado


### testerHost
    · configurar config.xml dentro de testerhost\exe
    · Crear carpeta work y output donde dataset e inputs
    · ejecutar exe

### testrunner
    · hay que probarla en un entorno especifico lo que significa que nunca he llegado a probarla

# Platform

### BP - MPM
> Version vectorcast 64y
    - Para test unitarios 
    - Ejecutar prepare_appl_code.bat <appl_tag> para bajarse el codigo de appl
        - appl_tag es la version correspondiente, ver control de versiones K:\ID83PO-00348\Formal\Shared\BP\CBTC_BP_DOCUMENTATION\CBTC_BP_QUALITY\TGSiR2_BP_VerCtrl\TGSiR2_BP_VerCtrl.docx
    - Luego compilar codigo 
    ```\compile_windows.bat```
    - Por ultimo ejecutar el bat correspondiente del paquete

    - Component test spec
        - archivos .tst
    - Component test report
        - importante ruta de reports/all y los txt de los paquetes cambiados

    - pasos: 
        - hacer los test
        - en doors actualizar test spec y test report con los scripts DXL que deberia haber en el repositorio
        - despues de actualizar hay que tener MR en synergy
        - actualizar RI- en este caso aqui K:\ID83PO-00348\Informal\Quality\Records of Inspection
        - crear baseline
    

### ATP - MPM


### CodeStaticRep - Static analisys report

Se pasa el pcLint y se sube el reporte a sonarqube
de sonaqube se extrae un reporte que se sube a artifactory

	comparar con la version anterior en code siemens
	ver en sonarqube los avisos/fallos que salen en los ficheros que han cambiado
	Que no haya issues open tanto en sonarqube como en el excel abierteas
	Que accepted y false positive tenga comentario
	Asumir que la version antigua esta bien
	Ficheros que han cambiado que las justificaciones de las issues tengan sentido

CodeCoverRep - Code coverage Report

 
Como "Checker", en la RI principalmente tienes que revisar que todas las secciones estén rellenas y completas.
 
1) En la sección 1 ver que esta bien la CR, el RI, la versión y nombre del doc. Etc...
2) En la sección 2, la de los comentarios, tienes que asegurarte de que todos los comentarios estén cerrados y acordados entre autor y revisor. Eso significa que la columna "Verified by reviwer / Checker" tenga todos los Y.
Y si hay comentarios marcados como "C" (Críticos), tienes que revisarlos y poner un "Y" en la columna "Critical comment verified by checker"
3) En la sección 3 tienes que revisar que figuren todos los revisores, y que se ha indicado si han proporcionado o no comentarios.
4) En la sección 4 no hay que hacer nada.
5) En la sección 5 (si aparece en el RI), tiene que figurar el nombre de la gente que ha participado en la revisión, y tiene que aparecer la versión "final" del documento que se revisa que va a ser la "formal".
Cuando esté todo, y cuando en 2) estén cerrados todos los comentarios, tienes que "adjuntar" el RI a la CR en Synergy.

Y en este caso, como el documento está controlado en Synergy, cuando tenga sincronizado el PDF con las firmas, te pasare la CR a "revisión".
Que en ese momento, si está todo "OK" será cuando subas el RI y termines de transitarla a Julián para su aprobación


ghcr.io/siemens/kas/kas-isar

