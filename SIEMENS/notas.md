sudo dockerd
sudo rm /var/run/docker.pid
sudo kill -9 24

swu

dentro del mismo repo
como empezar?
    - los interfces son distintos, la interfaz es distingo tdrp 


# TDMS y F26L

## tareas 1063 y 1073
isar es un programa para general imagenes a partir de recetas
s2l2 es el conjunto de programas que hacen un linux seguro
3 imagenes
release,test,sdk
añadir otra receta en carpeta kas copiando kas-release
    - cambiando en la linea 7 y 11 el release por fat dejando en la 13 el release

    las tareas de ahora son para jurong
    habra que hacer otras para cross que llevan secureboot, 
    la imagen va a ser la misma, la diferencia es llevar securoboot o no, que eso se activa o no en la bios 
    sobre la tarjeta 1073 es la tarea para la DCS del rack de tdms, habra que ver con hardware que hay nuevo y si la f26L va instalada ya o no.



hacer test antes o después del imprinting
la versión de fabrica lleva imprinting
activo siempre
modificar el product init para que ssh este activo todo el rato
configuración ssh para que este siempre activo


iso de sistema operativo

luego esta el tdms


figura 14

activar el secure boot
quito la parte del imprinting


equipos
    cots



# como hacer doc(DARP): Update DARP C Code Review Checklist

darp reducndancia de red
acks   - 
estaba dentro de la evib

284
508
1700

PACKAGES: "packages.env"
    SRC: "$CI_PROJECT_DIR/CBTC_BP_MPM_CODE/APPLICATION"
    SRC_ROOT: "$CI_PROJECT_DIR"
    SPECS: "$CI_PROJECT_DIR/src/LOW_PLATF $CI_PROJECT_DIR/src/HIGH_PLATF"
    TEST: "${CI_PROJECT_DIR}/test/static_test/build/TEST"
    REPORT_DIR: "$CI_PROJECT_DIR/polyspace_reports"


# Como hacer un TEst Report



# como crear una CR
campos a rellenar
    cause: funcion
    reportable defect: no se ha usado nunca
    synopsis:
    description:
    project:
    porduct:
    module:
    domain:
    affected items:
    detected in:
    detected in release:
    originated in:1
    detected in baseline:
    external interface affected:
    external interface affection detail:
    review procedure:
    to be accepted by:
    submitter:

# formato correo de revision

Hola,
Ya está lista para revisar la nueva versión del documento XXXXXX
Información de la revisión:
CR: CoE_MassTransit#CRxxxxx
RI: K:\ID83PO-00348\Informal\Quality\Records of Inspection\RI0xxxx_CRxxxxx
Doc(Synergy): K:\ID83PO-00348\Formal\Shared\BP\CBTC_BP_DOCUMENTATION\CBTC_BP_QUALITY\TGSiR2_BP_RelNote

